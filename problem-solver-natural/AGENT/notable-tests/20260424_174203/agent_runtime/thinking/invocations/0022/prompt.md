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
Step 4: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair. [PROVED]
Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs. [UNPROVED]
Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0. [UNPROVED]
Step 7: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0. [UNPROVED]
Step 8: Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a^2-bc)/(4a^2+(c-b)^2). [UNPROVED]
Step 9: Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation of the circle through B, O, C and substitute the coordinates of P from the previous step to verify the equation identically. If a^2=bc, then O lies on BC and the same equations give P=(0,0), which lies on the degenerate limiting circle line BOC; otherwise this right-angle case is excluded by the phrase circumcircle of triangle BOC. [UNPROVED]

Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs.

Candidate proof:
Proof of Step 5.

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
U=P+d=(r+m,s+n),\qquad V=P-d=(r-m,s-n),
\]
we have \(\lambda_U=h-n,\lambda_V=h+n\), where \(h=a-s\). Put
\[
x_+=r+m,\quad \lambda_+=h-n,\quad Q_+=x_+^2+\lambda_+^2-a\lambda_+,
\]
\[
x_-=r-m,\quad \lambda_-=h+n,\quad Q_-=x_-^2+\lambda_-^2-a\lambda_-.
\]
The two polynomial equations from Step 3 are
\[
E_1=(Q_+ + bx_+)(c\lambda_- - ax_-)
      -(Q_- - cx_-)(ax_+ + b\lambda_+)=0,
\]
\[
E_2=(Q_+ - cx_+)(ax_- + b\lambda_-)
      -(Q_- + bx_-)(c\lambda_+ - ax_+)=0.
\]
Let \(S=E_1-E_2\). Step 4 gives
\[
n(m^2+n^2+r^2-h^2)+2mrh=0. \tag{1}
\]

Assume first that \(n\neq 0\), and put \(t=m/n\). Then (1) becomes
\[
n^2(1+t^2)+r^2-h^2+2rht=0. \tag{2}
\]
Also, since \(s=a-h\),
\[
M=2ar-(c-b)(a-h),\qquad
N=a^2-2ah+bc+(c-b)r.
\]
A direct expansion of \(S=E_1-E_2\), after substituting \(m=nt\), gives the polynomial identity
\[
(1+t^2)S+4(rt-h)(ht+r)(Mt+N)
\]
\[
=2\bigl(M(t^2-1)+2Nt\bigr)
\bigl(n^2(1+t^2)+r^2-h^2+2rht\bigr).
\]
But \(S=0\) and the last factor is \(0\) by (2). Hence
\[
(rt-h)(ht+r)(Mt+N)=0,
\]
as required.

Now suppose \(n=0\). Since \(d\neq 0\), we have \(m\neq 0\). The universal constraint (1) gives
\[
2mrh=0,
\]
so \(rh=0\).

If \(r=0\), then substituting \(n=r=0\) into \(S=0\) gives
\[
0=S=2(a-h)(b-c)(h^2+m^2).
\]
Here \(a-h=s>0\), \(h^2+m^2>0\), and \(b-c\neq 0\) because \(c^2>b^2\) and \(b+c>0\). Contradiction. Thus this branch gives no admissible pair.

If \(h=0\), then substituting \(n=h=0\) into \(S=0\) gives
\[
0=S=-2a(r-m)(r+m)(b-c+2r).
\]
But in this case
\[
M=2ar-(c-b)a=a(b-c+2r).
\]
Hence, unless \(r=m\) or \(r=-m\), we get \(M=0\), and therefore
\[
Mm+Nn=Mm=0.
\]
If \(r=m\), then
\[
V=P-d=(r-m,a)=(0,a)=A;
\]
if \(r=-m\), then
\[
U=P+d=(r+m,a)=(0,a)=A.
\]
These are exactly the excluded vertex-at-\(A\) degeneracies.

Thus the \(n=0\) case also yields the homogeneous linear condition
\[
M(P)m+N(P)n=0
\]
unless an excluded degeneracy occurs. This proves Step 5.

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

