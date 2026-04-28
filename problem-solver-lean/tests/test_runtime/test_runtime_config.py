from __future__ import annotations

import asyncio
import json
from pathlib import Path

import pytest

from math_agent.config import AppConfig, default_cli_path, load_config, resolve_agent_runtime, runtime_capabilities
from math_agent.runtime import AgentRuntimeSession, RuntimeInvocation, RuntimeMessage, build_role_sessions
from math_agent.runtime.base import CommandExecutionError, RuntimeBackend
from math_agent.runtime.claude import ClaudeRuntime
from math_agent.runtime.codex import CodexRuntime
from math_agent.runtime.factory import build_backend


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

[agents.formalizer]
backend = "codex"
model = "gpt-5.4-mini"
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
    resolved_formalizer = resolve_agent_runtime(config.agents.formalizer, config.runtime)
    assert resolved_formalizer.backend == "codex"
    assert resolved_formalizer.model == "gpt-5.4-mini"


def test_load_config_accepts_legacy_provider_alias_and_skip_lean_false(tmp_path: Path):
    config_path = tmp_path / "config.toml"
    config_path.write_text(
        """
[hyperparameters]
skip_lean = false

[provider]
name = "claude"
model = "sonnet"

[agents.review]
name = "claude"
model = "sonnet"
""".strip(),
        encoding="utf-8",
    )

    config = load_config(config_path)
    assert config.runtime.backend == "claude"
    assert config.runtime.model == "sonnet"
    assert config.lean_mode == "advisory"
    resolved_review = resolve_agent_runtime(config.agents.review, config.runtime)
    assert resolved_review.backend == "claude"
    assert resolved_review.cli_path == default_cli_path("claude")


def test_load_config_warns_on_full_and_legacy_agents_cli(tmp_path: Path, caplog):
    config_path = tmp_path / "config.toml"
    config_path.write_text(
        """
[hyperparameters]
lean_mode = "full"

[agents.cli]
backend = "claude"
""".strip(),
        encoding="utf-8",
    )

    with caplog.at_level("WARNING"):
        config = load_config(config_path)

    assert config.lean_mode == "advisory"
    assert "lean_mode=full" in caplog.text
    assert "Ignoring legacy [agents.cli]" in caplog.text


def test_build_role_sessions_uses_only_active_v3_roles(tmp_path: Path):
    config = AppConfig()
    sessions = build_role_sessions(
        config,
        tmp_path / "agent_runtime",
        default_workspace=tmp_path / "workspace",
    )
    assert set(sessions) == {"thinking", "formalizer", "assistant", "review", "falsifier"}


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
        resume_mode="native",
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


@pytest.mark.parametrize(
    "backend_name",
    [
        "codex",
        "claude",
    ],
)
def test_build_backend_supports_all_declared_backends(backend_name: str):
    runtime = load_config().runtime.__class__(
        backend=backend_name,
        model="test-model",
        effort="low",
        profile="",
        sandbox="workspace-write",
        approval_policy="on-request",
        resume_mode="explicit",
        persist_session=False,
        workspace_mode="shared",
        cli_path=default_cli_path(backend_name),
    )

    backend = build_backend(runtime)
    assert backend.name == backend_name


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
    assert meta["resume_mode"] == "explicit"


def test_load_config_defaults_to_explicit_replay_for_cli_backend(tmp_path: Path):
    config_path = tmp_path / "config.toml"
    config_path.write_text(
        """
[runtime]
backend = "codex"
""".strip(),
        encoding="utf-8",
    )

    config = load_config(config_path)
    assert config.runtime.backend == "codex"
    assert config.runtime.model == "gpt-5.5"
    assert config.runtime.resume_mode == "explicit"
    assert config.runtime.persist_session is False
    caps = runtime_capabilities(config.runtime)
    assert caps.allow_native_resume is True
    assert caps.safe_input_chars > 0


def test_load_config_persist_session_alias_maps_to_native_resume(tmp_path: Path):
    config_path = tmp_path / "config.toml"
    config_path.write_text(
        """
[runtime]
backend = "codex"
persist_session = true
""".strip(),
        encoding="utf-8",
    )

    config = load_config(config_path)
    assert config.runtime.resume_mode == "native"
    assert config.runtime.persist_session is True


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
