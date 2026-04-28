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


# Transcript
<user>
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
</user>

<assistant>
**Potential Weaknesses**

1. The proof relies on “inside” meaning strictly inside. If boundary vertices are allowed, the cotangent denominators or angle definitions can degenerate.
2. The heavy algebra steps producing (1) and (2) are not shown. A sign/factor error there would be fatal.
3. The proof assumes a nondegenerate parallelogram, i.e. the two diagonal directions are nonparallel.
4. The case \(a^2=bc\) makes \(O\in BC\), so the “circumcircle of \(BOC\)” is degenerate. The proof argues this case is impossible under the hypotheses, but this is a key boundary case to test.
5. This is not a “find all” or iff claim. The proof only needs necessity: angle conditions imply \(P\) lies on the circle. It does not need to prove every point on that circle comes from such a parallelogram.

I do not see an immediate counterexample, but the algebraic reduction is the main place I would attack.

```python
# Test 1: explicit forward example satisfying the original angle conditions.
import math

a, b, c = 3.0, 1.0, 2.0
A, B, C = (0.0, a), (-b, 0.0), (c, 0.0)
P = (7.0 / 37.0, 42.0 / 37.0)

def angle(U, V, W):
    ux, uy = U; vx, vy = V; wx, wy = W
    ax, ay = vx - ux, vy - uy
    bx, by = wx - ux, wy - uy
    return math.atan2(abs(ax * by - ay * bx), ax * bx + ay * by)

def inside(Q):
    x, y = Q
    alpha = y / a
    rem = 1 - alpha
    gamma = (x + b * rem) / (b + c)
    beta = rem - gamma
    return min(alpha, beta, gamma) > 1e-9

def d_from_slope(t):
    r, s = P
    h = a - s
    n2 = (h*h - r*r - 2*t*r*h) / (t*t + 1)
    n = math.sqrt(n2)
    return (t*n, n)

def circle_residual(Q):
    delta = c - b
    alpha = a*a - b*c
    O = (delta / 2, alpha / (2*a))
    phi = lambda R: R[0]**2 + R[1]**2 - delta * R[0] - b*c
    lam = -phi(O) / O[1]
    return abs(phi(Q) + lam * Q[1])

d1, d2 = d_from_slope(4.0), d_from_slope(4.5)
X = (P[0] + d1[0], P[1] + d1[1])
Z = (P[0] - d1[0], P[1] - d1[1])
Y = (P[0] + d2[0], P[1] + d2[1])
T = (P[0] - d2[0], P[1] - d2[1])

errs = [
    abs(angle(X, A, B) - angle(Z, A, C)),
    abs(angle(Z, A, B) - angle(X, A, C)),
    abs(angle(Y, A, B) - angle(T, A, C)),
    abs(angle(T, A, B) - angle(Y, A, C)),
]
cross = abs(d1[0] * d2[1] - d1[1] * d2[0])
ok = all(inside(Q) for Q in [X, Y, Z, T]) and cross > 1e-9
ok = ok and max(errs) < 1e-7 and circle_residual(P) < 1e-7

print("PASS" if ok else "FAIL", "explicit parallelogram test")
print("max angle error:", max(errs), "circle residual:", circle_residual(P))
```

