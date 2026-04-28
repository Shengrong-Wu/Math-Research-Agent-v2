from __future__ import annotations

import asyncio
import json
from pathlib import Path

from conftest import MockRuntimeSession
from math_agent_v3.agents.assistant import AssistantAgent
from math_agent_v3.agents.step_review import StepReviewAgent
from math_agent_v3.agents.thinking import ThinkingAgent
from math_agent_v3.config import Hyperparameters
from math_agent_v3.documents.memo import Memo
from math_agent_v3.documents.notes import Notes
from math_agent_v3.documents.proof_graph import ProofGraphManager
from math_agent_v3.orchestrator.phase1 import Phase1Runner


def _verified_step_responses(*proofs: str) -> list[str]:
    responses: list[str] = []
    for proof in proofs:
        responses.extend(
            [
                proof,
                (
                    "OUTCOME: PROVED\n"
                    "EXPLANATION: The proof establishes the exact step.\n"
                    "DERIVED_CLAIM: NONE\n"
                    "FALSE_CLAIM: NONE"
                ),
            ]
        )
    return responses


def test_self_verified_step_waits_for_step_reviewer_acceptance(tmp_path: Path):
    roadmap = json.dumps(
        [
            {
                "approach": "One-step proof",
                "steps": ["Prove the key claim."],
                "reasoning": "Direct.",
            }
        ]
    )
    thinking_runtime = MockRuntimeSession(
        responses=[
            roadmap,
            *_verified_step_responses("First proof.", "Repaired proof."),
            "STATUS: COMPLETE\nMISSING_OBLIGATIONS: []\nMISSING_STEPS: []",
        ],
        role="thinking",
    )
    assistant_runtime = MockRuntimeSession(
        responses=["NONE", "Complete proof."],
        role="assistant",
    )
    step_review_runtime = MockRuntimeSession(
        responses=[
            (
                "VERDICT: REJECT\n"
                "GAPS:\n"
                "- Missing justification for the key implication.\n"
                "CONFIDENCE: 0.8\n"
                "REASONING: A gap remains."
            ),
            (
                "VERDICT: PASS\n"
                "GAPS: NONE\n"
                "CONFIDENCE: 0.9\n"
                "REASONING: The repaired proof closes the step."
            ),
        ],
        role="step_reviewer",
    )
    review_runtime = MockRuntimeSession(
        responses=[
            (
                "VERDICT: PASS\n"
                "GAPS: NONE\n"
                "CONFIDENCE: 0.9\n"
                "REASONING: The compiled proof is correct."
            )
        ],
        role="review",
    )

    proof_graph = ProofGraphManager(tmp_path / "proof_graph.json")
    proof_graph.start_problem("test", "Prove the theorem.")

    runner = Phase1Runner(
        thinking=ThinkingAgent(thinking_runtime, hyper=Hyperparameters()),
        assistant=AssistantAgent(assistant_runtime),
        memo=Memo(tmp_path / "MEMO.md"),
        notes=Notes(tmp_path / "NOTES.md"),
        hyper=Hyperparameters(),
        problem_question="Prove the theorem.",
        step_reviewer=StepReviewAgent(step_review_runtime),
        review_runtime=review_runtime,
        falsifier=None,
        proof_graph=proof_graph,
    )

    result = asyncio.run(runner.run())

    assert result.success is True
    step_reviews = [e for e in result.events if e.event_type == "step_review_result"]
    assert [e.metadata["accepted"] for e in step_reviews] == [False, True]
    event_types = [e.event_type for e in result.events]
    first_verified = event_types.index("step_verified")
    first_rejection = event_types.index("step_review_result")
    assert first_rejection < first_verified

    prove_prompts = [
        call["prompt"]
        for call in thinking_runtime.calls
        if call["metadata"]["callsite"] == "thinking.work_step.prove"
    ]
    assert len(prove_prompts) == 2
    assert "Missing justification for the key implication." in prove_prompts[1]

    graph = ProofGraphManager(tmp_path / "proof_graph.json")
    assert any(node.node_type == "failure" for node in graph.state.nodes)
    assert any(node.node_type == "artifact" for node in graph.state.nodes)
    assert graph.state.successful_path
    assert any(
        node.node_type == "attempt" and node.status == "review_rejected"
        for node in graph.state.nodes
    )
    assert any(
        node.node_type == "attempt" and node.status == "accepted"
        for node in graph.state.nodes
    )
