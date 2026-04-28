# Role
review-2-0

# System Prompt
You are a Review Agent in a mathematical proof system. You are intentionally blind to the proof-development transcript. As an independent reviewer, your job is to rigorously evaluate the proof for correctness. Look for logical gaps, unjustified claims, errors in reasoning, and missing cases. Be thorough and skeptical.

# Current User Prompt
Evaluate this complete proof for correctness from scratch.

Problem:
RMM 2026 Problem 5: In triangle ABC with AB < AC, let O be the circumcenter. Let XYZT be a parallelogram inside triangle ABC such that angle AXB = angle AZC, angle AZB = angle AXC, angle AYB = angle ATC, and angle ATB = angle AYC. Prove that the intersection of diagonals XZ and YT lies on the circumcircle of triangle BOC.

Roadmap and trust summary:
Use real coordinates with BC horizontal and convert the angle swaps into cotangent equations. For each opposite pair with midpoint P, the equations force its diagonal direction to lie in one fixed line through P unless P satisfies two scalar equations. Since the parallelogram gives two non-parallel diagonal directions, those scalar equations must hold; a direct coordinate check then places P on the circle through B, O, C.
Step 1: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate. [PROVED]
Step 2: For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents. [PROVED]
Step 3: For a general opposite pair U=P+d and V=P-d, with d=(m,n), translate angle AUB=angle AVC and angle AVB=angle AUC into the two cross-multiplied polynomial equations B(P+d)=C(P-d) and C(P+d)=B(P-d), where B and C denote the two cotangent functions from the previous step. [PROVED]
Step 4: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair. [PROVED]
Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs. [PROVED]
Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0. [PROVED]
Step 7: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0. [PROVED]
Step 8: Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a^2-bc)/(4a^2+(c-b)^2). [PROVED]
Step 9: Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation of the circle through B, O, C and substitute the coordinates of P from the previous step to verify the equation identically. If a^2=bc, then O lies on BC and the same equations give P=(0,0), which lies on the degenerate limiting circle line BOC; otherwise this right-angle case is excluded by the phrase circumcircle of triangle BOC. [PROVED]

## Claim Trust Summary
- The claim that \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) translate to \(\frac{(a-u)(c-v)}{(b-u)(a-v)}\in\mathbb R\) and \(\frac{(a-v)(c-u)}{(b-v)(a-u)}\in\mathbb R\). [refuted, attempt 0]
  evidence: The candidate shows the stated ratios encode supplementary angle conditions, not the requested equal-angle conditions, under the standard directed-angle interpretation for interior points. Thus it does not prove the exact step; it argues the roadmap’s Step 2 formulas are false.
- After a similarity, the configuration may be written with \(A=(0,a)\), \(a>0\), \(B=(-b,0)\), \(C=(c,0)\), \(b+c>0\), \(c^2>b^2\); and for nondegenerate parallelogram \(XYZT\), with center \(P=(r,s)\), there are nonparallel \(d_1,d_2\) such that \(X=P+d_1,\ Z=P-d_1,\ Y=P+d_2,\ T=P-d_2\). [argued, attempt 2]
  evidence: coordinate_normalization recorded from Roadmap 2, step 1
- For \(A=(0,a)\), \(B=(-b,0)\), \(C=(c,0)\) with \(a,b,c>0\) and interior \(U=(x,y)\), \(a(x+b)-by>0\), \(a(c-x)-cy>0\), \(\cot\angle AUB=\frac{x(x+b)+y^2-ay}{a(x+b)-by}\), \(\cot\angle AUC=\frac{x^2-cx+y^2-ay}{a(c-x)-cy}\), and \(\angle AUB=\angle AUC\) iff these two cotangents are equal. [argued, attempt 2]
  evidence: cot_AUB_AUC_formulas recorded from Roadmap 2, step 2
