import asyncio

from conftest import MockRuntimeSession
from math_agent_v3.agents.step_review import StepReviewAgent


def test_step_review_accepts_valid_pass():
    runtime = MockRuntimeSession(responses=[
        (
            "VERDICT: PASS\n"
            "GAPS: NONE\n"
            "CONFIDENCE: 0.82\n"
            "REASONING: The proof closes the requested step."
        )
    ])
    agent = StepReviewAgent(runtime)

    result = asyncio.run(
        agent.review_step(
            "Problem",
            "Roadmap",
            "Prove X",
            1,
            "Proof of X.",
            context_notes="Accepted premise.",
        )
    )

    assert result.format_valid is True
    assert result.verdict == "PASS"
    assert result.has_gaps is False
    assert result.confidence == 0.82
    assert runtime.calls[0]["use_native_session"] is False
    assert runtime.calls[0]["transcript"] == []
    assert runtime.calls[0]["metadata"]["explicit_context_only"] is True


def test_step_review_rejects_gaps():
    agent = StepReviewAgent(MockRuntimeSession())
    result = agent._parse_review(
        "VERDICT: REJECT\n"
        "GAPS:\n"
        "- The key implication is asserted without proof.\n"
        "CONFIDENCE: 0.7\n"
        "REASONING: A gap remains."
    )

    assert result.format_valid is True
    assert result.verdict == "REJECT"
    assert result.has_gaps is True
    assert result.gaps == ["The key implication is asserted without proof."]


def test_step_review_rejects_malformed_output():
    agent = StepReviewAgent(MockRuntimeSession())
    result = agent._parse_review("Looks fine to me. PASS.")

    assert result.format_valid is False
    assert result.verdict == "UNKNOWN"
    assert result.has_gaps is False
    assert result.confidence == 0.0
