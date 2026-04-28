"""Configuration loading and validation for Math Agent v3."""

from __future__ import annotations

import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path

if sys.version_info >= (3, 12):
    import tomllib
else:
    try:
        import tomllib
    except ModuleNotFoundError:  # pragma: no cover - py311 fallback
        import tomli as tomllib  # type: ignore[no-redef]

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

VALID_BACKENDS = frozenset({"claude", "codex"})
VALID_WORKSPACE_MODES = frozenset({"shared", "per_run", "per_task"})

DEFAULT_MODELS: dict[str, str] = {
    "claude": "sonnet",
    "codex": "gpt-5.5",
}

KNOWN_MODELS: dict[str, list[str]] = {
    "claude": ["opus", "sonnet"],
    "codex": ["gpt-5.5", "gpt-5.4", "gpt-5.4-mini", "o3"],
}

DEFAULT_CLI_PATHS: dict[str, str] = {
    "claude": shutil.which("claude") or "/Users/wsr_sg/.local/bin/claude",
    "codex": shutil.which("codex") or "/opt/homebrew/bin/codex",
}

_LEGACY_PROVIDER_TO_BACKEND = {
    "anthropic": "claude",
    "openai": "codex",
    "deepseek": "codex",
    "gemini": "codex",
}


@dataclass(frozen=True)
class Hyperparameters:
    """Tunable search parameters for the Thinking Agent."""

    n_min: int = 5
    n_max: int = 15
    C: int = 8
    K: int = 3

    @property
    def N(self) -> int:  # noqa: N802
        return self.n_max


@dataclass(frozen=True)
class PromptBudgetConfig:
    """Hard character budgets for prompt assembly by call site."""

    roadmap_generation: int = 60_000
    step_work: int = 12_000
    proof_compilation: int = 140_000
    review: int = 24_000
    falsifier: int = 40_000
    near_limit_chars: int = 750_000


@dataclass(frozen=True)
class RuntimeConfig:
    """Fully-resolved CLI runtime configuration."""

    backend: str = "codex"
    model: str = ""
    effort: str = "medium"
    profile: str = ""
    sandbox: str = "workspace-write"
    approval_policy: str = "on-request"
    persist_session: bool = True
    workspace_mode: str = "shared"
    cli_path: str = ""
    max_retries: int = 2
    retry_backoff_ms: int = 500


@dataclass(frozen=True)
class AgentRuntimeConfig:
    """Per-agent runtime overrides."""

    backend: str = ""
    model: str = ""
    effort: str = ""
    profile: str = ""
    sandbox: str = ""
    approval_policy: str = ""
    persist_session: bool | None = None
    workspace_mode: str = ""
    cli_path: str = ""
    max_retries: int | None = None
    retry_backoff_ms: int | None = None


@dataclass(frozen=True)
class AgentConfigs:
    thinking: AgentRuntimeConfig = field(default_factory=AgentRuntimeConfig)
    assistant: AgentRuntimeConfig = field(default_factory=AgentRuntimeConfig)
    step_reviewer: AgentRuntimeConfig = field(default_factory=AgentRuntimeConfig)
    review: AgentRuntimeConfig = field(default_factory=AgentRuntimeConfig)
    falsifier: AgentRuntimeConfig = field(default_factory=AgentRuntimeConfig)


@dataclass(frozen=True)
class AppConfig:
    hyper: Hyperparameters = field(default_factory=Hyperparameters)
    prompt_budgets: PromptBudgetConfig = field(default_factory=PromptBudgetConfig)
    runtime: RuntimeConfig = field(default_factory=RuntimeConfig)
    agents: AgentConfigs = field(default_factory=AgentConfigs)
    problem_id: str = ""
    suite: str = ""
    runs_dir: Path = field(default_factory=lambda: _PROJECT_ROOT / "runs")


def _normalize_backend(name: str) -> str:
    raw = (name or "").strip().lower()
    if raw in VALID_BACKENDS:
        return raw
    if raw in _LEGACY_PROVIDER_TO_BACKEND:
        return _LEGACY_PROVIDER_TO_BACKEND[raw]
    return "claude"


def default_cli_path(backend: str) -> str:
    return DEFAULT_CLI_PATHS.get(_normalize_backend(backend), "")


def _normalize_cli_path(backend: str, cli_path: str) -> str:
    return cli_path or default_cli_path(backend)


def _normalize_workspace_mode(mode: str) -> str:
    if mode in VALID_WORKSPACE_MODES:
        return mode
    return "shared"


def _normalize_runtime(raw: dict) -> RuntimeConfig:
    backend = _normalize_backend(raw.get("backend", raw.get("name", "claude")))
    return RuntimeConfig(
        backend=backend,
        model=raw.get("model", "") or DEFAULT_MODELS.get(backend, ""),
        effort=str(raw.get("effort", "low") or "low"),
        profile=str(raw.get("profile", "")),
        sandbox=str(raw.get("sandbox", "workspace-write") or "workspace-write"),
        approval_policy=str(raw.get("approval_policy", "on-request") or "on-request"),
        persist_session=bool(raw.get("persist_session", True)),
        workspace_mode=_normalize_workspace_mode(
            str(raw.get("workspace_mode", "shared") or "shared")
        ),
        cli_path=_normalize_cli_path(backend, str(raw.get("cli_path", ""))),
        max_retries=max(0, int(raw.get("max_retries", 2))),
        retry_backoff_ms=max(0, int(raw.get("retry_backoff_ms", 500))),
    )


