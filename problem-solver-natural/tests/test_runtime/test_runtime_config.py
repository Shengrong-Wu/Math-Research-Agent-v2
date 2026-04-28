from __future__ import annotations

import asyncio
import json
from pathlib import Path

from math_agent_v3.config import AppConfig, default_cli_path, load_config, resolve_agent_runtime
from math_agent_v3.runtime import AgentRuntimeSession, RuntimeInvocation, RuntimeMessage, build_role_sessions
from math_agent_v3.runtime.base import CommandExecutionError, RuntimeBackend
from math_agent_v3.runtime.claude import ClaudeRuntime
from math_agent_v3.runtime.codex import CodexRuntime


def test_load_runtime_config_and_prompt_budgets(tmp_path: Path):
    config_path = tmp_path / "config.toml"
    config_path.write_text(
        """
[hyperparameters]
n_min = 4
n_max = 9

[runtime]
backend = "codex"
model = "gpt-5.5"
effort = "medium"

[prompt_budgets]
roadmap_generation = 11111
review = 2222

[agents.review]
backend = "claude"
model = "sonnet"
effort = "high"

[agents.step_reviewer]
backend = "codex"
model = "gpt-5.4-mini"
effort = "low"
""".strip(),
        encoding="utf-8",
    )

    config = load_config(config_path)
    assert config.runtime.backend == "codex"
    assert config.runtime.model == "gpt-5.5"
    assert config.prompt_budgets.roadmap_generation == 11111
    assert config.prompt_budgets.review == 2222
    resolved_review = resolve_agent_runtime(config.agents.review, config.runtime)
    assert resolved_review.backend == "claude"
    assert resolved_review.model == "sonnet"
    assert resolved_review.effort == "high"
    assert resolved_review.cli_path == default_cli_path("claude")
    resolved_step_reviewer = resolve_agent_runtime(
        config.agents.step_reviewer, config.runtime
    )
    assert resolved_step_reviewer.backend == "codex"
    assert resolved_step_reviewer.model == "gpt-5.4-mini"
    assert resolved_step_reviewer.effort == "low"


def test_build_role_sessions_uses_only_active_v3_roles(tmp_path: Path):
    config = AppConfig()
    sessions = build_role_sessions(
        config,
        tmp_path / "agent_runtime",
        default_workspace=tmp_path / "workspace",
    )
    assert set(sessions) == {
        "thinking",
        "assistant",
        "step_reviewer",
        "review",
        "falsifier",
    }


def test_claude_command_builds_resume_and_schema(tmp_path: Path):
    backend = ClaudeRuntime(
        resolve_agent_runtime(load_config().agents.thinking, load_config().runtime)
    )
    invocation = RuntimeInvocation(
        role="thinking",
        system_prompt="system",
        prompt="prove this",
        transcript=[RuntimeMessage(role="user", content="hello")],
    )
    schema = tmp_path / "schema.json"
    schema.write_text('{"type":"object"}', encoding="utf-8")

    fresh, fresh_stdin = backend.build_fresh_command(invocation, schema)
    resumed, resumed_stdin = backend.build_resume_command(invocation, "session-123", schema)
    assert fresh[1:4] == ["-p", "--output-format", "json"]
    assert "--json-schema" in fresh
    assert resumed[1:5] == ["-p", "-r", "session-123", "--output-format"]
    assert fresh_stdin is not None and invocation.prompt in fresh_stdin
    assert resumed_stdin == invocation.prompt
    assert invocation.prompt not in " ".join(fresh)
    assert invocation.prompt not in " ".join(resumed)


