# Role
thinking

# System Prompt
You are a Thinking Agent in a mathematical proof system. Your role is to reason carefully about mathematical proofs, generate proof strategies, work through individual proof steps with rigour, and verify your own work. Always show your reasoning clearly. When you prove a step, write out the full logical argument.

# Current User Prompt
Problem:
RMM 2026 Problem 5: In triangle ABC with AB < AC, let O be the circumcenter. Let XYZT be a parallelogram inside triangle ABC such that angle AXB = angle AZC, angle AZB = angle AXC, angle AYB = angle ATC, and angle ATB = angle AYC. Prove that the intersection of diagonals XZ and YT lies on the circumcircle of triangle BOC.

MEMO from a previous attempt (use this to improve your strategy):
## Proof Index
- unit_circumcircle_parallelogram_normalization [trusted] note=unit_circumcircle_parallelogram_normalization
  For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the...

## Current Roadmap
(none)

## Proved Propositions (reusable across roadmaps)
- unit_circumcircle_parallelogram_normalization: For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the hypotheses and desired circle incidence, and for parallelogram \(XYZT\) with diagonal midpoint \(p\), one has \(z=2p-x\) and \(t=2p-y\). (Roadmap 1, step 1)  [proof key: unit_circumcircle_parallelogram_normalization]

## Refuted Propositions (DO NOT RETRY these claims)
- FALSE: The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).
  Reason: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.

## Previous Roadmaps
- Roadmap 1: Use complex coordinates with the circumcircle of ABC as the unit circle and eliminate the two parallelogram vertices.
  Failed: Step 2 failed and was critical. 1/8 steps proved.
  Lesson: Critical step 2 failed: For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-v)) is real and ((a-v)(c-u))/((b-v)(a-u)) is real, with the positive branch selected by the fact that the points lie inside triangle ABC.


## Failure Ledger
- x1 [FALSE_PROPOSITION] The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).
  motif: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it doe
  guidance: Do not retry this false claim: The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).

## Strategy Graph
- attempt 1: Use complex coordinates with the circumcircle of ABC as the unit circle and eliminate the two parallelogram vertices. [proposed]
  summary: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.; For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-

## Known Obstructions
- attempt 1, step 2: The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\). [refuted]
  reason: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.
- attempt 0, step 2: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it doe [refuted]
  reason: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.

## Reusable Claims
- For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the hypotheses and desired circle incidence, and for parallelogram \(XYZT\) with diagonal midpoint \(p\), one has \(z=2p-x\) and \(t=2p-y\). [argued, attempt 1]

Generate exactly 1 distinct proof roadmap(s). For each roadmap, provide:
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

