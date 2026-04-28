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
Step 2: For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents. [PROVED]
Step 3: For a general opposite pair U=P+d and V=P-d, with d=(m,n), translate angle AUB=angle AVC and angle AVB=angle AUC into the two cross-multiplied polynomial equations B(P+d)=C(P-d) and C(P+d)=B(P-d), where B and C denote the two cotangent functions from the previous step. [PROVED]
Step 4: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair. [PROVED]
Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs. [PROVED]
Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0. [PROVED]
Step 7: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0. [UNPROVED]
Step 8: Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a^2-bc)/(4a^2+(c-b)^2). [UNPROVED]
Step 9: Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation of the circle through B, O, C and substitute the coordinates of P from the previous step to verify the equation identically. If a^2=bc, then O lies on BC and the same equations give P=(0,0), which lies on the degenerate limiting circle line BOC; otherwise this right-angle case is excluded by the phrase circumcircle of triangle BOC. [UNPROVED]

Explicit context from previously accepted steps:
Established premises from verified checkpoint steps:
- Step 1: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate.
  Proof summary: Step 1 is valid as a coordinate normalization.

Let \(H\) be the foot of the perpendicular from \(A\) to the line \(BC\). Choose coordinates with origin \(H\), \(x\)-axis the line \(BC\) directed from \(B\) to \(C\), and positive \(y\)-axis
- Step 2: For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents.
  Proof summary: Let \(U=(x,y)\) be an interior point of \(\triangle ABC\). Write
