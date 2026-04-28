"""Independent review for a single natural-language proof step."""

from __future__ import annotations

from .base import BaseAgent, StepReviewResult

_SYSTEM_PROMPT = (
    "You are a Step Review Agent in a mathematical proof system. "
    "You are intentionally blind to the proof-development transcript. "
    "Your job is to independently check whether one proposed step proof "
    "rigorously proves the exact requested step from the explicit context "
    "provided in the prompt. Be precise, skeptical, and concise."
)


class StepReviewAgent(BaseAgent):
    """Independent checker for accepted roadmap steps."""

    async def review_step(
        self,
        problem_question: str,
        roadmap_summary: str,
        step_description: str,
        step_index: int,
        proof_detail: str,
        context_notes: str = "",
        extra_metadata: dict | None = None,
    ) -> StepReviewResult:
        context_block = context_notes.strip() or "(none)"
        review_content = (
            "Independently review this proposed proof step.\n\n"
            f"Problem:\n{problem_question}\n\n"
            f"Roadmap summary:\n{roadmap_summary}\n\n"
            f"Explicit context from previously accepted steps:\n{context_block}\n\n"
            f"Step {step_index} to prove:\n{step_description}\n\n"
            f"Proposed proof:\n{proof_detail}\n\n"
            "Check only whether the proposed proof proves the exact step from "
            "the explicit context. Do not rely on any hidden transcript.\n\n"
            "Respond in this exact labeled format:\n"
            "VERDICT: PASS | REJECT | UNKNOWN\n"
            "GAPS: (list each gap or issue on its own line, or NONE if no gaps)\n"
            "CONFIDENCE: (a number from 0.0 to 1.0)\n"
            "REASONING: (brief assessment)"
        )
        extra = dict(extra_metadata or {})
        doc_counts = {
            "problem_question": len(problem_question),
            "roadmap_summary": len(roadmap_summary),
            "step_description": len(step_description),
            "context_notes": len(context_notes),
            "proof_detail": len(proof_detail),
        }
        doc_counts.update(extra.pop("document_char_counts", {}))
        response = await self._request_text(
            review_content,
            system_prompt=_SYSTEM_PROMPT,
            include_context=False,
            record_history=False,
            use_native_session=False,
            metadata={
                "callsite": "step_reviewer.review_step",
                "document_char_counts": doc_counts,
                "explicit_context_only": True,
                **extra,
            },
        )
        return self._parse_review(response.content)

    @staticmethod
    def _parse_review(content: str) -> StepReviewResult:
        gaps: list[str] = []
        confidence = 0.0
        reasoning = ""
        verdict = "UNKNOWN"
        saw_verdict = False
        saw_gaps = False
        saw_confidence = False
        saw_reasoning = False

        section = ""
        for line in content.splitlines():
            stripped = line.strip()
            upper = stripped.upper()
            if upper.startswith("VERDICT:"):
                section = "verdict"
                saw_verdict = True
                value = stripped.split(":", 1)[1].strip().upper()
                if value == "PASS":
                    verdict = "PASS"
                elif value == "REJECT":
                    verdict = "REJECT"
                elif value == "UNKNOWN":
                    verdict = "UNKNOWN"
                else:
                    verdict = "UNKNOWN"
            elif upper.startswith("GAPS:"):
                section = "gaps"
                saw_gaps = True
                value = stripped.split(":", 1)[1].strip()
                if value and value.upper() != "NONE":
                    gaps.append(value.lstrip("-* ").strip())
            elif upper.startswith("CONFIDENCE:"):
                section = "confidence"
                saw_confidence = True
                value = stripped.split(":", 1)[1].strip()
                try:
                    confidence = float(value)
                except ValueError:
                    confidence = 0.0
            elif upper.startswith("REASONING:"):
                section = "reasoning"
                saw_reasoning = True
                value = stripped.split(":", 1)[1].strip()
                if value:
                    reasoning = value
            elif section == "gaps" and stripped:
                gap = stripped.lstrip("-* ").strip()
                if gap and gap.upper() != "NONE":
                    gaps.append(gap)
            elif section == "reasoning" and stripped:
                reasoning += "\n" + stripped if reasoning else stripped

        confidence = max(0.0, min(1.0, confidence))
        format_valid = saw_verdict and saw_gaps and saw_confidence and saw_reasoning
        return StepReviewResult(
            verdict=verdict,
            has_gaps=bool(gaps),
            gaps=gaps,
            confidence=confidence,
            reasoning=reasoning.strip(),
            format_valid=format_valid,
        )
