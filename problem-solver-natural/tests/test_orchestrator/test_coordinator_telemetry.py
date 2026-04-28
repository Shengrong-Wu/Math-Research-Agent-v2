from __future__ import annotations

import json
from pathlib import Path

from math_agent_v3.orchestrator.coordinator import Coordinator
from math_agent_v3.orchestrator.phase1 import Phase1Result, ThinkingEvent


def test_phase1_signal_summary_requires_observed_review_and_falsifier_events():
    success_without_events = Phase1Result(success=True, events=[])
    signals = Coordinator._phase1_signal_summary(success_without_events)
    assert signals["phase1_success"] is True
    assert signals["review_passed"] is False
    assert signals["falsifier_passed"] is False

    success_with_events = Phase1Result(
        success=True,
        events=[
            ThinkingEvent(
                "review_result",
                metadata={"has_gaps": False, "verdict": "PASS"},
            ),
            ThinkingEvent(
                "falsifier_result",
                metadata={"verdict": "PASS"},
            ),
        ],
    )
    signals = Coordinator._phase1_signal_summary(success_with_events)
    assert signals["review_passed"] is True
    assert signals["falsifier_passed"] is True


def test_collect_prompt_telemetry_groups_by_role_and_callsite(tmp_path: Path):
    invocation = tmp_path / "thinking" / "invocations" / "0001"
    invocation.mkdir(parents=True)
    (invocation / "result.json").write_text(
        json.dumps(
            {
                "used_native_resume": False,
                "metadata": {
                    "role": "thinking",
                    "callsite": "thinking.work_step.prove",
                    "prompt_chars": 120,
                    "transcript_chars": 30,
                    "prompt_token_estimate": 40,
                    "transcript_token_estimate": 10,
                    "retry_count": 0,
                    "assembly_profile": "worker:full",
                    "explicit_context_only": True,
                    "proof_graph_stats": {"node_count": 7, "edge_count": 9},
                    "proof_graph_retrieved_node_ids": ["prop:a", "failure:b"],
                },
            }
        ),
        encoding="utf-8",
    )

    telemetry = Coordinator._collect_prompt_telemetry(tmp_path)

    assert telemetry["max_prompt_chars"] == 120
    assert telemetry["max_transcript_chars"] == 30
    by_callsite = telemetry["by_callsite"]["thinking.work_step.prove"]
    assert by_callsite["max_prompt_chars"] == 120
    assert by_callsite["max_transcript_chars"] == 30
    assert by_callsite["max_proof_graph_nodes"] == 7
    assert by_callsite["max_proof_graph_edges"] == 9
    assert by_callsite["proof_graph_retrieved_node_ids"] == ["prop:a", "failure:b"]
    by_role = telemetry["by_role_callsite"]["thinking:thinking.work_step.prove"]
    assert by_role["role"] == "thinking"
    assert by_role["callsite"] == "thinking.work_step.prove"
    assert by_role["max_prompt_chars"] == 120
    assert by_role["max_transcript_chars"] == 30
    assert by_role["max_proof_graph_nodes"] == 7