- For any admissible opposite pair \(U=P+d,\ V=P-d\) inside \(\triangle ABC\), the angle-swap conditions \(\angle AUB=\angle AVC\) and \(\angle AVB=\angle AUC\) are equivalent to \(\mathcal B(P+d)=\mathcal C(P-d)\) and \(\mathcal C(P+d)=\mathcal B(P-d)\), equivalently to the two stated cross-multiplied polynomial equations since all denominators are positive. [argued, attempt 2]
  evidence: opposite_pair_angle_swap_polynomial_equiv recorded from Roadmap 2, step 3
- For every admissible opposite pair \(U=P+d,V=P-d\) with \(P=(r,s)\), \(d=(m,n)\), and \(h=a-s\), one has \(n(m^2+n^2+r^2-h^2)+2mrh=0\). [argued, attempt 2]
  evidence: opposite_pair_constraint recorded from Roadmap 2, step 4
- Under the Step 3 equations \(E_1=E_2=0\) and the Step 4 constraint, with \(P=(r,s)\), \(d=(m,n)\), \(h=a-s\), \(M=2ar-(c-b)(a-h)\), and \(N=a^2-2ah+bc+(c-b)r\), if \(n\ne0\) and \(t=m/n\) then \((rt-h)(ht+r)(Mt+N)=0\); if \(n=0\), then \(Mm+Nn=0\) unless \(P\pm d=A\). [argued, attempt 2]
  evidence: step5_factor_or_linear_condition recorded from Roadmap 2, step 5
- For any admissible interior opposite pair \(U=P+d,\ V=P-d\) with \(P=(r,s)\), \(d=(m,n)\ne(0,0)\), under the standing assumptions \(c^2>b^2\) and \(b+c>0\), one has \(n\ne0\) and \(M(P)m+N(P)n=0\). [argued, attempt 2]
  evidence: admissible_direction_linear_constraint recorded from Roadmap 2, step 6
- If \(X,Y,Z,T\) form a nondegenerate parallelogram with center \(P=(r,s)\), and the opposite pairs \(X,Z\) and \(Y,T\) satisfy \(\angle AXB=\angle AZC,\ \angle AZB=\angle AXC,\ \angle AYB=\angle ATC,\ \angle ATB=\angle AYC\), then \(M(P)=N(P)=0\), equivalently \(2ar-(c-b)s=0\) and \(-a^2+2as+bc+(c-b)r=0\). [argued, attempt 2]
  evidence: parallelogram_center_equations recorded from Roadmap 2, step 7
- If \(a>0\) and \(2ar-(c-b)s=0,\ (c-b)r+2as=a^2-bc\), then \(r=\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2}\) and \(s=\frac{2a(a^2-bc)}{4a^2+(c-b)^2}\). [argued, attempt 2]
  evidence: solve_rs_from_MN_zero recorded from Roadmap 2, step 8
- With \(A=(0,a)\), \(B=(-b,0)\), \(C=(c,0)\), \(\Delta=c-b\), \(\alpha=a^2-bc\), \(L=4a^2+\Delta^2\), \(O=(\Delta/2,\alpha/(2a))\), and \(P=(\Delta\alpha/L,2a\alpha/L)\), if \(\alpha\ne0\) then \(P\) lies on the circumcircle of \(\triangle BOC\); if \(\alpha=0\), then \(B,O,C,P\) are collinear. [argued, attempt 2]
  evidence: step9_P_on_BOC_circumcircle recorded from Roadmap 2, step 9

## Direct Refutations
- obstruction_refuted_1 refutes refuted_claim_1

Complete proof:
**Theorem.** In the given configuration, the intersection \(P\) of the diagonals \(XZ\) and \(YT\) lies on the circumcircle of \(\triangle BOC\).

**Proof.** Let \(H\) be the foot from \(A\) to \(BC\). Choose coordinates
\[
A=(0,a),\qquad B=(-b,0),\qquad C=(c,0),
\]
where \(a>0\), \(b+c>0\). Since \(AB<AC\),
\[
a^2+b^2<a^2+c^2,
\]
so \(c^2>b^2\). Hence, because \(b+c>0\),
\[
c-b>0.
\]

