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
Step 5: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs. [PROVED]
Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0. [UNPROVED]
Step 7: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0. [UNPROVED]
Step 8: Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a^2-bc)/(4a^2+(c-b)^2). [UNPROVED]
Step 9: Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation of the circle through B, O, C and substitute the coordinates of P from the previous step to verify the equation identically. If a^2=bc, then O lies on BC and the same equations give P=(0,0), which lies on the degenerate limiting circle line BOC; otherwise this right-angle case is excluded by the phrase circumcircle of triangle BOC. [UNPROVED]

Step 6: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0.

Candidate proof:
Let \(U=P+d\), \(V=P-d\), where \(d=(m,n)\ne(0,0)\), and write \(h=a-s\). Since \(U,V\) are interior points of the triangle and the triangle is convex, \(P=(r,s)\) is also interior, so
\[
0<s<a,\qquad h=a-s>0.
\]

Assume first that \(n\ne0\), and put \(t=m/n\). By Step 4,
\[
(1+t^2)n^2+r^2-h^2+2trh=0. \tag{1}
\]
By Step 5,
\[
(rt-h)(ht+r)(M(P)t+N(P))=0. \tag{2}
\]

We exclude the first two factors.

If \(rt-h=0\), then \(rm=hn\). If \(r=0\), then \(h=0\), hence \(P=A\), impossible because \(P\) is interior. If \(r\ne0\), then \(t=h/r\). Substituting in (1) gives
\[
0=\left(1+\frac{h^2}{r^2}\right)n^2+r^2-h^2+2h^2
=\frac{r^2+h^2}{r^2}n^2+r^2+h^2,
\]
which is strictly positive, contradiction. Thus \(rt-h\ne0\).

If \(ht+r=0\), then \(hm+rn=0\). Hence \(d=(m,n)\) is parallel to
\[
A-P=(-r,h),
\]
because
\[
\det(d,A-P)=mh+rn=0.
\]
Substituting \(t=-r/h\) in (1) gives
\[
0=\left(1+\frac{r^2}{h^2}\right)n^2+r^2-h^2-2r^2
=\frac{r^2+h^2}{h^2}n^2-(r^2+h^2).
\]
Since \(r^2+h^2>0\), this implies \(n^2=h^2\), and then \(m=-rn/h\). Therefore
\[
d=(-r,h)=A-P
\quad\text{or}\quad
d=(r,-h)=-(A-P).
\]
So either \(U=P+d=A\) or \(V=P-d=A\), impossible for an admissible interior opposite pair. Thus \(ht+r\ne0\).

Therefore the third factor in (2) must vanish:
\[
M(P)t+N(P)=0.
\]
Multiplying by \(n\ne0\),
\[
M(P)m+N(P)n=0.
\]

It remains only to rule out \(n=0\). Then \(m\ne0\), and the universal constraint gives
\[
2mrh=0.
\]
Since \(m\ne0\) and \(h>0\), we get \(r=0\). Put
\[
K=m^2+h^2-ah.
\]
The equation \(\mathcal B(P+d)=\mathcal C(P-d)\) becomes
\[
\frac{K+bm}{am+bh}=\frac{K+cm}{ch+am}.
\]
Cross-multiplying and simplifying,
\[
(K+bm)(ch+am)=(K+cm)(am+bh),
\]
so
\[
(c-b)(hK-am^2)=0.
\]
But \(c^2>b^2\) and \(b+c>0\), hence \(c-b>0\). Thus
\[
hK-am^2=0.
\]
Using \(K=m^2+h^2-ah\),
\[
0=h(m^2+h^2-ah)-am^2
=(h-a)(m^2+h^2)
=-s(m^2+h^2),
\]
which is impossible because \(s>0\) and \(m^2+h^2>0\).

Hence every admissible opposite-pair direction has \(n\ne0\), and for every such direction we have proved
\[
\boxed{M(P)m+N(P)n=0}.
\]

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

