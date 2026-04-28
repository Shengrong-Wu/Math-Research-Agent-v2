"""Factory helpers for runtime sessions."""

from __future__ import annotations

from pathlib import Path

from math_agent_v3.config import AppConfig, RuntimeConfig, resolve_agent_runtime
from math_agent_v3.runtime.base import AgentRuntimeSession, RuntimeBackend
from math_agent_v3.runtime.claude import ClaudeRuntime
from math_agent_v3.runtime.codex import CodexRuntime


def build_backend(config: RuntimeConfig) -> RuntimeBackend:
    if config.backend == "claude":
        return ClaudeRuntime(config)
    if config.backend == "codex":
        return CodexRuntime(config)
    raise ValueError(f"Unsupported runtime backend: {config.backend}")


def build_role_sessions(
    config: AppConfig,
    runtime_root: Path,
    *,
    default_workspace: Path,
    cli_workspace: Path | None = None,
) -> dict[str, AgentRuntimeSession]:
    """Build one runtime session per agent role."""

    shared = config.runtime
    cli_workspace = cli_workspace or default_workspace
    sessions: dict[str, AgentRuntimeSession] = {}

    for role in ("thinking", "assistant", "step_reviewer", "review", "falsifier"):
        resolved = resolve_agent_runtime(getattr(config.agents, role), shared)
        sessions[role] = AgentRuntimeSession(
            role=role,
            runtime_config=resolved,
            backend=build_backend(resolved),
            root_dir=runtime_root / role,
            workspace=default_workspace,
        )

    return sessions
