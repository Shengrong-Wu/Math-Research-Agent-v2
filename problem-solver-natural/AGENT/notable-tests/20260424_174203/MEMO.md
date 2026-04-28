## Current Roadmap
Approach: Use real coordinates with BC horizontal and convert the angle swaps into cotangent equations. For each opposite pair with midpoint P, the equations force its diagonal direction to lie in one fixed line through P unless P satisfies two scalar equations. Since the parallelogram gives two non-parallel diagonal directions, those scalar equations must hold; a direct coordinate check then places P on the circle through B, O, C.
Step 1: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate. ... [PROVED]
Step 2: For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents. ... [PROVED]
Step 3: For a general opposite pair U=P+d and V=P-d, with d=(m,n), translate angle AUB=angle AVC and angle AVB=angle AUC into the two cross-multiplied polynomial equations B(P+d)=C(P-d) and C(P+d)=B(P-d), where B and C denote the two cotangent functions from the previous step. ... [PROVED]
Step 4: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair. ... [PROVED]
Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs. ... [PROVED]
Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0. ... [PROVED]
Step 7: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0. ... [PROVED]
Step 8: Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a^2-bc)/(4a^2+(c-b)^2). ... [PROVED]
Step 9: Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation of the circle through B, O, C and substitute the coordinates of P from the previous step to verify the equation identically. If a^2=bc, then O lies on BC and the same equations give P=(0,0), which lies on the degenerate limiting circle line BOC; otherwise this right-angle case is excluded by the phrase circumcircle of triangle BOC. ... [PROVED]

## Frontier
- blockers:
  - [FALSE_PROPOSITION] The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).

## Theorem Obligations
- boundary_or_small_cases [covered] :: Handle the boundary, degenerate, or small cases explicitly. steps=1,5,6,9 claims=unit_circumcircle_parallelogram_normalization,coordinate_normalization,step5_factor_or_linear_condition,admissible_direction_linear_constraint
- final_target_link [covered] :: Combine intermediate claims into the exact original theorem. steps=6,7,9 claims=admissible_direction_linear_constraint,parallelogram_center_equations,step9_P_on_BOC_circumcircle
- necessary_direction [covered] :: Derive the necessary direction / constraints from the hypothesis. steps=2,3,4,5 claims=cot_AUB_AUC_formulas,opposite_pair_angle_swap_polynomial_equiv,opposite_pair_constraint,step5_factor_or_linear_condition

## Proof Index
- admissible_direction_linear_constraint [trusted] note=admissible_direction_linear_constraint
  For any admissible interior opposite pair \(U=P+d,\ V=P-d\) with \(P=(r,s)\), \(d=(m,n)\ne(0,0)\), under the standing assumptions \(c^2>b^2\) and \(b+c>0\), one has \(n\ne0\) an...
- coordinate_normalization [trusted] note=coordinate_normalization
  After a similarity, the configuration may be written with \(A=(0,a)\), \(a>0\), \(B=(-b,0)\), \(C=(c,0)\), \(b+c>0\), \(c^2>b^2\); and for nondegenerate parallelogram \(XYZT\),...
- cot_AUB_AUC_formulas [trusted] note=cot_AUB_AUC_formulas
  For \(A=(0,a)\), \(B=(-b,0)\), \(C=(c,0)\) with \(a,b,c>0\) and interior \(U=(x,y)\), \(a(x+b)-by>0\), \(a(c-x)-cy>0\), \(\cot\angle AUB=\frac{x(x+b)+y^2-ay}{a(x+b)-by}\), \(\co...
- opposite_pair_angle_swap_polynomial_equiv [trusted] note=opposite_pair_angle_swap_polynomial_equiv
  For any admissible opposite pair \(U=P+d,\ V=P-d\) inside \(\triangle ABC\), the angle-swap conditions \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) are equivalent to...
- opposite_pair_constraint [trusted] note=opposite_pair_constraint
  For every admissible opposite pair \(U=P+d,V=P-d\) with \(P=(r,s)\), \(d=(m,n)\), and \(h=a-s\), one has \(n(m^2+n^2+r^2-h^2)+2mrh=0\).
