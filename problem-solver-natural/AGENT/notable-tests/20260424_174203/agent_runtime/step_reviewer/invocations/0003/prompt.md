# Role
step_reviewer

# System Prompt
You are a Step Review Agent in a mathematical proof system. You are intentionally blind to the proof-development transcript. Your job is to independently check whether one proposed step proof rigorously proves the exact requested step from the explicit context provided in the prompt. Be precise, skeptical, and concise.

# Current User Prompt
Independently review this proposed proof step.

Problem:
RMM 2026 Problem 5: In triangle ABC with AB < AC, let O be the circumcenter. Let XYZT be a parallelogram inside triangle ABC such that angle AXB = angle AZC, angle AZB = angle AXC, angle AYB = angle ATC, and angle ATB = angle AYC. Prove that the intersection of diagonals XZ and YT lies on the circumcircle of triangle BOC.

Roadmap summary:
Use real coordinates with BC horizontal and convert the angle swaps into cotangent equations. For each opposite pair with midpoint P, the equations force its diagonal direction to lie in one fixed line through P unless P satisfies two scalar equations. Since the parallelogram gives two non-parallel diagonal directions, those scalar equations must hold; a direct coordinate check then places P on the circle through B, O, C.
Step 1: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate. [PROVED]
Step 2: For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents. [UNPROVED]
Step 3: For a general opposite pair U=P+d and V=P-d, with d=(m,n), translate angle AUB=angle AVC and angle AVB=angle AUC into the two cross-multiplied polynomial equations B(P+d)=C(P-d) and C(P+d)=B(P-d), where B and C denote the two cotangent functions from the previous step. [UNPROVED]
Step 4: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair. [UNPROVED]
Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs. [UNPROVED]
Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0. [UNPROVED]
Step 7: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0. [UNPROVED]
Step 8: Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a^2-bc)/(4a^2+(c-b)^2). [UNPROVED]
Step 9: Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation of the circle through B, O, C and substitute the coordinates of P from the previous step to verify the equation identically. If a^2=bc, then O lies on BC and the same equations give P=(0,0), which lies on the degenerate limiting circle line BOC; otherwise this right-angle case is excluded by the phrase circumcircle of triangle BOC. [UNPROVED]

Explicit context from previously accepted steps:
Established premises from verified checkpoint steps:
- Step 1: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate.
  Proof summary: Step 1 is valid as a coordinate normalization.

Let \(H\) be the foot of the perpendicular from \(A\) to the line \(BC\). Choose coordinates with origin \(H\), \(x\)-axis the line \(BC\) directed from \(B\) to \(C\), and positive \(y\)-axis

Relevant prior memory:
## Frontier
- active step: Step 2: For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents.
- next steps: 2, 3, 4
- open obligations: final_target_link, necessary_direction
- needed proof keys: unit_circumcircle_parallelogram_normalization, coordinate_normalization
- blockers:
  - [FALSE_PROPOSITION] The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).

## Theorem Obligations
- boundary_or_small_cases [covered] :: Handle the boundary, degenerate, or small cases explicitly. steps=1 claims=unit_circumcircle_parallelogram_normalization,coordinate_normalization
- final_target_link [open] :: Combine intermediate claims into the exact original theorem.
- necessary_direction [open] :: Derive the necessary direction / constraints from the hypothesis.

## Proof Index
- coordinate_normalization [trusted] note=coordinate_normalization
  After a similarity, the configuration may be written with \(A=(0,a)\), \(a>0\), \(B=(-b,0)\), \(C=(c,0)\), \(b+c>0\), \(c^2>b^2\); and for nondegenerate parallelogram \(XYZT\),...
- unit_circumcircle_parallelogram_normalization [trusted] note=unit_circumcircle_parallelogram_normalization
  For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the...

## Worker Retrieval
- strategy: Use real coordinates with BC horizontal and convert the angle swaps into cotangent equations. For each opposite pair with midpoint P, the equations force its diagonal direction to lie in one fixed line through P unless P satisfies two scalar equations. Since the parallelogram gives two non-parallel diagonal directions, those scalar equations must hold; a direct coordinate check then places P on the circle through B, O, C. [proposed, attempt 2]
  note: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate.; Fo
- obstruction: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it doe [refuted, attempt 0]
  note: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.
- obstruction: The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\). [refuted, attempt 1]
  note: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.
- claim: The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\). [refuted, attempt 0]
  note: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.
