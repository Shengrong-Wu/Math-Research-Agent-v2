# Role
thinking

# System Prompt
You are a Thinking Agent in a mathematical proof system. Your role is to reason carefully about mathematical proofs, generate proof strategies, work through individual proof steps with rigour, and verify your own work. Always show your reasoning clearly. When you prove a step, write out the full logical argument.

# Current User Prompt
Problem: RMM 2026 Problem 5: In triangle ABC with AB < AC, let O be the circumcenter. Let XYZT be a parallelogram inside triangle ABC such that angle AXB = angle AZC, angle AZB = angle AXC, angle AYB = angle ATC, and angle ATB = angle AYC. Prove that the intersection of diagonals XZ and YT lies on the circumcircle of triangle BOC.

Overall proof roadmap:
Use complex coordinates with the circumcircle of ABC as the unit circle and eliminate the two parallelogram vertices.
Step 1: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y. [PROVED]
Step 2: For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-v)) is real and ((a-v)(c-u))/((b-v)(a-u)) is real, with the positive branch selected by the fact that the points lie inside triangle ABC. [UNPROVED]
Step 3: From the sum of the two directed-angle equalities prove that B,C,u,v are concyclic; in complex form, ((u-b)(v-c))/((u-c)(v-b)) is real. [UNPROVED]
Step 4: Use |a|=|b|=|c|=1 and v=2p-u to rewrite the two realness equations as polynomial equations in u and conj(u), whose coefficients depend only on p and conj(p). [UNPROVED]
Step 5: Eliminate conj(u) between these equations and factor the resulting expression. Show that, unless K=(b+c)p conj(p)-p-bc conj(p) vanishes, there is at most one possible value of u for a valid pair with midpoint p. [UNPROVED]
Step 6: Apply the previous step to u=x and u=y. Since X and Y are distinct vertices of a nondegenerate parallelogram, the same midpoint p yields two valid values, so K=0. [UNPROVED]
Step 7: Identify K=0 as the equation of the circle through 0,b,c, which is exactly the circumcircle of triangle BOC. [UNPROVED]
Step 8: Check the excluded denominator cases u in {a,b,c}, v in {a,b,c}, and the limiting case b+c=0 separately; the inside-triangle hypothesis rules out vertex coincidences, and the limiting equation gives the same circle or degenerate line conclusion. [UNPROVED]

Context from previous steps:
Established premises from verified checkpoint steps:
- Step 1: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.
  Proof summary: Let \(R\) be the circumradius of \(\triangle ABC\). Since \(A,B,C\) are non-collinear, \(R>0\). Identify the plane with the complex plane after choosing an orientation-preserving orthonormal coordinate system with origin at \(O\), and then 

Relevant prior memory:
## Frontier
- active step: Step 2: For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-v)) is real and ((a-v)(c-u))/((b-v)(a-u)) is real, with the positive branch selected by the fact that the points lie inside triangle ABC.
- next steps: 2, 3, 4
- open obligations: boundary_or_small_cases, final_target_link, necessary_direction
- needed proof keys: unit_circumcircle_parallelogram_normalization

## Theorem Obligations
- boundary_or_small_cases [open] :: Handle the boundary, degenerate, or small cases explicitly.
- existence_or_construction [covered] :: Construct or exhibit the required object and verify it works. steps=1 claims=unit_circumcircle_parallelogram_normalization
- final_target_link [open] :: Combine intermediate claims into the exact original theorem.
- necessary_direction [open] :: Derive the necessary direction / constraints from the hypothesis.

## Proof Index
- unit_circumcircle_parallelogram_normalization [trusted] note=unit_circumcircle_parallelogram_normalization
  For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the...

## Worker Retrieval
- claim: For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the hypotheses and desired circle incidence, and for parallelogram \(XYZT\) with diagonal midpoint \(p\), one has \(z=2p-x\) and \(t=2p-y\). [argued, attempt 1]
  proof key: unit_circumcircle_parallelogram_normalization
  note: unit_circumcircle_parallelogram_normalization recorded from Roadmap 1, step 1
- strategy: Use complex coordinates with the circumcircle of ABC as the unit circle and eliminate the two parallelogram vertices. [proposed, attempt 1]
  note: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.; For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-

Reusable proof notes:
## unit_circumcircle_parallelogram_normalization: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]

Step 2: For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-v)) is real and ((a-v)(c-u))/((b-v)(a-u)) is real, with the positive branch selected by the fact that the points lie inside triangle ABC.

Prove this step. Show all reasoning and write a complete, rigorous proof for this step.