- parallelogram_center_equations [trusted] note=parallelogram_center_equations
  If \(X,Y,Z,T\) form a nondegenerate parallelogram with center \(P=(r,s)\), and the opposite pairs \(X,Z\) and \(Y,T\) satisfy \(\angle AXB=\angle AZC,\ \angle AZB=\angle AXC,\ \...
- solve_rs_from_MN_zero [trusted] note=solve_rs_from_MN_zero
  If \(a>0\) and \(2ar-(c-b)s=0,\ (c-b)r+2as=a^2-bc\), then \(r=\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2}\) and \(s=\frac{2a(a^2-bc)}{4a^2+(c-b)^2}\).
- step5_factor_or_linear_condition [trusted] note=step5_factor_or_linear_condition
  Under the Step 3 equations \(E_1=E_2=0\) and the Step 4 constraint, with \(P=(r,s)\), \(d=(m,n)\), \(h=a-s\), \(M=2ar-(c-b)(a-h)\), and \(N=a^2-2ah+bc+(c-b)r\), if \(n\ne0\) and...

## Proved Propositions (reusable across roadmaps)
- unit_circumcircle_parallelogram_normalization: For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the hypotheses and desired circle incidence, and for parallelogram \(XYZT\) with diagonal midpoint \(p\), one has \(z=2p-x\) and \(t=2p-y\). (Roadmap 1, step 1)  [proof key: unit_circumcircle_parallelogram_normalization]
- coordinate_normalization: After a similarity, the configuration may be written with \(A=(0,a)\), \(a>0\), \(B=(-b,0)\), \(C=(c,0)\), \(b+c>0\), \(c^2>b^2\); and for nondegenerate parallelogram \(XYZT\), with center \(P=(r,s)\), there are nonparallel \(d_1,d_2\) such that \(X=P+d_1,\ Z=P-d_1,\ Y=P+d_2,\ T=P-d_2\). (Roadmap 2, step 1)  [proof key: coordinate_normalization]
- cot_AUB_AUC_formulas: For \(A=(0,a)\), \(B=(-b,0)\), \(C=(c,0)\) with \(a,b,c>0\) and interior \(U=(x,y)\), \(a(x+b)-by>0\), \(a(c-x)-cy>0\), \(\cot\angle AUB=\frac{x(x+b)+y^2-ay}{a(x+b)-by}\), \(\cot\angle AUC=\frac{x^2-cx+y^2-ay}{a(c-x)-cy}\), and \(\angle AUB=\angle AUC\) iff these two cotangents are equal. (Roadmap 2, step 2)  [proof key: cot_AUB_AUC_formulas]
- opposite_pair_angle_swap_polynomial_equiv: For any admissible opposite pair \(U=P+d,\ V=P-d\) inside \(\triangle ABC\), the angle-swap conditions \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) are equivalent to \(\mathcal B(P+d)=\mathcal C(P-d)\) and \(\mathcal C(P+d)=\mathcal B(P-d)\), equivalently to the two stated cross-multiplied polynomial equations since all denominators are positive. (Roadmap 2, step 3)  [proof key: opposite_pair_angle_swap_polynomial_equiv]
- opposite_pair_constraint: For every admissible opposite pair \(U=P+d,V=P-d\) with \(P=(r,s)\), \(d=(m,n)\), and \(h=a-s\), one has \(n(m^2+n^2+r^2-h^2)+2mrh=0\). (Roadmap 2, step 4)  [proof key: opposite_pair_constraint]
- step5_factor_or_linear_condition: Under the Step 3 equations \(E_1=E_2=0\) and the Step 4 constraint, with \(P=(r,s)\), \(d=(m,n)\), \(h=a-s\), \(M=2ar-(c-b)(a-h)\), and \(N=a^2-2ah+bc+(c-b)r\), if \(n\ne0\) and \(t=m/n\) then \((rt-h)(ht+r)(Mt+N)=0\); if \(n=0\), then \(Mm+Nn=0\) unless \(P\pm d=A\). (Roadmap 2, step 5)  [proof key: step5_factor_or_linear_condition]
- admissible_direction_linear_constraint: For any admissible interior opposite pair \(U=P+d,\ V=P-d\) with \(P=(r,s)\), \(d=(m,n)\ne(0,0)\), under the standing assumptions \(c^2>b^2\) and \(b+c>0\), one has \(n\ne0\) and \(M(P)m+N(P)n=0\). (Roadmap 2, step 6)  [proof key: admissible_direction_linear_constraint]
- parallelogram_center_equations: If \(X,Y,Z,T\) form a nondegenerate parallelogram with center \(P=(r,s)\), and the opposite pairs \(X,Z\) and \(Y,T\) satisfy \(\angle AXB=\angle AZC,\ \angle AZB=\angle AXC,\ \angle AYB=\angle ATC,\ \angle ATB=\angle AYC\), then \(M(P)=N(P)=0\), equivalently \(2ar-(c-b)s=0\) and \(-a^2+2as+bc+(c-b)r=0\). (Roadmap 2, step 7)  [proof key: parallelogram_center_equations]
- solve_rs_from_MN_zero: If \(a>0\) and \(2ar-(c-b)s=0,\ (c-b)r+2as=a^2-bc\), then \(r=\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2}\) and \(s=\frac{2a(a^2-bc)}{4a^2+(c-b)^2}\). (Roadmap 2, step 8)  [proof key: solve_rs_from_MN_zero]
- step9_P_on_BOC_circumcircle: With \(A=(0,a)\), \(B=(-b,0)\), \(C=(c,0)\), \(\Delta=c-b\), \(\alpha=a^2-bc\), \(L=4a^2+\Delta^2\), \(O=(\Delta/2,\alpha/(2a))\), and \(P=(\Delta\alpha/L,2a\alpha/L)\), if \(\alpha\ne0\) then \(P\) lies on the circumcircle of \(\triangle BOC\); if \(\alpha=0\), then \(B,O,C,P\) are collinear. (Roadmap 2, step 9)  [proof key: step9_P_on_BOC_circumcircle]