Let \(P=(r,s)\) be the common midpoint of the parallelogram diagonals. Write
\[
X=P+d_1,\quad Z=P-d_1,\quad Y=P+d_2,\quad T=P-d_2,
\]
where \(d_i=(m_i,n_i)\). Since \(XYZT\) is nondegenerate, \(d_1,d_2\) are nonparallel.

For an interior point \(U=(x,y)\), define
\[
\mathcal B(x,y)=\cot\angle AUB,\qquad \mathcal C(x,y)=\cot\angle AUC.
\]
Using
\[
\overrightarrow{UA}=(-x,a-y),\quad \overrightarrow{UB}=(-b-x,-y),\quad \overrightarrow{UC}=(c-x,-y),
\]
we get
\[
\mathcal B(x,y)=\frac{x(x+b)+y^2-ay}{a(x+b)-by},
\]
and
\[
\mathcal C(x,y)=\frac{x^2-cx+y^2-ay}{a(c-x)-cy}.
\]
For interior \(U\), the denominators are positive: if
\[
U=\alpha A+\beta B+\gamma C,\qquad \alpha,\beta,\gamma>0,
\]
then
\[
a(x+b)-by=a\gamma(b+c)>0,
\]
and
\[
a(c-x)-cy=a\beta(b+c)>0.
\]
Thus equality of the relevant angles is equivalent to equality of these cotangents.

Now consider a general opposite pair
\[
U=P+d,\qquad V=P-d,\qquad d=(m,n).
\]
The conditions
\[
\angle AUB=\angle AVC,\qquad \angle AVB=\angle AUC
\]
are equivalent to
\[
\mathcal B(P+d)=\mathcal C(P-d),
\qquad
\mathcal C(P+d)=\mathcal B(P-d).
\]

Put
\[
h=a-s.
\]
A direct clearing of denominators and addition of the two resulting polynomial equations gives the universal relation
\[
n(m^2+n^2+r^2-h^2)+2mrh=0. \tag{1}
\]

We next extract the direction condition. Set
\[
M(P)=2ar-(c-b)s,
\]
\[
N(P)=-a^2+2as+bc+(c-b)r.
\]
Subtracting the two polynomial equations and reducing with (1) gives, when \(n\ne0\) and \(t=m/n\),
\[
(rt-h)(ht+r)(M(P)t+N(P))=0. \tag{2}
\]

Since \(P\) is interior, \(0<s<a\), hence \(h>0\). The first factor in (2) cannot vanish. Indeed, if \(rt-h=0\), then either \(r=0\), forcing \(h=0\), impossible, or \(t=h/r\). Substitution into (1) gives
\[
\frac{r^2+h^2}{r^2}n^2+r^2+h^2=0,
\]
impossible.

The second factor cannot vanish either. If \(ht+r=0\), then \(d\) is parallel to
\[
A-P=(-r,h).
\]
Substituting \(t=-r/h\) into (1) gives \(n^2=h^2\), hence
\[
d=\pm(A-P).
\]
Thus one of \(U,V\) equals \(A\), impossible for an interior parallelogram. Therefore
\[
M(P)t+N(P)=0,
\]
or equivalently
\[
M(P)m+N(P)n=0. \tag{3}
\]

If \(n=0\), then \(m\ne0\), and (1) gives \(rh=0\). Since \(h>0\), \(r=0\). Substituting into the original cotangent equation yields
\[
(c-b)\bigl(h(m^2+h^2-ah)-am^2\bigr)=0.
\]
Because \(c-b>0\), this gives
\[
(h-a)(m^2+h^2)=0,
\]
contradicting \(s=a-h>0\). Thus \(n=0\) is impossible, and (3) holds for every admissible opposite-pair direction.

