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

Step 2: For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-v)) is real and ((a-v)(c-u))/((b-v)(a-u)) is real, with the positive branch selected by the fact that the points lie inside triangle ABC.

Candidate proof:
Step 2 is not correct as stated, so it cannot be proved rigorously under the usual meaning of the angles.

Assume \(A,B,C\) are counterclockwise and \(U,V\) are interior points. For any interior point \(Q\),

\[
\arg \frac{b-q}{a-q}= \angle AQB,\qquad
\arg \frac{c-q}{a-q}= -\angle AQC,
\]

because \(Q\) lies on the same side of \(AB\) as \(C\), but on the same side of \(AC\) as \(B\), giving opposite orientations for the two directed angles.

Hence

\[
\arg\frac{(b-u)(c-v)}{(a-u)(a-v)}
=
\angle AUB-\angle AVC.
\]

Therefore

\[
\angle AUB=\angle AVC
\]

is equivalent to

\[
\frac{(b-u)(c-v)}{(a-u)(a-v)}\in \mathbb R_{>0}.
\]

Similarly,

\[
\angle AVB=\angle AUC
\]

is equivalent to

\[
\frac{(b-v)(c-u)}{(a-v)(a-u)}\in \mathbb R_{>0}.
\]

These are the realness conditions selected by the inside-triangle branch.

By contrast, the first ratio in the proposed Step 2 satisfies

\[
\arg\frac{(a-u)(c-v)}{(b-u)(a-v)}
=
-\angle AUB-\angle AVC.
\]

Thus its realness means

\[
\angle AUB+\angle AVC=\pi
\]

in the nondegenerate interior case, not \(\angle AUB=\angle AVC\). The second proposed ratio has the same issue.

So the valid replacement for Step 2 should be:

\[
\boxed{
\frac{(b-u)(c-v)}{(a-u)(a-v)}\in \mathbb R_{>0},
\qquad
\frac{(b-v)(c-u)}{(a-v)(a-u)}\in \mathbb R_{>0}.
}
\]

The roadmap’s stated formulas correspond to supplementary angle relations, so later steps depending on them need revision.

Determine whether the candidate proof establishes the EXACT requested step.

Respond in this exact format:
OUTCOME: <PROVED | REFUTED_STEP | PROVED_DIFFERENT_CLAIM | FAILED>
EXPLANATION: <1-3 sentences>
DERIVED_CLAIM: <if PROVED_DIFFERENT_CLAIM, state the claim proved; otherwise NONE>
FALSE_CLAIM: <if REFUTED_STEP, state the false claim; otherwise NONE>

Rules:
- PROVED means the proof correctly proves the exact stated step.
- REFUTED_STEP means the proof shows the step is false or gives a counterexample.
- PROVED_DIFFERENT_CLAIM means the argument proves a different or weaker claim than the requested step.
- FAILED means the proof has logical gaps, unjustified claims, or does not reach the claimed conclusion.
- A proof that refutes the step is NOT PROVED.