def test_codex_command_builds_json_schema(tmp_path: Path):
    config = load_config()
    runtime = resolve_agent_runtime(config.agents.thinking, config.runtime)
    runtime = runtime.__class__(
        backend="codex",
        model="gpt-5.5",
        effort="high",
        profile="",
        sandbox="workspace-write",
        approval_policy="on-request",
        persist_session=True,
        workspace_mode="shared",
        cli_path="codex",
    )
    backend = CodexRuntime(runtime)
    invocation = RuntimeInvocation(
        role="thinking",
        system_prompt="system",
        prompt="prove this",
        transcript=[RuntimeMessage(role="user", content="hello")],
        cwd=tmp_path,
    )
    schema = tmp_path / "schema.json"
    schema.write_text('{"type":"object"}', encoding="utf-8")

    fresh, fresh_stdin = backend.build_fresh_command(invocation, schema)
    resumed, resumed_stdin = backend.build_resume_command(invocation, "session-xyz", schema)
    assert fresh[:4] == ["codex", "--ask-for-approval", "on-request", "exec"]
    assert "--output-schema" in fresh
    assert resumed[:5] == ["codex", "--ask-for-approval", "on-request", "exec", "resume"]
    assert fresh_stdin is not None and invocation.prompt in fresh_stdin
    assert resumed[-1] == "-"
    assert resumed_stdin == invocation.prompt


class FakeBackend(RuntimeBackend):
    name = "fake"

    def build_fresh_command(self, invocation: RuntimeInvocation, schema_path: Path | None):
        return ["fake"], invocation.prompt

    def build_resume_command(self, invocation: RuntimeInvocation, session_id: str, schema_path: Path | None):
        return ["fake", session_id], invocation.prompt


def test_agent_runtime_session_records_prompt_metadata(tmp_path: Path, monkeypatch):
    async def fake_run(command, cwd, stdin_input=None):
        return ("ok", "")

    monkeypatch.setattr(AgentRuntimeSession, "_run_command", staticmethod(fake_run))

    session = AgentRuntimeSession(
        role="thinking",
        runtime_config=load_config().runtime,
        backend=FakeBackend(load_config().runtime),
        root_dir=tmp_path / "runtime",
        workspace=tmp_path,
    )
    result = asyncio.run(
        session.invoke(
            system_prompt="system",
            transcript=[RuntimeMessage(role="user", content="prior")],
            prompt="current prompt",
            use_native_session=False,
            metadata={
                "callsite": "thinking.generate_roadmaps",
                "document_char_counts": {"memo": 321},
                "transcript_char_counts": {"history": 5},
                "near_limit_chars": 10,
                "explicit_context_only": True,
            },
        )
    )

    result_path = Path(result.metadata["invocation_dir"]) / "result.json"
    payload = json.loads(result_path.read_text(encoding="utf-8"))
    meta = payload["metadata"]
    assert meta["callsite"] == "thinking.generate_roadmaps"
    assert meta["document_char_counts"] == {"memo": 321}
    assert meta["transcript_char_counts"] == {"history": 5}
    assert meta["prompt_chars"] > 0
    assert meta["transcript_chars"] == len("prior")
    assert meta["near_limit"] is True
    assert meta["explicit_context_only"] is True


def test_agent_runtime_session_retries_transient_failures(tmp_path: Path, monkeypatch):
    calls = {"count": 0}

    async def flaky_run(command, cwd, stdin_input=None):
        calls["count"] += 1
        if calls["count"] == 1:
            raise CommandExecutionError(1, command, "", "429 rate limit")
        return ("ok after retry", "")

    monkeypatch.setattr(AgentRuntimeSession, "_run_command", staticmethod(flaky_run))

    runtime = load_config().runtime.__class__(
        backend=load_config().runtime.backend,
        model=load_config().runtime.model,
        effort=load_config().runtime.effort,
        profile=load_config().runtime.profile,
        sandbox=load_config().runtime.sandbox,
        approval_policy=load_config().runtime.approval_policy,
        persist_session=False,
        workspace_mode=load_config().runtime.workspace_mode,
        cli_path=load_config().runtime.cli_path,
        max_retries=1,
        retry_backoff_ms=0,
    )

    session = AgentRuntimeSession(
        role="thinking",
        runtime_config=runtime,
        backend=FakeBackend(runtime),
        root_dir=tmp_path / "runtime",
        workspace=tmp_path,
    )
    result = asyncio.run(
        session.invoke(
            system_prompt="system",
            transcript=[],
            prompt="current prompt",
            use_native_session=False,
            metadata={"callsite": "thinking.generate_roadmaps"},
        )
    )

    assert result.content == "ok after retry"
    assert result.metadata["retry_count"] == 1
    assert result.metadata["retry_reasons"] == ["rate_limit"]