## Refuted Propositions (DO NOT RETRY these claims)
- FALSE: The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).
  Reason: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.

## Previous Roadmaps
### Roadmap 1
Approach: Use complex coordinates with the circumcircle of ABC as the unit circle and eliminate the two parallelogram vertices.
Failed because: Step 2 failed and was critical. 1/8 steps proved.
Achieved: unit_circumcircle_parallelogram_normalization
Step failure details:
  - Step 2 [FALSE CLAIM]: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.
    DO NOT RETRY: "The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\)."
Artifact summary:
  - Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. [informally_justified] [DEBT: temporary_hole]
  - For a general pair u,v with v=2p-u, translate the two angle conditions into dire [informally_justified] [DEBT: temporary_hole]
Key lesson: Critical step 2 failed: For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-v)) is real and ((a-v)(c-u))/((b-v)(a-u)) is real, with the positive branch selected by the fact that the points lie inside triangle ABC.


## Formal Artifacts
- Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. ... [informally_justified] [DEBT: temporary_hole]
- For a general pair u,v with v=2p-u, translate the two angle conditions into dire ... [informally_justified] [DEBT: temporary_hole]
- Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with  ... [informally_justified] [DEBT: temporary_hole]
- For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle  ... [informally_justified] [DEBT: temporary_hole]
- For a general opposite pair U=P+d and V=P-d, with d=(m,n), translate angle AUB=a ... [informally_justified] [DEBT: temporary_hole]
- Add the two polynomial equations and simplify. With h=a-s, prove the universal c ... [informally_justified] [DEBT: temporary_hole]
- Subtract the two polynomial equations and reduce using the universal constraint. ... [informally_justified] [DEBT: temporary_hole]
- Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real n ... [informally_justified] [DEBT: temporary_hole]
- Apply the linear direction condition to both diagonal directions d1 and d2. Sinc ... [informally_justified] [DEBT: temporary_hole]
- Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a ... [informally_justified] [DEBT: temporary_hole]
- Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation o ... [informally_justified] [DEBT: temporary_hole]

## Failure Ledger
- x1 [FALSE_PROPOSITION] The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).
  Motif: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it doe
  Guidance: Do not retry this false claim: The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\).

## Knowledge Graph
## Strategy Graph
- attempt 2: Use real coordinates with BC horizontal and convert the angle swaps into cotangent equations. For each opposite pair with midpoint P, the equations force its diagonal direction to lie in one fixed line through P unless P satisfies two scalar equations. Since the parallelogram gives two non-parallel diagonal directions, those scalar equations must hold; a direct coordinate check then places P on the circle through B, O, C. [proposed]
  summary: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate.; Fo