```python
# Test 2: counterexample hunt over many generated configurations.
# Each generated pair is checked against the ORIGINAL angle conditions.
import math

triangles = [(3,1,2), (2,1,3), (4,1,3), (5,2,4), (5,-1,4)]

def angle(U, V, W):
    ux, uy = U; vx, vy = V; wx, wy = W
    ax, ay = vx - ux, vy - uy
    bx, by = wx - ux, wy - uy
    return math.atan2(abs(ax * by - ay * bx), ax * bx + ay * by)

def inside(Q, a, b, c):
    x, y = Q
    alpha = y / a
    rem = 1 - alpha
    gamma = (x + b * rem) / (b + c)
    beta = rem - gamma
    return min(alpha, beta, gamma) > 1e-9

def circle_residual(P, a, b, c):
    delta = c - b
    alpha = a*a - b*c
    O = (delta / 2, alpha / (2*a))
    phi = lambda R: R[0]**2 + R[1]**2 - delta * R[0] - b*c
    return abs(phi(P) - phi(O) * P[1] / O[1])

failures = []
checked = 0

for a, b, c in triangles:
    A, B, C = (0.0, a), (-b, 0.0), (c, 0.0)
    delta, alpha = c - b, a*a - b*c
    L = 4*a*a + delta*delta
    P = (delta * alpha / L, 2*a * alpha / L)
    r, s = P
    h = a - s
    candidates = []

    for k in range(-240, 241):
        if k == 0:
            continue
        t = k / 40.0
        n2 = (h*h - r*r - 2*t*r*h) / (t*t + 1)
        if n2 <= 1e-12:
            continue
        for sign in (1, -1):
            n = sign * math.sqrt(n2)
            m = t * n
            U, V = (r + m, s + n), (r - m, s - n)
            if inside(U, a, b, c) and inside(V, a, b, c):
                e1 = abs(angle(U, A, B) - angle(V, A, C))
                e2 = abs(angle(V, A, B) - angle(U, A, C))
                if max(e1, e2) < 1e-7:
                    candidates.append((m, n))

    for i in range(min(len(candidates), 12)):
        for j in range(i + 1, min(len(candidates), 12)):
            d1, d2 = candidates[i], candidates[j]
            if abs(d1[0]*d2[1] - d1[1]*d2[0]) > 1e-9:
                checked += 1
                if circle_residual(P, a, b, c) > 1e-7:
                    failures.append((a, b, c, P))

print("FAIL" if failures or checked == 0 else "PASS",
      "checked", checked, "nonparallel valid configurations")
if failures:
    print("counterexample candidates:", failures[:3])
```

```python
# Test 3: boundary case a^2 = bc, where O lies on BC and circle BOC degenerates.
# Search for a strict interior grid parallelogram satisfying the original angle conditions.
import math

a, b, c = 2.0, 1.0, 4.0
A, B, C = (0.0, a), (-b, 0.0), (c, 0.0)
N = 12

def inside(Q):
    x, y = Q
    alpha = y / a
    rem = 1 - alpha
    gamma = (x + b * rem) / (b + c)
    beta = rem - gamma
    return min(alpha, beta, gamma) > 1e-12

def angle(U, V, W):
    ux, uy = U; vx, vy = V; wx, wy = W
    ax, ay = vx - ux, vy - uy
    bx, by = wx - ux, wy - uy
    return math.atan2(abs(ax * by - ay * bx), ax * bx + ay * by)

pts = [(ix/N, iy/N)
       for ix in range(int(-b*N), int(c*N)+1)
       for iy in range(0, int(a*N)+1)
       if inside((ix/N, iy/N))]

pairs = {}
for U in pts:
    for V in pts:
        if U == V:
            continue
        e1 = abs(angle(U, A, B) - angle(V, A, C))
        e2 = abs(angle(V, A, B) - angle(U, A, C))
        if e1 < 1e-10 and e2 < 1e-10:
            key = (round((U[0]+V[0])*N), round((U[1]+V[1])*N))
            pairs.setdefault(key, []).append((U[0]-V[0], U[1]-V[1]))

found = False
for ds in pairs.values():
    for i in range(len(ds)):
        for j in range(i+1, len(ds)):
            if abs(ds[i][0]*ds[j][1] - ds[i][1]*ds[j][0]) > 1e-12:
                found = True

print("FAIL" if found else "PASS",
      "degenerate-circle boundary search; grid points:", len(pts))
```
</assistant>

# Current User Prompt
Here are the results of your Python tests:

Test 1: I do not see an immediate counterexample, but the algebraic reduction is the main place I would a...
Status: PASSED
Output:
PASS explicit parallelogram test
max angle error: 4.440892098500626e-16 circle residual: 3.3306690738754696e-16


Test 2: Python check 2
Status: PASSED
Output:
PASS checked 264 nonparallel valid configurations


Test 3: Python check 3
Status: PASSED
Output:
PASS degenerate-circle boundary search; grid points: 673


Based on these test results AND your initial analysis, give your FINAL VERDICT.

Respond in this EXACT format:
VERDICT: PASS | FAIL | UNCERTAIN
COUNTEREXAMPLE: (describe any counterexample found, or NONE)
MISSING_CASES: (list any missing cases, one per line, or NONE)
REASONING: (your overall assessment)
SUGGESTIONS: (what should be fixed or checked further, or NONE)
