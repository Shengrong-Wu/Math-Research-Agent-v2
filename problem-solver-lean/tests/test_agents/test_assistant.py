from __future__ import annotations

import asyncio

from conftest import MockRuntimeSession
from math_agent.agents.assistant import AssistantAgent
from math_agent.agents.base import StepResult
from math_agent.runtime import RuntimeMessage


def test_extract_proved_proposition_is_stateless():
    runtime = MockRuntimeSession(
        responses=["ID: lemma_one\nSTATEMENT: x = x"],
        role="assistant",
    )
    agent = AssistantAgent(runtime)
    agent.add_to_context(RuntimeMessage(role="user", content="old assistant context"))

    result = asyncio.run(
        agent.extract_proved_proposition(
            StepResult(
                step_index=1,
                status="PROVED",
                reasoning="proof",
                proof_detail="Detailed proof text.",
                verification_passed=True,
            )
        )
    )

    assert result == ("lemma_one", "x = x")
    assert runtime.calls[0]["transcript"] == []
    assert runtime.calls[0]["use_native_session"] is False
    assert len(agent.context) == 1