- claim: For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the hypotheses and desired circle incidence, and for parallelogram \(XYZT\) with diagonal midpoint \(p\), one has \(z=2p-x\) and \(t=2p-y\). [argued, attempt 1]
  proof key: unit_circumcircle_parallelogram_normalization
  note: unit_circumcircle_parallelogram_normalization recorded from Roadmap 1, step 1
- claim: After a similarity, the configuration may be written with \(A=(0,a)\), \(a>0\), \(B=(-b,0)\), \(C=(c,0)\), \(b+c>0\), \(c^2>b^2\); and for nondegenerate parallelogram \(XYZT\), with center \(P=(r,s)\), there are nonparallel \(d_1,d_2\) such that \(X=P+d_1,\ Z=P-d_1,\ Y=P+d_2,\ T=P-d_2\). [argued, attempt 2]
  proof key: coordinate_normalization
  note: coordinate_normalization recorded from Roadmap 2, step 1
- strategy: Use complex coordinates with the circumcircle of ABC as the unit circle and eliminate the two parallelogram vertices. [proposed, attempt 1]
  note: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.; For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-

## Nearby Dependencies
- obstruction_refuted_1 --refutes--> refuted_claim_1
- obstruction_1_2_1 --refutes--> strategy_20260424_174203-roadmap-1

Reusable proof notes:
## unit_circumcircle_parallelogram_normalization: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]

## coordinate_normalization: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate.
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]

Step 2 to prove:
For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents.

Proposed proof:
Let \(U=(x,y)\) be an interior point of \(\triangle ABC\). Write
\[
\vec{UA}=(-x,a-y),\qquad \vec{UB}=(-b-x,-y),\qquad \vec{UC}=(c-x,-y).
\]
For two nonzero vectors \(p,q\) forming an angle \(\theta\in(0,\pi)\),
\[
\cot\theta=\frac{p\cdot q}{|\det(p,q)|}.
\]

For \(\angle AUB\),
\[
\vec{UA}\cdot\vec{UB}
=(-x)(-b-x)+(a-y)(-y)
=x(x+b)+y^2-ay,
\]
and
\[
\det(\vec{UA},\vec{UB})
=(-x)(-y)-(a-y)(-b-x)
=a(x+b)-by.
\]
Thus, once this determinant is positive,
\[
\cot\angle AUB
=
\frac{x(x+b)+y^2-ay}{a(x+b)-by}.
\]

For \(\angle AUC\),
\[
\vec{UA}\cdot\vec{UC}
=(-x)(c-x)+(a-y)(-y)
=x^2-cx+y^2-ay,
\]
while
\[
\det(\vec{UA},\vec{UC})
=(-x)(-y)-(a-y)(c-x)
=-a(c-x)+cy.
\]
Hence
\[
|\det(\vec{UA},\vec{UC})|=a(c-x)-cy
\]
provided this quantity is positive, and therefore
\[
\cot\angle AUC
=
\frac{x^2-cx+y^2-ay}{a(c-x)-cy}.
\]

It remains to justify the positivity. Since \(U\) is interior, there exist positive barycentric coefficients \(\alpha,\beta,\gamma>0\), \(\alpha+\beta+\gamma=1\), such that
\[
U=\alpha A+\beta B+\gamma C.
\]
Thus
\[
x=-\beta b+\gamma c,\qquad y=\alpha a.
\]
Then
\[
a(x+b)-by
=a\bigl(-\beta b+\gamma c+b\bigr)-b\alpha a
=a\bigl(\gamma c+b(\alpha+\gamma)\bigr)-ab\alpha
=a\gamma(b+c)>0,
\]
because \(a>0\), \(\gamma>0\), and \(b+c>0\). Similarly,
\[
a(c-x)-cy
=a\bigl(c+\beta b-\gamma c\bigr)-c\alpha a
=a\bigl(\beta b+c(\alpha+\beta)\bigr)-ac\alpha
=a\beta(b+c)>0.
\]

Therefore both displayed denominators are positive for every interior point \(U\). Since \(\cot\theta\) is strictly decreasing, hence injective, on \((0,\pi)\), equality of such angles is exactly equality of their cotangents. This proves Step 2.

Check only whether the proposed proof proves the exact step from the explicit context. Do not rely on any hidden transcript.

Respond in this exact labeled format:
VERDICT: PASS | REJECT | UNKNOWN
GAPS: (list each gap or issue on its own line, or NONE if no gaps)
CONFIDENCE: (a number from 0.0 to 1.0)
REASONING: (brief assessment)
