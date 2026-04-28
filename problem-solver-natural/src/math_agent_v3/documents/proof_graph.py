"""Durable proof-attempt DAG memory.

The proof graph is a shadow memory beside MEMO/NOTES.  It records the
roadmap branches, step attempts, accepted propositions, and failures in a
compact structured form.  Agents only emit facts; orchestration code owns
all mutations through ``ProofGraphManager``.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass, field, fields
from pathlib import Path
from typing import Any


SCHEMA_VERSION = 1

VALID_NODE_TYPES = frozenset(
    {"problem", "roadmap", "prop", "attempt", "failure", "success", "artifact"}
)
VALID_EDGE_TYPES = frozenset(
    {
        "starts",
        "continues_to",
        "branches_from",
        "attempts",
        "proved_by",
        "failed_at",
        "refutes",
        "repairs",
        "depends_on",
        "links_artifact",
    }
)
STATUS_RANK = {
    "open": 0,
    "started": 1,
    "self_verified": 2,
    "review_rejected": 3,
    "failed": 3,
    "suspect": 3,
    "linked": 3,
    "accepted": 4,
    "proved": 4,
    "refuted": 5,
    "success": 6,
}


@dataclass
class ProofGraphNode:
    node_id: str
    node_type: str
    status: str
    statement: str = ""
    summary: str = ""
    roadmap_id: str = ""
    step_id: str = ""
    step_index: int | None = None
    normalized_statement: str = ""
    source_artifact: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class ProofGraphEdge:
    source: str
    target: str
    edge_type: str


@dataclass
class ProofGraphState:
    schema_version: int = SCHEMA_VERSION
    problem_id: str = ""
    problem_node_id: str = ""
    nodes: list[ProofGraphNode] = field(default_factory=list)
    edges: list[ProofGraphEdge] = field(default_factory=list)
    current_path: list[str] = field(default_factory=list)
    successful_path: list[str] = field(default_factory=list)


def normalize_statement(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def stable_id(prefix: str, text: str) -> str:
    digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]
    return f"{prefix}:{digest}"


def _coerce_dataclass(cls: type, raw: dict[str, Any]):
    names = {item.name for item in fields(cls)}
    return cls(**{key: value for key, value in raw.items() if key in names})


class ProofGraphManager:
    """Single deterministic writer for ``proof_graph.json``."""

    def __init__(self, path: Path):
        self.path = path
        self.state = self._load()
        self.last_retrieved_node_ids: list[str] = []

    def _load(self) -> ProofGraphState:
        if not self.path.exists():
            return ProofGraphState()
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return ProofGraphState()

        nodes = [
            _coerce_dataclass(ProofGraphNode, item)
            for item in raw.get("nodes", [])
            if isinstance(item, dict)
        ]
        edges = [
            _coerce_dataclass(ProofGraphEdge, item)
            for item in raw.get("edges", [])
            if isinstance(item, dict)
        ]
        return ProofGraphState(
            schema_version=int(raw.get("schema_version", SCHEMA_VERSION) or SCHEMA_VERSION),
            problem_id=str(raw.get("problem_id", "") or ""),
            problem_node_id=str(raw.get("problem_node_id", "") or ""),
            nodes=nodes,
            edges=edges,
            current_path=[
                str(item) for item in raw.get("current_path", []) if isinstance(item, str)
            ],
            successful_path=[
                str(item) for item in raw.get("successful_path", []) if isinstance(item, str)
            ],
        )

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = asdict(self.state)
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=True), encoding="utf-8")
        tmp.replace(self.path)

    def stats(self) -> dict[str, int | str]:
        return {
            "schema_version": self.state.schema_version,
            "node_count": len(self.state.nodes),
            "edge_count": len(self.state.edges),
            "current_path_length": len(self.state.current_path),
            "successful_path_length": len(self.state.successful_path),
        }

    def get_node(self, node_id: str) -> ProofGraphNode | None:
        return next((node for node in self.state.nodes if node.node_id == node_id), None)

    def _upsert_node(self, node: ProofGraphNode, *, force_status: bool = False) -> ProofGraphNode:
        if node.node_type not in VALID_NODE_TYPES:
            raise ValueError(f"Invalid proof graph node type {node.node_type!r}")
        existing = self.get_node(node.node_id)
        if existing is None:
            self.state.nodes.append(node)
            return node

        if force_status or STATUS_RANK.get(node.status, 0) >= STATUS_RANK.get(existing.status, 0):
            existing.status = node.status
        if node.statement:
            existing.statement = node.statement
        if node.summary:
            existing.summary = node.summary
        if node.roadmap_id and not existing.roadmap_id:
            existing.roadmap_id = node.roadmap_id
        if node.step_id and not existing.step_id:
            existing.step_id = node.step_id
        if node.step_index is not None:
            existing.step_index = node.step_index
        if node.normalized_statement:
            existing.normalized_statement = node.normalized_statement
        if node.source_artifact:
            existing.source_artifact = node.source_artifact
        existing.metadata.update(node.metadata)
        return existing

    def _add_edge(self, edge: ProofGraphEdge) -> None:
        if edge.edge_type not in VALID_EDGE_TYPES:
            raise ValueError(f"Invalid proof graph edge type {edge.edge_type!r}")
        if not self.get_node(edge.source) or not self.get_node(edge.target):
            return
        for existing in self.state.edges:
            if (
                existing.source == edge.source
                and existing.target == edge.target
                and existing.edge_type == edge.edge_type
            ):
                return
        self.state.edges.append(edge)

    def _prop_node_for_statement(
        self,
        statement: str,
        *,
        roadmap_id: str = "",
        step_id: str = "",
        step_index: int | None = None,
        status: str = "open",
    ) -> ProofGraphNode:
        normalized = normalize_statement(statement)
        node_id = stable_id("prop", normalized)
        existing = self.get_node(node_id)
        roadmaps = []
        if existing is not None:
            roadmaps = list(existing.metadata.get("roadmaps", []))
        if roadmap_id and roadmap_id not in roadmaps:
            roadmaps.append(roadmap_id)
        metadata = {"roadmaps": roadmaps}
        if roadmap_id and existing is None:
            metadata["first_roadmap_id"] = roadmap_id
        node = ProofGraphNode(
            node_id=node_id,
            node_type="prop",
            status=status,
            statement=statement,
            roadmap_id=roadmap_id,
            step_id=step_id,
            step_index=step_index,
            normalized_statement=normalized,
            metadata=metadata,
        )
        return self._upsert_node(node)

    def _roadmap_node_id(self, roadmap_id: str) -> str:
        return f"roadmap:{roadmap_id}"

    def _attempt_prop(self, attempt_id: str) -> ProofGraphNode | None:
        attempt = self.get_node(attempt_id)
        if attempt is None:
            return None
        prop_id = str(attempt.metadata.get("prop_node_id", "") or "")
        return self.get_node(prop_id) if prop_id else None

    def _record_failure_node(
        self,
        *,
        parent_id: str,
        roadmap_id: str,
        gap_type: str,
        blocked_claim: str,
        evidence: str,
        source_artifact: str = "",
        refutes_prop: str = "",
    ) -> str:
        failure_key = "|".join([parent_id, gap_type, blocked_claim, evidence[:240]])
        failure_id = stable_id("failure", failure_key)
        node = self._upsert_node(
            ProofGraphNode(
                node_id=failure_id,
                node_type="failure",
                status="refuted" if gap_type == "false_proposition" else "suspect",
                statement=blocked_claim,
                summary=evidence[:500],
                roadmap_id=roadmap_id,
                source_artifact=source_artifact,
                metadata={
                    "gap_type": gap_type,
                    "blocked_claim": blocked_claim,
                    "evidence": evidence,
                },
            ),
            force_status=True,
        )
        self._add_edge(ProofGraphEdge(source=parent_id, target=node.node_id, edge_type="failed_at"))
        if refutes_prop and self.get_node(refutes_prop):
            self._add_edge(ProofGraphEdge(source=node.node_id, target=refutes_prop, edge_type="refutes"))
        return node.node_id

    # ------------------------------------------------------------------
    # Public mutation API
    # ------------------------------------------------------------------

    def start_problem(self, problem_id: str, statement: str) -> str:
        key = problem_id or normalize_statement(statement)
        node_id = stable_id("problem", key)
        self.state.problem_id = problem_id
        self.state.problem_node_id = node_id
        self._upsert_node(
            ProofGraphNode(
                node_id=node_id,
                node_type="problem",
                status="open",
                statement=statement,
                metadata={"problem_id": problem_id},
            )
        )
        self.save()
        return node_id

    def start_roadmap(
        self,
        roadmap_id: str,
        roadmap_number: int,
        approach: str,
        steps: list[Any],
    ) -> str:
        if not self.state.problem_node_id:
            self.start_problem("", "")

        roadmap_node_id = self._roadmap_node_id(roadmap_id)
        existing_paths = [
            list(node.metadata.get("path", []))
            for node in self.state.nodes
            if node.node_type == "roadmap" and node.metadata.get("path")
        ]
        prop_path: list[str] = []
        for index, step in enumerate(steps, 1):
            description = str(getattr(step, "description", step))
            step_id = str(getattr(step, "step_id", "") or "")
            step_index = int(getattr(step, "step_index", index) or index)
            prop_path.append(
                self._prop_node_for_statement(
                    description,
                    roadmap_id=roadmap_id,
                    step_id=step_id,
                    step_index=step_index,
                ).node_id
            )

        self._upsert_node(
            ProofGraphNode(
                node_id=roadmap_node_id,
                node_type="roadmap",
                status="started",
                statement=approach,
                roadmap_id=roadmap_id,
                metadata={
                    "roadmap_number": roadmap_number,
                    "path": prop_path,
                },
            )
        )
        self._add_edge(
            ProofGraphEdge(
                source=self.state.problem_node_id,
                target=roadmap_node_id,
                edge_type="starts",
            )
        )
        if prop_path:
            self._add_edge(ProofGraphEdge(source=roadmap_node_id, target=prop_path[0], edge_type="starts"))
            for left, right in zip(prop_path, prop_path[1:]):
                self._add_edge(ProofGraphEdge(source=left, target=right, edge_type="continues_to"))

        best_prefix = 0
        for old_path in existing_paths:
            prefix = 0
            for old_id, new_id in zip(old_path, prop_path):
                if old_id != new_id:
                    break
                prefix += 1
            best_prefix = max(best_prefix, prefix)
        if best_prefix > 0 and best_prefix < len(prop_path):
            self._add_edge(
                ProofGraphEdge(
                    source=prop_path[best_prefix],
                    target=prop_path[best_prefix - 1],
                    edge_type="branches_from",
                )
            )

        self.state.current_path = [self.state.problem_node_id, roadmap_node_id, *prop_path]
        self.save()
        return roadmap_node_id

    def record_step_attempt(self, roadmap_id: str, step: Any, attempt_no: int) -> str:
        description = str(getattr(step, "description", ""))
        step_index = int(getattr(step, "step_index", 0) or 0)
        step_id = str(getattr(step, "step_id", "") or "")
        prop = self._prop_node_for_statement(
            description,
            roadmap_id=roadmap_id,
            step_id=step_id,
            step_index=step_index,
        )
        attempt_id = f"attempt:{roadmap_id}:step:{step_index}:try:{attempt_no}"
        self._upsert_node(
            ProofGraphNode(
                node_id=attempt_id,
                node_type="attempt",
                status="started",
                statement=description,
                roadmap_id=roadmap_id,
                step_id=step_id,
                step_index=step_index,
                metadata={
                    "attempt_no": attempt_no,
                    "prop_node_id": prop.node_id,
                },
            )
        )
        self._add_edge(ProofGraphEdge(source=attempt_id, target=prop.node_id, edge_type="attempts"))
        if attempt_no > 1:
            prior = f"attempt:{roadmap_id}:step:{step_index}:try:{attempt_no - 1}"
            if self.get_node(prior):
                self._add_edge(ProofGraphEdge(source=attempt_id, target=prior, edge_type="repairs"))
        self.save()
        return attempt_id

    def record_step_self_verification(self, attempt_id: str) -> None:
        node = self.get_node(attempt_id)
        if node is not None:
            node.status = "self_verified"
            self.save()

    def record_step_review(self, attempt_id: str, review_result: Any) -> None:
        node = self.get_node(attempt_id)
        if node is None:
            return
        verdict = str(getattr(review_result, "verdict", "UNKNOWN") or "UNKNOWN")
        gaps = list(getattr(review_result, "gaps", []) or [])
        confidence = float(getattr(review_result, "confidence", 0.0) or 0.0)
        format_valid = bool(getattr(review_result, "format_valid", False))
        has_gaps = bool(getattr(review_result, "has_gaps", bool(gaps)))
        reasoning = str(getattr(review_result, "reasoning", "") or "")
        accepted = format_valid and verdict == "PASS" and not has_gaps and confidence >= 0.55
        node.status = "self_verified" if accepted else "review_rejected"
        node.metadata.update(
            {
                "step_review_verdict": verdict,
                "step_review_gaps": gaps,
                "step_review_confidence": confidence,
                "step_review_format_valid": format_valid,
                "step_review_reasoning": reasoning,
            }
        )
        if not accepted:
            prop = self._attempt_prop(attempt_id)
            blocked = prop.statement if prop else node.statement
            evidence = "; ".join(gaps) or reasoning or f"Step review verdict: {verdict}"
            if prop is not None:
                self._upsert_node(
                    ProofGraphNode(
                        node_id=prop.node_id,
                        node_type="prop",
                        status="suspect",
                        statement=prop.statement,
                    ),
                    force_status=prop.status != "proved",
                )
            self._record_failure_node(
                parent_id=attempt_id,
                roadmap_id=node.roadmap_id,
                gap_type="step_review_gap",
                blocked_claim=blocked,
                evidence=evidence,
                refutes_prop=prop.node_id if prop else "",
            )
        self.save()

    def record_step_acceptance(
        self,
        attempt_id: str,
        prop_id: str,
        statement: str,
        note_id: str,
    ) -> None:
        attempt = self.get_node(attempt_id)
        if attempt is None:
            return
        attempt.status = "accepted"
        prop = self._attempt_prop(attempt_id)
        if prop is None:
            prop = self._prop_node_for_statement(statement, roadmap_id=attempt.roadmap_id)
        prop.status = "proved"
        if statement:
            prop.metadata["accepted_statement"] = statement
        if prop_id:
            prop.metadata["prop_id"] = prop_id
        if note_id:
            prop.metadata["note_id"] = note_id
            artifact_id = stable_id("artifact", note_id)
            self._upsert_node(
                ProofGraphNode(
                    node_id=artifact_id,
                    node_type="artifact",
                    status="linked",
                    statement=f"NOTES proof for {prop_id or prop.node_id}",
                    source_artifact=note_id,
                    metadata={"note_id": note_id, "prop_id": prop_id},
                )
            )
            self._add_edge(ProofGraphEdge(source=prop.node_id, target=artifact_id, edge_type="links_artifact"))
        self._add_edge(ProofGraphEdge(source=prop.node_id, target=attempt_id, edge_type="proved_by"))
        self.save()

    def record_step_failure(
        self,
        attempt_id: str,
        diagnosis: str,
        false_claim: str,
        explanation: str,
    ) -> None:
        attempt = self.get_node(attempt_id)
        if attempt is None:
            return
        attempt.status = "failed"
        prop = self._attempt_prop(attempt_id)
        gap_type = "false_proposition" if diagnosis == "FALSE_PROPOSITION" else diagnosis.lower()
        blocked = false_claim or (prop.statement if prop else attempt.statement)
        if prop is not None:
            prop.status = "refuted" if diagnosis == "FALSE_PROPOSITION" else "suspect"
        self._record_failure_node(
            parent_id=attempt_id,
            roadmap_id=attempt.roadmap_id,
            gap_type=gap_type,
            blocked_claim=blocked,
            evidence=explanation,
            refutes_prop=prop.node_id if prop else "",
        )
        self.save()

    def record_roadmap_review(
        self,
        roadmap_id: str,
        accepted: bool,
        gaps: list[str],
        reasoning: str,
    ) -> None:
        roadmap_node = self.get_node(self._roadmap_node_id(roadmap_id))
        if roadmap_node is None:
            return
        roadmap_node.status = "accepted" if accepted else "suspect"
        roadmap_node.metadata["review_accepted"] = accepted
        roadmap_node.metadata["review_gaps"] = gaps
        roadmap_node.metadata["review_reasoning"] = reasoning
        if not accepted:
            evidence = "; ".join(gaps) or reasoning
            self._record_failure_node(
                parent_id=roadmap_node.node_id,
                roadmap_id=roadmap_id,
                gap_type="roadmap_review_gap",
                blocked_claim=roadmap_node.statement,
                evidence=evidence,
            )
            for prop_id in list(roadmap_node.metadata.get("path", [])):
                prop = self.get_node(prop_id)
                if prop is None or prop.status == "refuted":
                    continue
                if prop.metadata.get("first_roadmap_id") == roadmap_id:
                    prop.status = "suspect"
                else:
                    suspect = list(prop.metadata.get("suspect_in_roadmaps", []))
                    if roadmap_id not in suspect:
                        suspect.append(roadmap_id)
                    prop.metadata["suspect_in_roadmaps"] = suspect
        self.save()

    def record_falsifier_result(self, roadmap_id: str, result: Any) -> None:
        verdict = str(getattr(result, "verdict", "UNKNOWN") or "UNKNOWN")
        roadmap_node = self.get_node(self._roadmap_node_id(roadmap_id))
        if roadmap_node is None:
            return
        roadmap_node.metadata["falsifier_verdict"] = verdict
        if verdict != "PASS":
            missing = list(getattr(result, "missing_cases", []) or [])
            suggestions = list(getattr(result, "suggestions", []) or [])
            evidence_parts = [
                str(getattr(result, "counterexample", "") or ""),
                "; ".join(missing),
                "; ".join(suggestions),
                str(getattr(result, "reasoning", "") or ""),
            ]
            evidence = "; ".join(part for part in evidence_parts if part)
            self._record_failure_node(
                parent_id=roadmap_node.node_id,
                roadmap_id=roadmap_id,
                gap_type="falsifier_rejection",
                blocked_claim=roadmap_node.statement,
                evidence=evidence or f"Falsifier verdict: {verdict}",
            )
            for prop_id in list(roadmap_node.metadata.get("path", [])):
                prop = self.get_node(prop_id)
                if prop is not None and prop.metadata.get("first_roadmap_id") == roadmap_id:
                    prop.status = "suspect"
        self.save()

    def record_success(self, roadmap_id: str, complete_proof_artifact: str) -> None:
        roadmap_node = self.get_node(self._roadmap_node_id(roadmap_id))
        if roadmap_node is None:
            return
        success_id = stable_id("success", f"{roadmap_id}|{complete_proof_artifact}")
        self._upsert_node(
            ProofGraphNode(
                node_id=success_id,
                node_type="success",
                status="success",
                statement="Complete proof accepted.",
                roadmap_id=roadmap_id,
                source_artifact=complete_proof_artifact,
            )
        )
        self._add_edge(ProofGraphEdge(source=roadmap_node.node_id, target=success_id, edge_type="proved_by"))
        self.state.successful_path = [*self.state.current_path, success_id]
        self.save()

    # ------------------------------------------------------------------
    # Prompt rendering
    # ------------------------------------------------------------------

    def _fit_blocks(self, blocks: list[str], max_chars: int) -> str:
        if max_chars <= 0:
            self.last_retrieved_node_ids = []
            return ""
        result: list[str] = []
        total = 0
        omitted = 0
        for block in blocks:
            if total + len(block) > max_chars:
                omitted += 1
                continue
            result.append(block)
            total += len(block)
        if omitted:
            header = f"(omitted {omitted} proof graph block(s) due to prompt budget)\n\n"
            if total + len(header) <= max_chars:
                result.insert(0, header)
        return "".join(result).strip()

    def _node_line(self, node: ProofGraphNode) -> str:
        source = ""
        if node.roadmap_id:
            source = f", roadmap={node.roadmap_id}"
        if node.step_index:
            source += f", step={node.step_index}"
        return f"- {node.node_type} {node.node_id}: {node.statement} [{node.status}{source}]\n"

    def render_for_planner(self, max_chars: int = 8_000, query: str | None = None) -> str:
        selected: list[ProofGraphNode] = []
        blocks: list[str] = []
        path_nodes = [
            node for node_id in self.state.current_path
            if (node := self.get_node(node_id)) is not None
        ]
        if path_nodes:
            selected.extend(path_nodes)
            lines = ["## Proof DAG Current Path\n"]
            for node in path_nodes[:14]:
                if node.node_type in {"problem", "roadmap", "prop"}:
                    lines.append(self._node_line(node))
            blocks.append("".join(lines) + "\n")

        failures = [
            node for node in self.state.nodes
            if node.node_type == "failure"
        ][-10:]
        if failures:
            selected.extend(failures)
            lines = ["## Proof DAG Failed Branches / Do Not Repeat\n"]
            for node in reversed(failures):
                gap = node.metadata.get("gap_type", "failure")
                lines.append(f"- {gap}: {node.statement} [{node.status}]\n")
                if node.summary:
                    lines.append(f"  reason: {node.summary}\n")
            blocks.append("".join(lines) + "\n")

        proved = [
            node for node in self.state.nodes
            if node.node_type == "prop" and node.status == "proved"
        ][-12:]
        if proved:
            selected.extend(proved)
            lines = ["## Proof DAG Reusable Propositions\n"]
            for node in reversed(proved):
                note = node.metadata.get("note_id", "")
                lines.append(f"- {node.statement}")
                if note:
                    lines.append(f" (note: {note})")
                lines.append("\n")
            blocks.append("".join(lines))

        self.last_retrieved_node_ids = list(dict.fromkeys(node.node_id for node in selected))
        return self._fit_blocks(blocks, max_chars)

    def render_for_worker(self, query: str, max_chars: int = 6_000) -> str:
        terms = {
            item.lower()
            for item in re.findall(r"[A-Za-z0-9_]+", query or "")
            if len(item) > 2 or item.isupper()
        }

        def relevance(node: ProofGraphNode) -> tuple[int, int, int]:
            text = " ".join([node.statement, node.summary]).lower()
            overlap = sum(1 for term in terms if term in text)
            preferred = int(node.node_type in {"prop", "failure"})
            return (overlap, preferred, STATUS_RANK.get(node.status, 0))

        nodes = sorted(self.state.nodes, key=relevance, reverse=True)[:10]
        self.last_retrieved_node_ids = [node.node_id for node in nodes]
        if not nodes:
            return ""
        lines = ["## Proof DAG Relevant Memory\n"]
        for node in nodes:
            lines.append(self._node_line(node))
            if node.node_type == "prop":
                note_id = node.metadata.get("note_id", "")
                prop_id = node.metadata.get("prop_id", "")
                if prop_id or note_id:
                    lines.append(f"  memo: prop_id={prop_id or '-'} note_id={note_id or '-'}\n")
            if node.node_type == "failure" and node.summary:
                lines.append(f"  reason: {node.summary}\n")
        linked = [
            edge for edge in self.state.edges
            if edge.source in self.last_retrieved_node_ids or edge.target in self.last_retrieved_node_ids
        ][:12]
        if linked:
            lines.append("\n## Proof DAG Nearby Edges\n")
            for edge in linked:
                lines.append(f"- {edge.source} --{edge.edge_type}--> {edge.target}\n")
        return self._fit_blocks(["".join(lines)], max_chars)

    def render_for_reviewer(
        self,
        max_chars: int = 5_000,
        query: str | None = None,
        cited_prop_ids: list[str] | None = None,
    ) -> str:
        cited = set(cited_prop_ids or [])
        query_text = (query or "").lower()
        matched = [
            node for node in self.state.nodes
            if node.node_type == "prop"
            and (
                not cited
                or node.node_id in cited
                or str(node.metadata.get("prop_id", "")) in cited
                or any(item and item in node.statement for item in cited)
            )
        ]
        if not matched and query_text:
            matched = [
                node for node in self.state.nodes
                if node.node_type == "prop" and node.statement.lower() in query_text
            ]
        matched = matched[:12]
        match_ids = {node.node_id for node in matched}
        failures = [
            self.get_node(edge.source)
            for edge in self.state.edges
            if edge.edge_type == "refutes" and edge.target in match_ids
        ]
        failures = [node for node in failures if node is not None]
        selected = [*matched, *failures]
        self.last_retrieved_node_ids = list(dict.fromkeys(node.node_id for node in selected))
        if not selected:
            return ""
        lines = ["## Proof DAG Trust Summary\n"]
        for node in matched:
            lines.append(self._node_line(node))
            if node.metadata.get("suspect_in_roadmaps"):
                lines.append(
                    f"  suspect in roadmaps: {', '.join(node.metadata['suspect_in_roadmaps'])}\n"
                )
        if failures:
            lines.append("\n## Proof DAG Direct Refutations\n")
            for node in failures:
                lines.append(self._node_line(node))
                if node.summary:
                    lines.append(f"  reason: {node.summary}\n")
        return self._fit_blocks(["".join(lines)], max_chars)

