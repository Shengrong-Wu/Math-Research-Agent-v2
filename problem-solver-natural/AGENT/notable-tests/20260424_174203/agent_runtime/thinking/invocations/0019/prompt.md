# Role
thinking

# System Prompt
You are a Thinking Agent in a mathematical proof system. Your role is to reason carefully about mathematical proofs, generate proof strategies, work through individual proof steps with rigour, and verify your own work. Always show your reasoning clearly. When you prove a step, write out the full logical argument.

# Current User Prompt
Problem: RMM 2026 Problem 5: In triangle ABC with AB < AC, let O be the circumcenter. Let XYZT be a parallelogram inside triangle ABC such that angle AXB = angle AZC, angle AZB = angle AXC, angle AYB = angle ATC, and angle ATB = angle AYC. Prove that the intersection of diagonals XZ and YT lies on the circumcircle of triangle BOC.

Overall proof roadmap:
Use real coordinates with BC horizontal and convert the angle swaps into cotangent equations. For each opposite pair with midpoint P, the equations force its diagonal direction to lie in one fixed line through P unless P satisfies two scalar equations. Since the parallelogram gives two non-parallel diagonal directions, those scalar equations must hold; a direct coordinate check then places P on the circle through B, O, C.
Step 1: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate. [PROVED]
Step 2: For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents. [PROVED]
Step 3: For a general opposite pair U=P+d and V=P-d, with d=(m,n), translate angle AUB=angle AVC and angle AVB=angle AUC into the two cross-multiplied polynomial equations B(P+d)=C(P-d) and C(P+d)=B(P-d), where B and C denote the two cotangent functions from the previous step. [PROVED]
Step 4: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair. [UNPROVED]
Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs. [UNPROVED]
Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0. [UNPROVED]
Step 7: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0. [UNPROVED]
Step 8: Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a^2-bc)/(4a^2+(c-b)^2). [UNPROVED]
Step 9: Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation of the circle through B, O, C and substitute the coordinates of P from the previous step to verify the equation identically. If a^2=bc, then O lies on BC and the same equations give P=(0,0), which lies on the degenerate limiting circle line BOC; otherwise this right-angle case is excluded by the phrase circumcircle of triangle BOC. [UNPROVED]

Step 4: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair.

Candidate proof:
Proof of Step 4.

Let \(U=P+d\) and \(V=P-d\). Write
\[
U=(r+m,s+n),\qquad V=(r-m,s-n),
\]
and set \(h=a-s\). For a point \(W=(x,y)\), put
\[
\ell(W)=a-y,\qquad Q(W)=x^2+y^2-ay=x^2+\ell(W)^2-a\ell(W).
\]
Then the numerator and denominator of the two cotangent functions can be written as
\[
N_B=Q+bx,\quad D_B=ax+b\ell,
\]
\[
N_C=Q-cx,\quad D_C=c\ell-ax.
\]

For \(U\), write
\[
x_1=r+m,\qquad \ell_1=h-n,\qquad Q_1=x_1^2+\ell_1^2-a\ell_1,
\]
and for \(V\), write
\[
x_2=r-m,\qquad \ell_2=h+n,\qquad Q_2=x_2^2+\ell_2^2-a\ell_2.
\]

By Step 3, the two cross-multiplied equations are
\[
(Q_1+bx_1)(c\ell_2-ax_2)-(Q_2-cx_2)(ax_1+b\ell_1)=0
\]
and
\[
(Q_1-cx_1)(ax_2+b\ell_2)-(Q_2+bx_2)(c\ell_1-ax_1)=0.
\]

Add them. The \(Q_1\)-terms give
\[
Q_1\bigl((c\ell_2-ax_2)+(ax_2+b\ell_2)\bigr)=(b+c)Q_1\ell_2.
\]
The \(Q_2\)-terms give
\[
-Q_2\bigl((ax_1+b\ell_1)+(c\ell_1-ax_1)\bigr)=-(b+c)Q_2\ell_1.
\]
The remaining terms cancel:
\[
\begin{aligned}
&bx_1(c\ell_2-ax_2)+cx_2(ax_1+b\ell_1)\\
&\quad -cx_1(ax_2+b\ell_2)-bx_2(c\ell_1-ax_1)=0.
\end{aligned}
\]
Hence
\[
0=(b+c)(Q_1\ell_2-Q_2\ell_1).
\]
Since \(b+c>0\), we get
\[
Q_1\ell_2-Q_2\ell_1=0.
\]

Now simplify this last expression:
\[
\begin{aligned}
Q_1\ell_2-Q_2\ell_1
&=\ell_2(x_1^2+\ell_1^2-a\ell_1)-\ell_1(x_2^2+\ell_2^2-a\ell_2)\\
&=\ell_2x_1^2-\ell_1x_2^2+\ell_1\ell_2(\ell_1-\ell_2).
\end{aligned}
\]
Substituting
\[
x_1=r+m,\quad x_2=r-m,\quad \ell_1=h-n,\quad \ell_2=h+n,
\]
we obtain
\[
\begin{aligned}
Q_1\ell_2-Q_2\ell_1
&=(h+n)(r+m)^2-(h-n)(r-m)^2\\
&\quad +(h^2-n^2)((h-n)-(h+n))\\
&=2n(r^2+m^2)+4mrh+2n(n^2-h^2)\\
&=2\bigl(n(m^2+n^2+r^2-h^2)+2mrh\bigr).
\end{aligned}
\]
Therefore
\[
n(m^2+n^2+r^2-h^2)+2mrh=0.
\]

This proves the universal constraint for every admissible opposite pair.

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

