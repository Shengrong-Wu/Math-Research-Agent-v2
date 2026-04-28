from pathlib import Path
from types import SimpleNamespace

from math_agent_v3.documents.memo import RoadmapStep
from math_agent_v3.documents.proof_graph import ProofGraphManager, normalize_statement, stable_id


def test_proof_graph_round_trips_and_tolerates_missing_file(tmp_path: Path):
    graph = ProofGraphManager(tmp_path / "proof_graph.json")

    assert graph.stats()["node_count"] == 0

    graph.start_problem("p1", "Problem statement")
    graph.start_roadmap(
        "run-roadmap-1",
        1,
        "Try direct proof",
        [RoadmapStep(1, "Prove lemma A.", "UNPROVED")],
    )

    reloaded = ProofGraphManager(tmp_path / "proof_graph.json")

    assert reloaded.state.problem_id == "p1"
    assert any(node.node_type == "problem" for node in reloaded.state.nodes)
    assert any(node.node_type == "roadmap" for node in reloaded.state.nodes)
    assert reloaded.state.current_path


def test_proof_graph_deduplicates_props_and_records_branch_edges(tmp_path: Path):
    graph = ProofGraphManager(tmp_path / "proof_graph.json")
    graph.start_problem("p1", "Problem statement")
    graph.start_roadmap(
        "r1",
        1,
        "First roadmap",
        [
            RoadmapStep(1, "Set up notation.", "UNPROVED"),
            RoadmapStep(2, "Prove lemma A.", "UNPROVED"),
        ],
    )
    graph.start_roadmap(
        "r2",
        2,
        "Second roadmap",
        [
            RoadmapStep(1, "  Set up   notation. ", "UNPROVED"),
            RoadmapStep(2, "Prove lemma B.", "UNPROVED"),
        ],
    )

    setup_id = stable_id("prop", normalize_statement("Set up notation."))
    setup_nodes = [node for node in graph.state.nodes if node.node_id == setup_id]

    assert len(setup_nodes) == 1
    assert any(edge.edge_type == "branches_from" for edge in graph.state.edges)


def test_proof_graph_records_failures_without_invalidating_prefix(tmp_path: Path):
    graph = ProofGraphManager(tmp_path / "proof_graph.json")
    graph.start_problem("p1", "Problem statement")
    steps = [
        RoadmapStep(1, "Reusable prefix.", "UNPROVED"),
        RoadmapStep(2, "False branch claim.", "UNPROVED"),
    ]
    graph.start_roadmap("r1", 1, "First roadmap", steps)
    attempt_1 = graph.record_step_attempt("r1", steps[0], 1)
    graph.record_step_acceptance(attempt_1, "prefix", "Reusable prefix.", "note-prefix")
    attempt_2 = graph.record_step_attempt("r1", steps[1], 1)
    graph.record_step_failure(
        attempt_2,
        "FALSE_PROPOSITION",
        "False branch claim.",
        "Counterexample found.",
    )

    prefix = graph.get_node(stable_id("prop", normalize_statement("Reusable prefix.")))
    branch = graph.get_node(stable_id("prop", normalize_statement("False branch claim.")))

    assert prefix is not None
    assert prefix.status == "proved"
    assert branch is not None
    assert branch.status == "refuted"
    assert any(node.node_type == "failure" for node in graph.state.nodes)


def test_proof_graph_step_review_rejection_marks_attempt_not_prop_proved(tmp_path: Path):
    graph = ProofGraphManager(tmp_path / "proof_graph.json")
    step = RoadmapStep(1, "Prove a delicate estimate.", "UNPROVED")
    graph.start_problem("p1", "Problem statement")
    graph.start_roadmap("r1", 1, "Try estimate", [step])
    attempt = graph.record_step_attempt("r1", step, 1)
    graph.record_step_self_verification(attempt)
    graph.record_step_review(
        attempt,
        SimpleNamespace(
            verdict="REJECT",
            has_gaps=True,
            gaps=["Uniformity is missing."],
            confidence=0.8,
            reasoning="The proof only handles fixed modulus.",
            format_valid=True,
        ),
    )

    attempt_node = graph.get_node(attempt)
    prop = graph.get_node(stable_id("prop", normalize_statement(step.description)))

    assert attempt_node is not None
    assert attempt_node.status == "review_rejected"
    assert prop is not None
    assert prop.status == "suspect"
    assert any(node.node_type == "failure" for node in graph.state.nodes)


def test_proof_graph_renderers_surface_relevant_memory(tmp_path: Path):
    graph = ProofGraphManager(tmp_path / "proof_graph.json")
    step = RoadmapStep(1, "Prove base case.", "UNPROVED")
    graph.start_problem("p1", "Problem statement")
    graph.start_roadmap("r1", 1, "Try induction", [step])
    attempt = graph.record_step_attempt("r1", step, 1)
    graph.record_step_acceptance(attempt, "base_case", "Prove base case.", "note-base")
    graph.record_roadmap_review("r1", False, ["Induction step missing."], "Gap remains.")

    planner = graph.render_for_planner(max_chars=5_000)
    worker = graph.render_for_worker("Need the base case.", max_chars=5_000)
    reviewer = graph.render_for_reviewer(cited_prop_ids=["base_case"], max_chars=5_000)

    assert "Proof DAG Current Path" in planner
    assert "Induction step missing." in planner
    assert "note-base" in worker
    assert "Proof DAG Trust Summary" in reviewer