def _load_agent_runtime(raw: dict) -> AgentRuntimeConfig:
    backend = _normalize_backend(raw.get("backend", raw.get("name", ""))) if raw else ""
    persist_session = raw.get("persist_session", None)
    if persist_session is not None:
        persist_session = bool(persist_session)
    return AgentRuntimeConfig(
        backend=backend if raw else "",
        model=raw.get("model", "") if raw else "",
        effort=str(raw.get("effort", "")) if raw else "",
        profile=str(raw.get("profile", "")) if raw else "",
        sandbox=str(raw.get("sandbox", "")) if raw else "",
        approval_policy=str(raw.get("approval_policy", "")) if raw else "",
        persist_session=persist_session,
        workspace_mode=str(raw.get("workspace_mode", "")) if raw else "",
        cli_path=str(raw.get("cli_path", "")) if raw else "",
        max_retries=(
            max(0, int(raw.get("max_retries", 0))) if raw and raw.get("max_retries") is not None else None
        ),
        retry_backoff_ms=(
            max(0, int(raw.get("retry_backoff_ms", 0)))
            if raw and raw.get("retry_backoff_ms") is not None
            else None
        ),
    )


def resolve_agent_runtime(
    agent_cfg: AgentRuntimeConfig,
    shared: RuntimeConfig,
) -> RuntimeConfig:
    """Return the resolved runtime config for a specific agent role."""

    backend = agent_cfg.backend or shared.backend
    model = agent_cfg.model or shared.model or DEFAULT_MODELS.get(backend, "")
    effort = agent_cfg.effort or shared.effort
    profile = agent_cfg.profile or shared.profile
    sandbox = agent_cfg.sandbox or shared.sandbox
    approval_policy = agent_cfg.approval_policy or shared.approval_policy
    persist_session = (
        agent_cfg.persist_session
        if agent_cfg.persist_session is not None
        else shared.persist_session
    )
    max_retries = (
        agent_cfg.max_retries
        if agent_cfg.max_retries is not None
        else shared.max_retries
    )
    retry_backoff_ms = (
        agent_cfg.retry_backoff_ms
        if agent_cfg.retry_backoff_ms is not None
        else shared.retry_backoff_ms
    )
    workspace_mode = _normalize_workspace_mode(
        agent_cfg.workspace_mode or shared.workspace_mode
    )
    if agent_cfg.cli_path:
        cli_path = agent_cfg.cli_path
    elif backend == shared.backend:
        cli_path = _normalize_cli_path(backend, shared.cli_path)
    else:
        cli_path = default_cli_path(backend)
    return RuntimeConfig(
        backend=backend,
        model=model,
        effort=effort,
        profile=profile,
        sandbox=sandbox,
        approval_policy=approval_policy,
        persist_session=persist_session,
        workspace_mode=workspace_mode,
        cli_path=cli_path,
        max_retries=max_retries,
        retry_backoff_ms=retry_backoff_ms,
    )


def load_config(path: Path | None = None) -> AppConfig:
    """Load configuration from TOML, falling back to natural-solver defaults."""

    if path is None:
        path = _PROJECT_ROOT / "configs" / "default.toml"
    if not path.exists():
        return AppConfig()

    with open(path, "rb") as f:
        raw = tomllib.load(f)

    hyper_raw = raw.get("hyperparameters", {})
    runtime_raw = raw.get("runtime", raw.get("provider", {}))
    agents_raw = raw.get("agents", {})
    budgets_raw = raw.get("prompt_budgets", {})

    old_n = hyper_raw.get("N", None)
    if "n_min" in hyper_raw or "n_max" in hyper_raw:
        n_min = hyper_raw.get("n_min", 5)
        n_max = hyper_raw.get("n_max", 15)
    elif old_n is not None:
        n_min = max(3, old_n - 2)
        n_max = old_n + 5
    else:
        n_min, n_max = 5, 15

    agents = AgentConfigs(
        thinking=_load_agent_runtime(agents_raw.get("thinking", {})),
        assistant=_load_agent_runtime(agents_raw.get("assistant", {})),
        step_reviewer=_load_agent_runtime(agents_raw.get("step_reviewer", {})),
        review=_load_agent_runtime(agents_raw.get("review", {})),
        falsifier=_load_agent_runtime(agents_raw.get("falsifier", {})),
    )

    return AppConfig(
        hyper=Hyperparameters(
            n_min=int(n_min),
            n_max=int(max(n_min, n_max)),
            C=int(hyper_raw.get("C", 8)),
            K=int(hyper_raw.get("K", 3)),
        ),
        prompt_budgets=PromptBudgetConfig(
            roadmap_generation=int(budgets_raw.get("roadmap_generation", 60_000)),
            step_work=int(budgets_raw.get("step_work", 12_000)),
            proof_compilation=int(budgets_raw.get("proof_compilation", 140_000)),
            review=int(budgets_raw.get("review", 24_000)),
            falsifier=int(budgets_raw.get("falsifier", 40_000)),
            near_limit_chars=int(budgets_raw.get("near_limit_chars", 750_000)),
        ),
        runtime=_normalize_runtime(runtime_raw),
        agents=agents,
        problem_id=str(raw.get("problem_id", "")),
        suite=str(raw.get("suite", "")),
        runs_dir=Path(raw.get("runs_dir", _PROJECT_ROOT / "runs")),
    )