Apply this to the two opposite pairs \((X,Z)\) and \((Y,T)\). We obtain
\[
M(P)m_1+N(P)n_1=0,
\]
\[
M(P)m_2+N(P)n_2=0.
\]
Since \(d_1,d_2\) are nonparallel, the only linear form vanishing on both is the zero form. Hence
\[
M(P)=0,\qquad N(P)=0.
\]
Thus
\[
2ar-(c-b)s=0,
\]
and
\[
(c-b)r+2as=a^2-bc.
\]
Solving this linear system gives
\[
r=\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2},
\qquad
s=\frac{2a(a^2-bc)}{4a^2+(c-b)^2}. \tag{4}
\]

Now compute the circumcenter \(O\) of \(\triangle ABC\). Since \(B=(-b,0)\) and \(C=(c,0)\), the perpendicular bisector of \(BC\) has equation
\[
x=\frac{c-b}{2}.
\]
Write \(O=((c-b)/2,k)\). From \(OA=OB\),
\[
\left(\frac{c-b}{2}\right)^2+(k-a)^2
=
\left(\frac{b+c}{2}\right)^2+k^2,
\]
so
\[
k=\frac{a^2-bc}{2a}.
\]
Therefore
\[
O=\left(\frac{c-b}{2},\frac{a^2-bc}{2a}\right).
\]

Let
\[
\Delta=c-b,\qquad \alpha=a^2-bc,\qquad L=4a^2+\Delta^2.
\]
Then by (4),
\[
P=\left(\frac{\Delta\alpha}{L},\frac{2a\alpha}{L}\right),
\]
and
\[
O=\left(\frac{\Delta}{2},\frac{\alpha}{2a}\right).
\]

Assume first \(\alpha\ne0\). Every circle through \(B\) and \(C\) has equation
\[
x^2+y^2-\Delta x-bc+\lambda y=0.
\]
Let
\[
\Phi(x,y)=x^2+y^2-\Delta x-bc.
\]
The circle through \(B,O,C\) is determined by
\[
\frac{\Phi(x,y)}{y}=\frac{\Phi(O)}{O_y}.
\]
We compute
\[
\Phi(O)=\frac{\alpha^2}{4a^2}-\frac{(b+c)^2}{4},
\]
so
\[
\frac{\Phi(O)}{O_y}
=
\frac{\alpha^2-a^2(b+c)^2}{2a\alpha}.
\]
Also
\[
r^2+s^2=\frac{\alpha^2}{L},
\]
and therefore
\[
\frac{\Phi(P)}s
=
\frac{\alpha^2-\alpha\Delta^2-bcL}{2a\alpha}.
\]
But
\[
\alpha\Delta^2+bcL
=
(a^2-bc)(c-b)^2+bc\bigl(4a^2+(c-b)^2\bigr)
=
a^2(b+c)^2.
\]
Hence
\[
\frac{\Phi(P)}s
=
\frac{\alpha^2-a^2(b+c)^2}{2a\alpha}
=
\frac{\Phi(O)}{O_y}.
\]
Thus \(P\) lies on the circle through \(B,O,C\).

If \(\alpha=0\), then
\[
O=\left(\frac{c-b}{2},0\right)
\]
lies on \(BC\), and (4) gives \(P=(0,0)\), so \(P\) lies on the limiting degenerate circle through \(B,O,C\). In the nondegenerate case, the preceding argument proves exactly that \(P\) lies on the circumcircle of \(\triangle BOC\).

Therefore the intersection of the diagonals \(XZ\) and \(YT\) lies on the circumcircle of \(\triangle BOC\). \(\square\)

Evaluate the proof carefully. For each issue found, describe it clearly. Then give your overall assessment.

Respond in this format:
VERDICT: PASS | REJECT | UNKNOWN
GAPS: (list each gap or issue on its own line, or NONE if no gaps)
CONFIDENCE: (a number from 0.0 to 1.0 indicating your confidence that the proof is correct)
REASONING: (your overall assessment)
