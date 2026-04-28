"""Phase 1 only coordinator for Math Agent v3."""

from __future__ import annotations

import json
import logging
import shutil
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from math_agent_v3.agents.assistant import AssistantAgent
from math_agent_v3.agents.falsifier import FalsifierAgent
from math_agent_v3.agents.step_review import StepReviewAgent
from math_agent_v3.agents.thinking import ThinkingAgent
from math_agent_v3.config import AppConfig
from math_agent_v3.documents.memo import Memo
from math_agent_v3.documents.notes import Notes
from math_agent_v3.documents.proof_graph import ProofGraphManager
from math_agent_v3.orchestrator.phase1 import Phase1Result, Phase1Runner, ThinkingEvent
from math_agent_v3.problem.spec import ProblemSpec
from math_agent_v3.runtime import build_role_sessions

logger = logging.getLogger(__name__)


@dataclass
class RunResult:
    success: bool
    phase1: Phase1Result | None = None
    run_dir: Path | None = None
    total_roadmaps: int = 0
    events: list[ThinkingEvent] = field(default_factory=list)
    crash_free: bool = True
    error_message: str = ""
    prompt_telemetry: dict[str, object] = field(default_factory=dict)


class Coordinator:
    """Top-level natural-language proof orchestrator for v3."""

    def __init__(
        self,
        config: AppConfig,
        problem: ProblemSpec | None = None,
        resume_from: Path | None = None,
    ) -> None:
        self.config = config
        self.problem = problem
        self.resume_from = resume_from
        self._callbacks: list = []

    def on_event(self, callback) -> None:
        self._callbacks.append(callback)

    def _notify(self, event: ThinkingEvent) -> None:
        for cb in self._callbacks:
            try:
                cb(event)
            except Exception:
                logger.debug("Event callback failed.", exc_info=True)

    @staticmethod
    def _phase1_signal_summary(result: Phase1Result) -> dict[str, object]:
        signals = {
            "phase1_success": result.success,
            "review_passed": False,
            "falsifier_passed": False,
        }
        saw_review = False
        saw_falsifier = False
        for event in result.events:
            if event.event_type == "review_result":
                saw_review = True
                if not bool(event.metadata.get("has_gaps", True)):
                    signals["review_passed"] = True
            elif event.event_type == "falsifier_result":
                saw_falsifier = True
                if str(event.metadata.get("verdict", "")).upper() != "FAIL":
                    signals["falsifier_passed"] = True
        return signals

    @staticmethod
    def _collect_prompt_telemetry(runtime_root: Path) -> dict[str, object]:
        summary = {
            "calls": 0,
            "max_prompt_chars": 0,
            "max_transcript_chars": 0,
            "max_prompt_tokens_estimate": 0,
            "near_limit_calls": 0,
            "used_native_resume_calls": 0,
            "retried_calls": 0,
            "max_retry_count": 0,
            "by_callsite": {},
            "by_role_callsite": {},
        }
        if not runtime_root.exists():
            return summary

        by_callsite: dict[str, dict[str, int]] = {}
        by_role_callsite: dict[str, dict[str, int]] = {}
        for result_path in runtime_root.glob("**/invocations/*/result.json"):
            try:
                payload = json.loads(result_path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                continue
            meta = payload.get("metadata", {})
            summary["calls"] += 1
            prompt_chars = int(meta.get("prompt_chars", 0))
            transcript_chars = int(meta.get("transcript_chars", 0))
            prompt_tokens = int(meta.get("prompt_token_estimate", 0))
            retry_count = int(meta.get("retry_count", 0))
            summary["max_prompt_chars"] = max(summary["max_prompt_chars"], prompt_chars)
            summary["max_transcript_chars"] = max(
                summary["max_transcript_chars"], transcript_chars
            )
            summary["max_prompt_tokens_estimate"] = max(
                summary["max_prompt_tokens_estimate"], prompt_tokens
            )
            if bool(meta.get("near_limit", False)):
                summary["near_limit_calls"] += 1
            if bool(payload.get("used_native_resume", False)):
                summary["used_native_resume_calls"] += 1
            if retry_count:
                summary["retried_calls"] += 1
            summary["max_retry_count"] = max(summary["max_retry_count"], retry_count)
            callsite = str(meta.get("callsite", "unspecified"))
            proof_graph_stats = meta.get("proof_graph_stats", {}) or {}
            proof_graph_nodes = int(proof_graph_stats.get("node_count", 0) or 0)
            proof_graph_edges = int(proof_graph_stats.get("edge_count", 0) or 0)
            proof_graph_retrieved = [
                str(item)
                for item in meta.get("proof_graph_retrieved_node_ids", [])
                if item
            ]
            parts = list(result_path.parts)
            invocations_index = parts.index("invocations")
            role = str(
                meta.get("role", payload.get("role", ""))
                or parts[invocations_index - 1]
            )
            slot = by_callsite.setdefault(
                callsite,
                {
                    "calls": 0,
                    "max_prompt_chars": 0,
                    "max_transcript_chars": 0,
                    "max_prompt_tokens_estimate": 0,
                    "max_transcript_tokens_estimate": 0,
                    "near_limit_calls": 0,
                    "retried_calls": 0,
                    "assembly_profiles": {},
                    "max_proof_graph_nodes": 0,
                    "max_proof_graph_edges": 0,
                    "proof_graph_retrieved_node_ids": [],
                },
            )
            slot["calls"] += 1
            slot["max_prompt_chars"] = max(slot["max_prompt_chars"], prompt_chars)
            slot["max_prompt_tokens_estimate"] = max(
                slot["max_prompt_tokens_estimate"],
                prompt_tokens,
            )
            slot["max_transcript_chars"] = max(
                slot["max_transcript_chars"], transcript_chars
            )
            slot["max_transcript_tokens_estimate"] = max(
                slot["max_transcript_tokens_estimate"],
                int(meta.get("transcript_token_estimate", 0)),
            )
            if bool(meta.get("near_limit", False)):
                slot["near_limit_calls"] += 1
            if retry_count:
                slot["retried_calls"] += 1
            profile = str(meta.get("assembly_profile", "")).strip()
            if profile:
                profiles = slot["assembly_profiles"]
                profiles[profile] = int(profiles.get(profile, 0)) + 1
            slot["max_proof_graph_nodes"] = max(
                slot["max_proof_graph_nodes"],
                proof_graph_nodes,
            )
            slot["max_proof_graph_edges"] = max(
                slot["max_proof_graph_edges"],
                proof_graph_edges,
            )
            if proof_graph_retrieved:
                merged = list(slot["proof_graph_retrieved_node_ids"])
                for node_id in proof_graph_retrieved:
                    if node_id not in merged:
                        merged.append(node_id)
                slot["proof_graph_retrieved_node_ids"] = merged[:30]
            role_key = f"{role}:{callsite}"
            role_slot = by_role_callsite.setdefault(
                role_key,
                {
                    "role": role,
                    "callsite": callsite,
                    "calls": 0,
                    "max_prompt_chars": 0,
                    "max_transcript_chars": 0,
                    "max_prompt_tokens_estimate": 0,
                    "max_transcript_tokens_estimate": 0,
                    "near_limit_calls": 0,
                    "retried_calls": 0,
                    "assembly_profiles": {},
                    "max_proof_graph_nodes": 0,
                    "max_proof_graph_edges": 0,
                    "proof_graph_retrieved_node_ids": [],
                },
            )
            role_slot["calls"] += 1
            role_slot["max_prompt_chars"] = max(
                role_slot["max_prompt_chars"], prompt_chars
            )
            role_slot["max_transcript_chars"] = max(
                role_slot["max_transcript_chars"], transcript_chars
            )
            role_slot["max_prompt_tokens_estimate"] = max(
                role_slot["max_prompt_tokens_estimate"], prompt_tokens
            )
            role_slot["max_transcript_tokens_estimate"] = max(
                role_slot["max_transcript_tokens_estimate"],
                int(meta.get("transcript_token_estimate", 0)),
            )
            if bool(meta.get("near_limit", False)):
                role_slot["near_limit_calls"] += 1
            if retry_count:
                role_slot["retried_calls"] += 1
            if profile:
                role_profiles = role_slot["assembly_profiles"]
                role_profiles[profile] = int(role_profiles.get(profile, 0)) + 1
            role_slot["max_proof_graph_nodes"] = max(
                role_slot["max_proof_graph_nodes"],
                proof_graph_nodes,
            )
            role_slot["max_proof_graph_edges"] = max(
                role_slot["max_proof_graph_edges"],
                proof_graph_edges,
            )
            if proof_graph_retrieved:
                merged = list(role_slot["proof_graph_retrieved_node_ids"])
                for node_id in proof_graph_retrieved:
                    if node_id not in merged:
                        merged.append(node_id)
                role_slot["proof_graph_retrieved_node_ids"] = merged[:30]
        summary["by_callsite"] = by_callsite
        summary["by_role_callsite"] = by_role_callsite
        return summary

    async def run(self) -> RunResult:
        assert self.problem is not None, "Coordinator requires a problem."

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = self.config.runs_dir / timestamp
        run_dir.mkdir(parents=True, exist_ok=True)

        if self.resume_from is not None:
            prev = Path(self.resume_from)
            if not prev.is_dir():
                raise FileNotFoundError(f"Cannot resume: {prev} is not a directory.")
            for fname in ("MEMO.json", "MEMO.md", "NOTES.md", "proof_graph.json"):
                src = prev / fname
                if src.exists():
                    shutil.copy2(src, run_dir / fname)
                    logger.info("Resumed %s from %s", fname, prev.name)

        runtime_root = run_dir / "agent_runtime"
        runtime_root.mkdir(exist_ok=True)

        memo = Memo(run_dir / "MEMO.md")
        notes = Notes(run_dir / "NOTES.md")
        proof_graph = ProofGraphManager(run_dir / "proof_graph.json")
        proof_graph.start_problem(self.problem.problem_id, self.problem.question)
        preliminary_summary = {
            "success": False,
            "phase": "started",
            "problem_id": self.problem.problem_id,
            "problem": self.problem.question,
            "roadmaps_attempted": 0,
            "runtime": {
                "backend": self.config.runtime.backend,
                "model": self.config.runtime.model,
            },
            "timestamp": timestamp,
            "resumed_from": self.resume_from.name if self.resume_from else None,
        }
        (run_dir / "summary.json").write_text(json.dumps(preliminary_summary, indent=2))

        sessions = build_role_sessions(
            self.config,
            runtime_root,
            default_workspace=run_dir,
        )

        thinking = ThinkingAgent(sessions["thinking"], hyper=self.config.hyper)
        assistant = AssistantAgent(sessions["assistant"])
        step_reviewer = StepReviewAgent(sessions["step_reviewer"])
        falsifier = FalsifierAgent(sessions["falsifier"])

        phase1 = Phase1Runner(
            thinking=thinking,
            assistant=assistant,
            memo=memo,
            notes=notes,
            hyper=self.config.hyper,
            prompt_budgets=self.config.prompt_budgets,
            problem_question=self.problem.question,
            step_reviewer=step_reviewer,
            falsifier=falsifier,
            review_runtime=sessions["review"],
            proof_graph=proof_graph,
        )

        original_emit = phase1._emit

        def emit_with_notify(event, _orig=original_emit):
            _orig(event)
            self._notify(event)

        phase1._emit = emit_with_notify

        try:
            result = await phase1.run()
            signals = self._phase1_signal_summary(result)
            prompt_telemetry = self._collect_prompt_telemetry(runtime_root)
            summary = {
                "success": result.success,
                "phase": "phase1_only",
                "problem_id": self.problem.problem_id,
                "problem": self.problem.question,
                "roadmaps_attempted": result.roadmaps_attempted,
                "phase1_signals": signals,
                "crash_free": True,
                "prompt_telemetry": prompt_telemetry,
                "runtime": {
                    "backend": self.config.runtime.backend,
                    "model": self.config.runtime.model,
                },
                "timestamp": timestamp,
                "resumed_from": self.resume_from.name if self.resume_from else None,
            }
            (run_dir / "summary.json").write_text(json.dumps(summary, indent=2))
            return RunResult(
                success=result.success,
                phase1=result,
                run_dir=run_dir,
                total_roadmaps=result.roadmaps_attempted,
                events=result.events,
                crash_free=True,
                prompt_telemetry=prompt_telemetry,
            )
        except Exception as exc:
            logger.exception("Coordinator run failed.")
            summary = {
                "success": False,
                "phase": "phase1_only",
                "problem_id": self.problem.problem_id,
                "problem": self.problem.question,
                "roadmaps_attempted": 0,
                "crash_free": False,
                "error_message": str(exc),
                "prompt_telemetry": self._collect_prompt_telemetry(runtime_root),
                "timestamp": timestamp,
                "resumed_from": self.resume_from.name if self.resume_from else None,
            }
            (run_dir / "summary.json").write_text(json.dumps(summary, indent=2))
            return RunResult(
                success=False,
                phase1=None,
                run_dir=run_dir,
                total_roadmaps=0,
                events=[],
                crash_free=False,
                error_message=str(exc),
                prompt_telemetry=self._collect_prompt_telemetry(runtime_root),
            )
