# Role
thinking

# System Prompt
You are a Thinking Agent in a mathematical proof system. Your role is to reason carefully about mathematical proofs, generate proof strategies, work through individual proof steps with rigour, and verify your own work. Always show your reasoning clearly. When you prove a step, write out the full logical argument.

# Current User Prompt
Problem:
RMM 2026 Problem 6: Let k > 1 be an integer, and let S be the set of all (k+1)-tuples X = (x_1, ..., x_{k+1}) of integers with 1 <= x_1 < ... < x_{k+1} <= k^2 + 1. For a permutation sigma of {1, 2, ..., k^2 + 1}, call an element X of S sigma-good if sigma(x_1), sigma(x_2), ..., sigma(x_{k+1}) is monotone. Prove that min_{1<=i<=k} floor(x_i / i) + min_{2<=i<=k+1} floor((k^2 + 2 - x_i) / (k + 2 - i)) >= k + 1 if and only if there exists a permutation sigma such that X is the unique sigma-good tuple in S.

Generate exactly 3 distinct proof roadmap(s). For each roadmap, provide:
  - "approach": a concise description of the proof strategy
  - "steps": a JSON array of STEP OBJECTS with keys:
      - "description": what to prove in that step
      - "obligations": JSON array chosen from
          ["necessary_direction", "sufficiency_direction", "existence_or_construction", "boundary_or_small_cases", "final_target_link"]
    Example:
      [{"description": "Derive the necessary constraints", "obligations": ["necessary_direction"]}]
  - "reasoning": why this approach is promising

STEP DECOMPOSITION RULES:
  - Use 5 to 15 steps. Each step should be a coherent argument unit that an advanced reasoner can carry out and verify in one pass — neither so granular that natural arguments are split mid-thought, nor so coarse that multiple distinct hard ideas are bundled together.
  - Each step must be independently verifiable.
  - The hard parts of the proof should be explicit named steps, not buried in a final 'put it all together' step.
  - If a step involves case analysis with substantively more than 3 different cases, split it.
  - Do NOT use vague steps like 'combine results', 'finish by standard argument', or 'after routine verification' — these hide the actual work and must be replaced with explicit steps.

IMPORTANT: If the problem asks you to 'find all', 'characterize', 'determine which', or 'classify', your roadmap MUST include:
  - A step that derives NECESSARY conditions (constraints on solutions)
  - A step that explicitly verifies SUFFICIENCY (that each candidate actually satisfies the FULL original condition for ALL sub-conditions)
  - A step that checks small cases or boundary cases computationally
A proof that only establishes necessary conditions is INCOMPLETE.

IMPORTANT: If the problem states an equivalence ('if and only if', 'iff', 'equivalent') your roadmap MUST include explicit coverage of BOTH directions. A roadmap that proves only one direction is INCOMPLETE.

IMPORTANT: If the theorem requires existence or construction ('there exists', 'construct', 'build', 'define an object', 'exhibit'), your roadmap MUST include:
  - A step that constructs or exhibits the required object
  - A step that verifies the constructed object satisfies the FULL target property
An existence proof that derives only constraints is INCOMPLETE.

Respond with a JSON array of roadmap objects and nothing else.
CRITICAL: The "steps" field must be an array of STEP OBJECTS, not bare strings.