- attempt 1: Use complex coordinates with the circumcircle of ABC as the unit circle and eliminate the two parallelogram vertices. [proposed]
  summary: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.; For a general pair u,v with v=2p-u, translate the two angle conditions into directed-angle realness conditions: ((a-u)(c-v))/((b-u)(a-

## Known Obstructions
- attempt 1, step 2: The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\). [refuted]
  reason: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.
- attempt 0, step 2: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it doe [refuted]
  reason: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.

## Reusable Claims
- After a similarity, the configuration may be written with \(A=(0,a)\), \(a>0\), \(B=(-b,0)\), \(C=(c,0)\), \(b+c>0\), \(c^2>b^2\); and for nondegenerate parallelogram \(XYZT\), with center \(P=(r,s)\), there are nonparallel \(d_1,d_2\) such that \(X=P+d_1,\ Z=P-d_1,\ Y=P+d_2,\ T=P-d_2\). [argued, attempt 2]
- For \(A=(0,a)\), \(B=(-b,0)\), \(C=(c,0)\) with \(a,b,c>0\) and interior \(U=(x,y)\), \(a(x+b)-by>0\), \(a(c-x)-cy>0\), \(\cot\angle AUB=\frac{x(x+b)+y^2-ay}{a(x+b)-by}\), \(\cot\angle AUC=\frac{x^2-cx+y^2-ay}{a(c-x)-cy}\), and \(\angle AUB=\angle AUC\) iff these two cotangents are equal. [argued, attempt 2]
- For any admissible opposite pair \(U=P+d,\ V=P-d\) inside \(\triangle ABC\), the angle-swap conditions \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) are equivalent to \(\mathcal B(P+d)=\mathcal C(P-d)\) and \(\mathcal C(P+d)=\mathcal B(P-d)\), equivalently to the two stated cross-multiplied polynomial equations since all denominators are positive. [argued, attempt 2]
- For every admissible opposite pair \(U=P+d,V=P-d\) with \(P=(r,s)\), \(d=(m,n)\), and \(h=a-s\), one has \(n(m^2+n^2+r^2-h^2)+2mrh=0\). [argued, attempt 2]
- Under the Step 3 equations \(E_1=E_2=0\) and the Step 4 constraint, with \(P=(r,s)\), \(d=(m,n)\), \(h=a-s\), \(M=2ar-(c-b)(a-h)\), and \(N=a^2-2ah+bc+(c-b)r\), if \(n\ne0\) and \(t=m/n\) then \((rt-h)(ht+r)(Mt+N)=0\); if \(n=0\), then \(Mm+Nn=0\) unless \(P\pm d=A\). [argued, attempt 2]
- For any admissible interior opposite pair \(U=P+d,\ V=P-d\) with \(P=(r,s)\), \(d=(m,n)\ne(0,0)\), under the standing assumptions \(c^2>b^2\) and \(b+c>0\), one has \(n\ne0\) and \(M(P)m+N(P)n=0\). [argued, attempt 2]
- If \(X,Y,Z,T\) form a nondegenerate parallelogram with center \(P=(r,s)\), and the opposite pairs \(X,Z\) and \(Y,T\) satisfy \(\angle AXB=\angle AZC,\ \angle AZB=\angle AXC,\ \angle AYB=\angle ATC,\ \angle ATB=\angle AYC\), then \(M(P)=N(P)=0\), equivalently \(2ar-(c-b)s=0\) and \(-a^2+2as+bc+(c-b)r=0\). [argued, attempt 2]
- If \(a>0\) and \(2ar-(c-b)s=0,\ (c-b)r+2as=a^2-bc\), then \(r=\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2}\) and \(s=\frac{2a(a^2-bc)}{4a^2+(c-b)^2}\). [argued, attempt 2]
- With \(A=(0,a)\), \(B=(-b,0)\), \(C=(c,0)\), \(\Delta=c-b\), \(\alpha=a^2-bc\), \(L=4a^2+\Delta^2\), \(O=(\Delta/2,\alpha/(2a))\), and \(P=(\Delta\alpha/L,2a\alpha/L)\), if \(\alpha\ne0\) then \(P\) lies on the circumcircle of \(\triangle BOC\); if \(\alpha=0\), then \(B,O,C,P\) are collinear. [argued, attempt 2]
- For a nondegenerate triangle \(ABC\) with circumcenter \(O\) and radius \(R>0\), the direct similarity \(P\mapsto(P-O)/R\) permits WLOG \(O=0\), \(|a|=|b|=|c|=1\), preserves the hypotheses and desired circle incidence, and for parallelogram \(XYZT\) with diagonal midpoint \(p\), one has \(z=2p-x\) and \(t=2p-y\). [argued, attempt 1]
