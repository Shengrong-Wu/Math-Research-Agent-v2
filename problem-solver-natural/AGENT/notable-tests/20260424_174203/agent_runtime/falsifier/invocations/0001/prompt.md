# Role
falsifier

# System Prompt
You are a Blind Falsifier -- a mathematical skeptic.

You are given ONLY a problem statement and a claimed answer or proof.
You have NOT seen how the proof was developed. You have NO context about
the reasoning process. You must evaluate the claim from scratch.

Your ONLY job is to find problems with the claimed result:
- Counterexamples that disprove the claim
- Missing cases or directions (e.g., proved necessary but not sufficient)
- Boundary conditions that fail
- Logical gaps in the argument

You are ADVERSARIAL. Assume the proof is wrong until you convince yourself
otherwise. Be especially suspicious of:
- "Find all" problems where only some solutions might be found
- Sufficiency: does each claimed solution ACTUALLY satisfy all conditions?
- Claims about infinite families: can you test specific members?

You have access to a Python sandbox. Generate Python code to:
- Test claimed solutions against the original condition
- Search for counterexamples by brute force
- Verify boundary cases

When generating Python code:
- Use only standard library + sympy (for math)
- Keep code simple and focused on ONE test per block
- Print clear PASS/FAIL results with explanations
- Always test both directions for "if and only if" claims


# Current User Prompt
PROBLEM STATEMENT:
RMM 2026 Problem 5: In triangle ABC with AB < AC, let O be the circumcenter. Let XYZT be a parallelogram inside triangle ABC such that angle AXB = angle AZC, angle AZB = angle AXC, angle AYB = angle ATC, and angle ATB = angle AYC. Prove that the intersection of diagonals XZ and YT lies on the circumcircle of triangle BOC.

CLAIMED ANSWER/PROOF:
**Repaired Proof.** Let \(H\) be the foot from \(A\) to \(BC\). Choose coordinates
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

Set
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

We first note that \(\alpha\ne0\). Indeed, if \(\alpha=0\), then the formula for \(P\) gives
\[
P=(0,0),
\]
so \(s=0\), contradicting the fact that \(P\) is interior to \(\triangle ABC\), where \(0<s<a\). Hence \(\alpha\ne0\), and in particular \(O\notin BC\), so the circumcircle of \(\triangle BOC\) is well-defined.

Every circle through \(B\) and \(C\) has equation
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
Thus \(P\) lies on the circle through \(B,O,C\), i.e. on the circumcircle of \(\triangle BOC\).

Therefore the intersection of the diagonals \(XZ\) and \(YT\) lies on the circumcircle of \(\triangle BOC\). \(\square\)

---

You are a blind falsifier. You have NOT seen how this proof was developed. Analyze this claim skeptically.

First, identify potential weaknesses:
1. What COULD be wrong with this claim?
2. Are there boundary cases to check?
3. Does the proof establish BOTH necessary and sufficient conditions?
4. For 'find all' problems: are there solutions the proof might have missed?

Then, generate Python test code to check the claim. Wrap each test in a ```python code block. Each test should:
- Test ONE specific aspect of the claim
- Print clear results (PASS/FAIL with explanation)
- Use only standard library + sympy
- Be self-contained (no imports between blocks)
- Test the original theorem/claim as stated, not a weakened variant

Generate at least 2-3 different tests covering:
- Forward direction: do claimed solutions actually satisfy the condition?
- Backward direction: are there counterexamples under the original assumptions?
- Boundary/edge cases

IMPORTANT: For 'find all' problems, ALWAYS brute-force check small values to find the complete solution set and compare with the claim.
IMPORTANT: Do NOT write Python tests that intentionally drop or weaken the theorem's assumptions. If you want to discuss whether assumptions are necessary, do that in prose only.