\[
\vec{UA}=(-x,a-y),\qquad \vec{UB}=(-b-x,-y),\qquad \vec{UC}=(c-x,-y).
\]
For two nonzero vectors \(p,q\) forming an angle \(\theta\in(0,\pi)\),
\[
\cot\theta=\frac{p\cdot q
- Step 3: For a general opposite pair U=P+d and V=P-d, with d=(m,n), translate angle AUB=angle AVC and angle AVB=angle AUC into the two cross-multiplied polynomial equations B(P+d)=C(P-d) and C(P+d)=B(P-d), where B and C denote the two cotangent functions from the previous step.
  Proof summary: Let

\[
\mathcal B(x,y)=\frac{x(x+b)+y^2-ay}{a(x+b)-by},
\qquad
\mathcal C(x,y)=\frac{x^2-cx+y^2-ay}{a(c-x)-cy}.
\]

By Step 2, for every interior point \(W=(x,y)\),

\[
\mathcal B(W)=\cot \angle AWB,\qquad
\mathcal C(W)=\cot \angle AWC,
\]
- Step 4: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair.
  Proof summary: Proof of Step 4.

Let \(U=P+d\) and \(V=P-d\). Write
\[
U=(r+m,s+n),\qquad V=(r-m,s-n),
\]
and set \(h=a-s\). For a point \(W=(x,y)\), put
\[
\ell(W)=a-y,\qquad Q(W)=x^2+y^2-ay=x^2+\ell(W)^2-a\ell(W).
\]
Then the numerator and denominator o
- Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs.
  Proof summary: Proof of Step 5.

Write \(\lambda=a-y\). For \(W=(x,y)\), set
\[
Q(W)=x^2+\lambda^2-a\lambda.
\]
Then
\[
\mathcal B(W)=\frac{Q(W)+bx}{ax+b\lambda},\qquad
\mathcal C(W)=\frac{Q(W)-cx}{c\lambda-ax}.
\]
For
\[
U=P+d=(r+m,s+n),\qquad V=P-d=(r-m
- Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0.
  Proof summary: Let \(U=P+d\), \(V=P-d\), where \(d=(m,n)\ne(0,0)\), and write \(h=a-s\). Since \(U,V\) are interior points of the triangle and the triangle is convex, \(P=(r,s)\) is also interior, so
\[
0<s<a,\qquad h=a-s>0.
\]

Assume first that \(n\ne0\

Relevant prior memory:
## Frontier
- active step: Step 7: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0.
- next steps: 7, 8, 9
- needed proof keys: coordinate_normalization, opposite_pair_angle_swap_polynomial_equiv, unit_circumcircle_parallelogram_normalization, step5_factor_or_linear_condition
- blockers:
  - [FALSE_PROPOSITION] The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).

## Theorem Obligations
- boundary_or_small_cases [covered] :: Handle the boundary, degenerate, or small cases explicitly. steps=1,5,6 claims=unit_circumcircle_parallelogram_normalization,coordinate_normalization,step5_factor_or_linear_condition,admissible_direction_linear_constraint
- final_target_link [covered] :: Combine intermediate claims into the exact original theorem. steps=6 claims=admissible_direction_linear_constraint
- necessary_direction [covered] :: Derive the necessary direction / constraints from the hypothesis. steps=2,3,4,5 claims=cot_AUB_AUC_formulas,opposite_pair_angle_swap_polynomial_equiv,opposite_pair_constraint,step5_factor_or_linear_condition

## Proof Index
- coordinate_normalization [trusted] note=coordinate_normalization
  After a similarity, the configuration may be written with \(A=(0,a)\), \(a>0\), \(B=(-b,0)\), \(C=(c,0)\), \(b+c>0\), \(c^2>b^2\); and for nondegenerate parallelogram \(XYZT\),...
- opposite_pair_angle_swap_polynomial_equiv [trusted] note=opposite_pair_angle_swap_polynomial_equiv
  For any admissible opposite pair \(U=P+d,\ V=P-d\) inside \(\triangle ABC\), the angle-swap conditions \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) are equivalent to...
- step5_factor_or_linear_condition [trusted] note=step5_factor_or_linear_condition
  Under the Step 3 equations \(E_1=E_2=0\) and the Step 4 constraint, with \(P=(r,s)\), \(d=(m,n)\), \(h=a-s\), \(M=2ar-(c-b)(a-h)\), and \(N=a^2-2ah+bc+(c-b)r\), if \(n\ne0\) and...
- unit_circumcircle_parallelogram_normalization [trusted] note=unit_circumcircle_parallelogram_normalization
  For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the...

## Worker Retrieval
- strategy: Use real coordinates with BC horizontal and convert the angle swaps into cotangent equations. For each opposite pair with midpoint P, the equations force its diagonal direction to lie in one fixed line through P unless P satisfies two scalar equations. Since the parallelogram gives two non-parallel diagonal directions, those scalar equations must hold; a direct coordinate check then places P on the circle through B, O, C. [proposed, attempt 2]
  note: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate.; Fo
- claim: After a similarity, the configuration may be written with \(A=(0,a)\), \(a>0\), \(B=(-b,0)\), \(C=(c,0)\), \(b+c>0\), \(c^2>b^2\); and for nondegenerate parallelogram \(XYZT\), with center \(P=(r,s)\), there are nonparallel \(d_1,d_2\) such that \(X=P+d_1,\ Z=P-d_1,\ Y=P+d_2,\ T=P-d_2\). [argued, attempt 2]
  proof key: coordinate_normalization
  note: coordinate_normalization recorded from Roadmap 2, step 1
- claim: For any admissible opposite pair \(U=P+d,\ V=P-d\) inside \(\triangle ABC\), the angle-swap conditions \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) are equivalent to \(\mathcal B(P+d)=\mathcal C(P-d)\) and \(\mathcal C(P+d)=\mathcal B(P-d)\), equivalently to the two stated cross-multiplied polynomial equations since all denominators are positive. [argued, attempt 2]
  proof key: opposite_pair_angle_swap_polynomial_equiv
  note: opposite_pair_angle_swap_polynomial_equiv recorded from Roadmap 2, step 3
- claim: For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the hypotheses and desired circle incidence, and for parallelogram \(XYZT\) with diagonal midpoint \(p\), one has \(z=2p-x\) and \(t=2p-y\). [argued, attempt 1]
  proof key: unit_circumcircle_parallelogram_normalization
  note: unit_circumcircle_parallelogram_normalization recorded from Roadmap 1, step 1
- obstruction: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it doe [refuted, attempt 0]
  note: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.
- strategy: Use complex coordinates with the circumcircle of ABC as the unit circle and eliminate the two parallelogram vertices. [proposed, attempt 1]
  note: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.; For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-
- claim: Under the Step 3 equations \(E_1=E_2=0\) and the Step 4 constraint, with \(P=(r,s)\), \(d=(m,n)\), \(h=a-s\), \(M=2ar-(c-b)(a-h)\), and \(N=a^2-2ah+bc+(c-b)r\), if \(n\ne0\) and \(t=m/n\) then \((rt-h)(ht+r)(Mt+N)=0\); if \(n=0\), then \(Mm+Nn=0\) unless \(P\pm d=A\). [argued, attempt 2]
  proof key: step5_factor_or_linear_condition
  note: step5_factor_or_linear_condition recorded from Roadmap 2, step 5
- claim: For any admissible interior opposite pair \(U=P+d,\ V=P-d\) with \(P=(r,s)\), \(d=(m,n)\ne(0,0)\), under the standing assumptions \(c^2>b^2\) and \(b+c>0\), one has \(n\ne0\) and \(M(P)m+N(P)n=0\). [argued, attempt 2]
  proof key: admissible_direction_linear_constraint
  note: admissible_direction_linear_constraint recorded from Roadmap 2, step 6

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

## opposite_pair_angle_swap_polynomial_equiv: For a gener

[... truncated for prompt budget ...]

qual to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs.
[compacted older proof note]
=== Step 5 [PROVED] === Verification: proved [...]

Step 7 to prove:
Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0.

Proposed proof:
For the opposite pair \(X,Z\), write
\[
X=P+d_1,\qquad Z=P-d_1,\qquad d_1=(m_1,n_1).
\]
The given angle conditions
\[
\angle AXB=\angle AZC,\qquad \angle AZB=\angle AXC
\]
are exactly the admissible opposite-pair conditions from Step 6. Therefore Step 6 gives
\[
M(P)m_1+N(P)n_1=0.
\]

Similarly, for the opposite pair \(Y,T\), write
\[
Y=P+d_2,\qquad T=P-d_2,\qquad d_2=(m_2,n_2).
\]
The given angle conditions
\[
\angle AYB=\angle ATC,\qquad \angle ATB=\angle AYC
\]
again match the hypotheses of Step 6, so
\[
M(P)m_2+N(P)n_2=0.
\]

Thus the vector \((M(P),N(P))\) is orthogonal to both \(d_1\) and \(d_2\):
\[
\begin{pmatrix}
m_1 & n_1\\
m_2 & n_2
\end{pmatrix}
\begin{pmatrix}
M(P)\\
N(P)
\end{pmatrix}
=
\begin{pmatrix}
0\\
0
\end{pmatrix}.
\]

Because the parallelogram is nondegenerate, its two diagonals are not parallel, so \(d_1\) and \(d_2\) are nonparallel. Hence
\[
m_1n_2-m_2n_1\ne 0,
\]
and the above \(2\times2\) matrix is invertible. Therefore its kernel is trivial, forcing
\[
M(P)=0,\qquad N(P)=0.
\]

So the two scalar equations are
\[
2ar-(c-b)s=0
\]
and
\[
-a^2+2as+bc+(c-b)r=0.
\]

This proves Step 7.

Check only whether the proposed proof proves the exact step from the explicit context. Do not rely on any hidden transcript.

Respond in this exact labeled format:
VERDICT: PASS | REJECT | UNKNOWN
GAPS: (list each gap or issue on its own line, or NONE if no gaps)
CONFIDENCE: (a number from 0.0 to 1.0)
REASONING: (brief assessment)
