## unit_circumcircle_parallelogram_normalization: Apply a similarity so that O is the origin and the circumcircle of ABC is |z|=1. Denote the affixes of A,B,C,X,Y,Z,T and the diagonal midpoint by a,b,c,x,y,z,t,p, so z=2p-x and t=2p-y.
<!-- note_id: proof:unit_circumcircle_parallelogram_normalization; roadmap_id: 20260424_174203-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_174203-roadmap-1:step:1; step: 1; prop_id: unit_circumcircle_parallelogram_normalization; dependencies: unit_circumcircle_parallelogram_normalization -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly normalizes the plane by a direct similarity centered at \(O\) and scaled by the circumradius, preserving all relevant angle, midpoint, parallelogram, and incidence properties. It also correctly derives \(z=2p-x\) and \(t=2p-y\) from the diagonal-bisecting property of a parallelogram.

Reasoning:
Let \(R\) be the circumradius of \(\triangle ABC\). Since \(A,B,C\) are non-collinear, \(R>0\). Identify the plane with the complex plane after choosing an orientation-preserving orthonormal coordinate system with origin at \(O\), and then apply the direct similarity
\[
P\longmapsto \frac{P-O}{R}.
\]
This sends \(O\) to \(0\) and sends the circumcircle of \(\triangle ABC\) to the unit circle \(|w|=1\). Thus, if the images of \(A,B,C\) have affixes \(a,b,c\), then
\[
|a|=|b|=|c|=1.
\]

This transformation is a similarity, so it preserves directed angles, ratios of lengths, parallelograms, midpoints, betweenness, and the property of lying inside \(\triangle ABC\). Therefore the given angle conditions and the condition that \(XYZT\) is a parallelogram inside the triangle are unchanged in the normalized picture. Also, the desired conclusion is preserved: a point lies on the circumcircle of \(BOC\) in the original plane if and only if its image lies on the circumcircle through \(b,0,c\).

Now denote by
\[
x,y,z,t
\]
the affixes of \(X,Y,Z,T\), respectively, and let \(p\) be the affix of the intersection of the diagonals \(XZ\) and \(YT\). Since \(XYZT\) is a parallelogram, its diagonals bisect each other. Hence their common intersection is the midpoint of both \(XZ\) and \(YT\). In complex coordinates, midpoint affixes are arithmetic means, so
\[
p=\frac{x+z}{2}=\frac{y+t}{2}.
\]
Therefore
\[
z=2p-x,\qquad t=2p-y.
\]

Thus, without loss of generality, we may work in complex coordinates with \(O=0\), the circumcircle of \(ABC\) equal to \(|w|=1\), affixes \(a,b,c,x,y,z,t,p\), and
\[
|a|=|b|=|c|=1,\qquad z=2p-x,\qquad t=2p-y.
\]
This proves Step 1.

Proof detail:
Let \(R\) be the circumradius of \(\triangle ABC\). Since \(A,B,C\) are non-collinear, \(R>0\). Identify the plane with the complex plane after choosing an orientation-preserving orthonormal coordinate system with origin at \(O\), and then apply the direct similarity
\[
P\longmapsto \frac{P-O}{R}.
\]
This sends \(O\) to \(0\) and sends the circumcircle of \(\triangle ABC\) to the unit circle \(|w|=1\). Thus, if the images of \(A,B,C\) have affixes \(a,b,c\), then
\[
|a|=|b|=|c|=1.
\]

This transformation is a similarity, so it preserves directed angles, ratios of lengths, parallelograms, midpoints, betweenness, and the property of lying inside \(\triangle ABC\). Therefore the given angle conditions and the condition that \(XYZT\) is a parallelogram inside the triangle are unchanged in the normalized picture. Also, the desired conclusion is preserved: a point lies on the circumcircle of \(BOC\) in the original plane if and only if its image lies on the circumcircle through \(b,0,c\).

Now denote by
\[
x,y,z,t
\]
the affixes of \(X,Y,Z,T\), respectively, and let \(p\) be the affix of the intersection of the diagonals \(XZ\) and \(YT\). Since \(XYZT\) is a parallelogram, its diagonals bisect each other. Hence their common intersection is the midpoint of both \(XZ\) and \(YT\). In complex coordinates, midpoint affixes are arithmetic means, so
\[
p=\frac{x+z}{2}=\frac{y+t}{2}.
\]
Therefore
\[
z=2p-x,\qquad t=2p-y.
\]

Thus, without loss of generality, we may work in complex coordinates with \(O=0\), the circumcircle of \(ABC\) equal to \(|w|=1\), affixes \(a,b,c,x,y,z,t,p\), and
\[
|a|=|b|=|c|=1,\qquad z=2p-x,\qquad t=2p-y.
\]
This proves Step 1.
## coordinate_normalization: Apply a direct similarity and rotation so that A=(0,a), B=(-b,0), C=(c,0), with a>0, b+c>0, and AB<AC giving c^2>b^2. Let P=(r,s) be the common midpoint of the parallelogram diagonals, and write X=P+d1, Z=P-d1, Y=P+d2, T=P-d2, where d1=(m1,n1), d2=(m2,n2) are non-parallel because the parallelogram is nondegenerate.
<!-- note_id: proof:coordinate_normalization; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:1; step: 1; prop_id: coordinate_normalization; dependencies: coordinate_normalization -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly normalizes coordinates using the altitude foot, derives \(a>0\), \(b+c>0\), and \(c^2>b^2\) from \(AB<AC\). It also correctly uses the parallelogram midpoint property to write opposite vertices as \(P\pm d_1\), \(P\pm d_2\), and justifies non-parallel diagonal directions from nondegeneracy.

Reasoning:
Step 1 is valid as a coordinate normalization.

Let \(H\) be the foot of the perpendicular from \(A\) to the line \(BC\). Choose coordinates with origin \(H\), \(x\)-axis the line \(BC\) directed from \(B\) to \(C\), and positive \(y\)-axis pointing into the half-plane containing \(A\). This is achieved by a similarity of the plane, and all relevant properties are preserved: angle equalities, parallelograms, midpoint relations, containment in the triangle, circumcenters/circles, and circle incidence.

Thus
\[
A=(0,a)
\]
with \(a=AH>0\). Since \(B,C\in BC\), write
\[
B=(-b,0),\qquad C=(c,0)
\]
for real numbers \(b,c\). Because the \(x\)-axis is directed from \(B\) to \(C\),
\[
c-(-b)=b+c=BC>0.
\]
Also
\[
AB^2=a^2+b^2,\qquad AC^2=a^2+c^2.
\]
The hypothesis \(AB<AC\) gives
\[
a^2+b^2<a^2+c^2,
\]
hence
\[
b^2<c^2,
\]
or equivalently \(c^2>b^2\).

Now let \(P\) be the intersection point of the diagonals of the parallelogram \(XYZT\). Diagonals of a parallelogram bisect each other, so
\[
P=\frac{X+Z}{2}=\frac{Y+T}{2}.
\]
Write \(P=(r,s)\). Define
\[
d_1=X-P=(m_1,n_1),\qquad d_2=Y-P=(m_2,n_2).
\]
Then, from the midpoint equalities,
\[
Z=2P-X=P-d_1,\qquad T=2P-Y=P-d_2.
\]
Therefore
\[
X=P+d_1,\quad Z=P-d_1,\quad Y=P+d_2,\quad T=P-d_2.
\]

Finally, since \(XYZT\) is a genuine nondegenerate parallelogram, its adjacent side vectors are not parallel. The two diagonal directions are therefore not parallel either: if the diagonals \(XZ\) and \(YT\) were parallel, then the parallelogram would have zero area. Hence \(d_1\) and \(d_2\) are non-parallel.

This proves the claimed coordinate setup.

Proof detail:
Step 1 is valid as a coordinate normalization.

Let \(H\) be the foot of the perpendicular from \(A\) to the line \(BC\). Choose coordinates with origin \(H\), \(x\)-axis the line \(BC\) directed from \(B\) to \(C\), and positive \(y\)-axis pointing into the half-plane containing \(A\). This is achieved by a similarity of the plane, and all relevant properties are preserved: angle equalities, parallelograms, midpoint relations, containment in the triangle, circumcenters/circles, and circle incidence.

Thus
\[
A=(0,a)
\]
with \(a=AH>0\). Since \(B,C\in BC\), write
\[
B=(-b,0),\qquad C=(c,0)
\]
for real numbers \(b,c\). Because the \(x\)-axis is directed from \(B\) to \(C\),
\[
c-(-b)=b+c=BC>0.
\]
Also
\[
AB^2=a^2+b^2,\qquad AC^2=a^2+c^2.
\]
The hypothesis \(AB<AC\) gives
\[
a^2+b^2<a^2+c^2,
\]
hence
\[
b^2<c^2,
\]
or equivalently \(c^2>b^2\).

Now let \(P\) be the intersection point of the diagonals of the parallelogram \(XYZT\). Diagonals of a parallelogram bisect each other, so
\[
P=\frac{X+Z}{2}=\frac{Y+T}{2}.
\]
Write \(P=(r,s)\). Define
\[
d_1=X-P=(m_1,n_1),\qquad d_2=Y-P=(m_2,n_2).
\]
Then, from the midpoint equalities,
\[
Z=2P-X=P-d_1,\qquad T=2P-Y=P-d_2.
\]
Therefore
\[
X=P+d_1,\quad Z=P-d_1,\quad Y=P+d_2,\quad T=P-d_2.
\]

Finally, since \(XYZT\) is a genuine nondegenerate parallelogram, its adjacent side vectors are not parallel. The two diagonal directions are therefore not parallel either: if the diagonals \(XZ\) and \(YT\) were parallel, then the parallelogram would have zero area. Hence \(d_1\) and \(d_2\) are non-parallel.

This proves the claimed coordinate setup.
## cot_AUB_AUC_formulas: For an arbitrary interior point U=(x,y), prove the cotangent formulas cot angle AUB = (x(x+b)+y^2-ay)/(a(x+b)-by) and cot angle AUC = (x^2-cx+y^2-ay)/(a(c-x)-cy). Verify that the two denominators are positive for interior points, so equality of the corresponding angles is exactly equality of these cotangents.
<!-- note_id: proof:cot_AUB_AUC_formulas; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:2; step: 2; prop_id: cot_AUB_AUC_formulas; dependencies: cot_AUB_AUC_formulas -->

=== Step 2 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly computes the dot products and signed determinants, then uses strict interior barycentric coordinates to show both denominators are positive. Since the relevant angles lie in \((0,\pi)\) and \(\cot\) is injective there, equality of angles is exactly equality of the displayed cotangents.

Reasoning:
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

Proof detail:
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
## opposite_pair_angle_swap_polynomial_equiv: For a general opposite pair U=P+d and V=P-d, with d=(m,n), translate angle AUB=angle AVC and angle AVB=angle AUC into the two cross-multiplied polynomial equations B(P+d)=C(P-d) and C(P+d)=B(P-d), where B and C denote the two cotangent functions from the previous step.
<!-- note_id: proof:opposite_pair_angle_swap_polynomial_equiv; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:3; step: 3; prop_id: opposite_pair_angle_swap_polynomial_equiv; dependencies: opposite_pair_angle_swap_polynomial_equiv -->

=== Step 3 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly uses Step 2 for both interior points \(U\) and \(V\), applies injectivity of \(\cot\) on \((0,\pi)\), and legitimately clears positive denominators to obtain the stated cross-multiplied polynomial equations. This is exactly the requested translation of the two angle-swap conditions.

Reasoning:
Let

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

and both denominators are positive.

Now take an admissible opposite pair

\[
U=P+d=(r+m,s+n),\qquad V=P-d=(r-m,s-n).
\]

Since \(U,V\) are vertices of the parallelogram inside \(\triangle ABC\), both are interior points, so Step 2 applies to both.

The condition

\[
\angle AUB=\angle AVC
\]

is equivalent, because both angles lie in \((0,\pi)\) and \(\cot\) is injective on \((0,\pi)\), to

\[
\cot \angle AUB=\cot \angle AVC.
\]

Using Step 2 at \(U\) and \(V\), this becomes

\[
\mathcal B(U)=\mathcal C(V),
\]

that is,

\[
\mathcal B(P+d)=\mathcal C(P-d).
\]

Similarly,

\[
\angle AVB=\angle AUC
\]

is equivalent to

\[
\cot \angle AVB=\cot \angle AUC,
\]

hence to

\[
\mathcal B(V)=\mathcal C(U),
\]

or equivalently

\[
\mathcal C(P+d)=\mathcal B(P-d).
\]

Because all four denominators are positive, none is zero, so clearing denominators is legitimate and introduces no extra solutions. Explicitly, the first equation is the polynomial identity

\[
N_B(P+d)D_C(P-d)=N_C(P-d)D_B(P+d),
\]

and the second is

\[
N_C(P+d)D_B(P-d)=N_B(P-d)D_C(P+d),
\]

where

\[
N_B(x,y)=x(x+b)+y^2-ay,\quad D_B(x,y)=a(x+b)-by,
\]

\[
N_C(x,y)=x^2-cx+y^2-ay,\quad D_C(x,y)=a(c-x)-cy.
\]

Thus the two angle-swap conditions for the opposite pair \(U=P+d,\ V=P-d\) translate exactly into the two cross-multiplied polynomial equations

\[
\mathcal B(P+d)=\mathcal C(P-d),\qquad
\mathcal C(P+d)=\mathcal B(P-d).
\]

This proves Step 3.

Proof detail:
Let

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

and both denominators are positive.

Now take an admissible opposite pair

\[
U=P+d=(r+m,s+n),\qquad V=P-d=(r-m,s-n).
\]

Since \(U,V\) are vertices of the parallelogram inside \(\triangle ABC\), both are interior points, so Step 2 applies to both.

The condition

\[
\angle AUB=\angle AVC
\]

is equivalent, because both angles lie in \((0,\pi)\) and \(\cot\) is injective on \((0,\pi)\), to

\[
\cot \angle AUB=\cot \angle AVC.
\]

Using Step 2 at \(U\) and \(V\), this becomes

\[
\mathcal B(U)=\mathcal C(V),
\]

that is,

\[
\mathcal B(P+d)=\mathcal C(P-d).
\]

Similarly,

\[
\angle AVB=\angle AUC
\]

is equivalent to

\[
\cot \angle AVB=\cot \angle AUC,
\]

hence to

\[
\mathcal B(V)=\mathcal C(U),
\]

or equivalently

\[
\mathcal C(P+d)=\mathcal B(P-d).
\]

Because all four denominators are positive, none is zero, so clearing denominators is legitimate and introduces no extra solutions. Explicitly, the first equation is the polynomial identity

\[
N_B(P+d)D_C(P-d)=N_C(P-d)D_B(P+d),
\]

and the second is

\[
N_C(P+d)D_B(P-d)=N_B(P-d)D_C(P+d),
\]

where

\[
N_B(x,y)=x(x+b)+y^2-ay,\quad D_B(x,y)=a(x+b)-by,
\]

\[
N_C(x,y)=x^2-cx+y^2-ay,\quad D_C(x,y)=a(c-x)-cy.
\]

Thus the two angle-swap conditions for the opposite pair \(U=P+d,\ V=P-d\) translate exactly into the two cross-multiplied polynomial equations

\[
\mathcal B(P+d)=\mathcal C(P-d),\qquad
\mathcal C(P+d)=\mathcal B(P-d).
\]

This proves Step 3.
## opposite_pair_constraint: Add the two polynomial equations and simplify. With h=a-s, prove the universal constraint n(m^2+n^2+r^2-h^2)+2mrh=0 for every admissible opposite pair.
<!-- note_id: proof:opposite_pair_constraint; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:4; step: 4; prop_id: opposite_pair_constraint; dependencies: opposite_pair_constraint -->

=== Step 4 [PROVED] ===
Verification: proved

Verification notes:
The algebra correctly adds the two Step 3 cross-multiplied equations, all non-\(Q\) terms cancel, and since \(b+c>0\), it obtains \(Q_1\ell_2-Q_2\ell_1=0\). The final expansion is correct and gives exactly \(n(m^2+n^2+r^2-h^2)+2mrh=0\).

Reasoning:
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

Proof detail:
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
## step5_factor_or_linear_condition: Subtract the two polynomial equations and reduce using the universal constraint. For n not equal to 0 and t=m/n, prove the factorization (rt-h)(ht+r)(M(P)t+N(P))=0, where M(P)=2ar-(c-b)s and N(P)=-a^2+2as+bc+(c-b)r. Treat the n=0 case separately and show it leads to the same homogeneous linear condition M(P)m+N(P)n=0 unless one of the same excluded degeneracies occurs.
<!-- note_id: proof:step5_factor_or_linear_condition; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:5; step: 5; prop_id: step5_factor_or_linear_condition; dependencies: step5_factor_or_linear_condition -->

=== Step 5 [PROVED] ===
Verification: proved

Verification notes:
The displayed polynomial identity is correct, and together with \(S=0\) and the universal constraint it yields the required three-factor condition for \(n\neq0\). The \(n=0\) case is also handled correctly: \(rh=0\), the \(r=0\) branch is impossible for an admissible pair, and the \(h=0\) branch gives \(M m+N n=0\) except when one of \(U,V\) is \(A\).

Reasoning (compressed):
**Step 5 Summary**

Set \(\lambda=a-y\) and \(Q(W)=x^2+\lambda^2-a\lambda\), so
\[
\mathcal B(W)=\frac{Q(W)+bx}{ax+b\lambda},\qquad
\mathcal C(W)=\frac{Q(W)-cx}{c\lambda-ax}.
\]
For \(U=P+d\), \(V=P-d\), write
\[
x_\pm=r\pm m,\qquad \lambda_\pm=h\mp n,\qquad h=a-s.
\]
The Step 3 equations are \(E_1=E_2=0\). Let \(S=E_1-E_2\). Step 4 gives the universal relation
\[
n(m^2+n^2+r^2-h^2)+2mrh=0. \tag{1}
\]

If \(n\neq 0\), put \(t=m/n\). Then (1) becomes
\[
n^2(1+t^2)+r^2-h^2+2rht=0. \tag{2}
\]
With
\[
M=2ar-(c-b)(a-h),\qquad N=a^2-2ah+bc+(c-b)r,
\]
direct expansion gives
\[
(1+t^2)S+4(rt-h)(ht+r)(Mt+N)
=
2\bigl(M(t^2-1)+2Nt\bigr)
\bigl(n^2(1+t^2)+r^2-h^2+2rht\bigr).
\]
Since \(S=0\) and the final factor vanishes by (2),
\[
(rt-h)(ht+r)(Mt+N)=0.
\]

If \(n=0\), then \(m\neq 0\). Relation (1) gives \(2mrh=0\), hence \(rh=0\). If \(r=0\), substituting \(n=r=0\) into \(S=0\) yields
\[
2(a-h)(b-c)(h^2+m^2)=0,
\]
impossible because \(a-h=s>0\), \(h^2+m^2>0\), and \(b\neq c\). Thus \(h=0\). Substituting \(n=h=0\) gives
\[
0=-2a(r-m)(r+m)(b-c+2r).
\]
If \(r=\pm m\), then one of \(U,V\) equals \(A=(0,a)\), an excluded degeneracy. Otherwise \(b-c+2r=0\), so
\[
M=a(b-c+2r)=0,
\]
and hence
\[
Mm+Nn=0.
\]

Thus Step 5 follows: in the nondegenerate cases the required factor/linear condition is forced, while the only exceptions are precisely the excluded vertex-at-\(A\) degeneracies.

Proof detail:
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
## admissible_direction_linear_constraint: Exclude the two spurious factors. Show that rt-h=0 is incompatible with a real nonzero admissible d after using the universal constraint, except for the impossible case P=A; and ht+r=0 forces d to be parallel and equal in length to AP, so one of U,V is A, impossible for an interior parallelogram. Conclude that every valid opposite-pair direction d satisfies M(P)m+N(P)n=0.
<!-- note_id: proof:admissible_direction_linear_constraint; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:6; step: 6; prop_id: admissible_direction_linear_constraint; dependencies: admissible_direction_linear_constraint -->

=== Step 6 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly uses the universal constraint and Step 5 factorization to eliminate both spurious factors for \(n\ne0\), then treats \(n=0\) separately and derives a contradiction. Therefore every admissible opposite-pair direction satisfies \(M(P)m+N(P)n=0\), exactly as requested.

Reasoning (compressed):
**MEMO**

For any admissible opposite-pair direction \(d=(m,n)\), one must have \(n\ne0\), and the direction satisfies
\[
M(P)m+N(P)n=0.
\]

**NOTES**

Since \(U=P+d\) and \(V=P-d\) are interior and the triangle is convex, their midpoint \(P=(r,s)\) is interior. Hence
\[
0<s<a,\qquad h=a-s>0.
\]

Assume \(n\ne0\) and set \(t=m/n\). Step 4 gives
\[
(1+t^2)n^2+r^2-h^2+2trh=0,
\]
while Step 5 gives
\[
(rt-h)(ht+r)(M(P)t+N(P))=0.
\]

The factor \(rt-h\) cannot vanish: if \(r=0\), then \(h=0\), contradicting interiority; if \(r\ne0\), substituting \(t=h/r\) into the Step 4 equation yields a strictly positive expression.

The factor \(ht+r\) also cannot vanish. Then \(d\parallel A-P=(-r,h)\). Substituting \(t=-r/h\) into Step 4 forces \(n^2=h^2\), hence \(d=\pm(A-P)\), so one of \(U,V\) equals \(A\), impossible for an interior pair.

Therefore
\[
M(P)t+N(P)=0,
\]
and multiplying by \(n\) gives
\[
M(P)m+N(P)n=0.
\]

It remains to exclude \(n=0\). Then \(m\ne0\), and the universal constraint gives \(2mrh=0\), so \(r=0\). With
\[
K=m^2+h^2-ah,
\]
the equation \(\mathcal B(P+d)=\mathcal C(P-d)\) simplifies to
\[
(c-b)(hK-am^2)=0.
\]
Since \(c-b>0\), we get
\[
hK-am^2=(h-a)(m^2+h^2)=-s(m^2+h^2)=0,
\]
contradicting \(s>0\). Thus \(n=0\) is impossible.

Hence every admissible direction satisfies \(n\ne0\) and
\[
\boxed{M(P)m+N(P)n=0}.
\]

Proof detail:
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
## parallelogram_center_equations: Apply the linear direction condition to both diagonal directions d1 and d2. Since d1 and d2 are non-parallel, the only linear form vanishing on both is the zero form; hence M(P)=0 and N(P)=0.
<!-- note_id: proof:parallelogram_center_equations; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:7; step: 7; prop_id: parallelogram_center_equations; dependencies: parallelogram_center_equations -->

=== Step 7 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly applies Step 6 to both opposite pairs \(X,Z\) and \(Y,T\), obtaining the same linear condition for two nonparallel direction vectors. Since a nonzero linear form cannot vanish on two nonparallel vectors in \(\mathbb R^2\), it follows that \(M(P)=N(P)=0\).

Reasoning:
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

Proof detail:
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
## solve_rs_from_MN_zero: Solve M(P)=N(P)=0 explicitly to obtain r=(c-b)(a^2-bc)/(4a^2+(c-b)^2) and s=2a(a^2-bc)/(4a^2+(c-b)^2).
<!-- note_id: proof:solve_rs_from_MN_zero; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:8; step: 8; prop_id: solve_rs_from_MN_zero; dependencies: solve_rs_from_MN_zero -->

=== Step 8 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly translates \(M(P)=N(P)=0\) into a nonsingular linear system in \(r,s\), since \(4a^2+(c-b)^2>0\). Cramer’s rule then gives exactly the stated formulas for \(r\) and \(s\).

Reasoning:
From Step 7 we have

\[
M(P)=0,\qquad N(P)=0,
\]

where

\[
M(P)=2ar-(c-b)s
\]

and

\[
N(P)=-a^2+2as+bc+(c-b)r.
\]

Thus \(r,s\) satisfy the linear system

\[
2ar-(c-b)s=0
\tag{1}
\]

and

\[
(c-b)r+2as=a^2-bc.
\tag{2}
\]

Equivalently,

\[
\begin{pmatrix}
2a & -(c-b)\\
c-b & 2a
\end{pmatrix}
\begin{pmatrix}
r\\
s
\end{pmatrix}
=
\begin{pmatrix}
0\\
a^2-bc
\end{pmatrix}.
\]

The determinant of the coefficient matrix is

\[
(2a)(2a)-\bigl(-(c-b)\bigr)(c-b)
=
4a^2+(c-b)^2.
\]

Since \(a>0\), this determinant is strictly positive, so the system has a unique solution.

By Cramer’s rule,

\[
r=
\frac{
\begin{vmatrix}
0 & -(c-b)\\
a^2-bc & 2a
\end{vmatrix}
}{
4a^2+(c-b)^2
}
=
\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2}.
\]

Similarly,

\[
s=
\frac{
\begin{vmatrix}
2a & 0\\
c-b & a^2-bc
\end{vmatrix}
}{
4a^2+(c-b)^2
}
=
\frac{2a(a^2-bc)}{4a^2+(c-b)^2}.
\]

Therefore

\[
\boxed{
r=\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2},
\qquad
s=\frac{2a(a^2-bc)}{4a^2+(c-b)^2}.
}
\]

This proves Step 8.

Proof detail:
From Step 7 we have

\[
M(P)=0,\qquad N(P)=0,
\]

where

\[
M(P)=2ar-(c-b)s
\]

and

\[
N(P)=-a^2+2as+bc+(c-b)r.
\]

Thus \(r,s\) satisfy the linear system

\[
2ar-(c-b)s=0
\tag{1}
\]

and

\[
(c-b)r+2as=a^2-bc.
\tag{2}
\]

Equivalently,

\[
\begin{pmatrix}
2a & -(c-b)\\
c-b & 2a
\end{pmatrix}
\begin{pmatrix}
r\\
s
\end{pmatrix}
=
\begin{pmatrix}
0\\
a^2-bc
\end{pmatrix}.
\]

The determinant of the coefficient matrix is

\[
(2a)(2a)-\bigl(-(c-b)\bigr)(c-b)
=
4a^2+(c-b)^2.
\]

Since \(a>0\), this determinant is strictly positive, so the system has a unique solution.

By Cramer’s rule,

\[
r=
\frac{
\begin{vmatrix}
0 & -(c-b)\\
a^2-bc & 2a
\end{vmatrix}
}{
4a^2+(c-b)^2
}
=
\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2}.
\]

Similarly,

\[
s=
\frac{
\begin{vmatrix}
2a & 0\\
c-b & a^2-bc
\end{vmatrix}
}{
4a^2+(c-b)^2
}
=
\frac{2a(a^2-bc)}{4a^2+(c-b)^2}.
\]

Therefore

\[
\boxed{
r=\frac{(c-b)(a^2-bc)}{4a^2+(c-b)^2},
\qquad
s=\frac{2a(a^2-bc)}{4a^2+(c-b)^2}.
}
\]

This proves Step 8.
## step9_P_on_BOC_circumcircle: Compute O=((c-b)/2,(a^2-bc)/(2a)). For a^2 not equal to bc, write the equation of the circle through B, O, C and substitute the coordinates of P from the previous step to verify the equation identically. If a^2=bc, then O lies on BC and the same equations give P=(0,0), which lies on the degenerate limiting circle line BOC; otherwise this right-angle case is excluded by the phrase circumcircle of triangle BOC.
<!-- note_id: proof:step9_P_on_BOC_circumcircle; roadmap_id: 20260424_174203-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_174203-roadmap-2:step:9; step: 9; prop_id: step9_P_on_BOC_circumcircle; dependencies: step9_P_on_BOC_circumcircle -->

=== Step 9 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly computes \(O\), derives the circle equation through \(B,O,C\) for \(a^2\ne bc\), and verifies by direct substitution that \(P\) satisfies it. It also handles \(a^2=bc\) exactly as requested, noting the collinear/degenerate case.

Reasoning (compressed):
**MEMO**

Step 9 follows by computing \(O=(\Delta/2,\alpha/(2a))\) and showing, for \(\alpha\ne0\), that \(P\) satisfies the unique circle equation through \(B,O,C\). The case \(\alpha=0\) is degenerate: \(B,O,C,P\) are collinear on \(BC\).

**NOTES**

Let
\[
\Delta=c-b,\qquad \alpha=a^2-bc,\qquad L=4a^2+\Delta^2,
\]
and by Step 8,
\[
P=(r,s)=\left(\frac{\Delta\alpha}{L},\frac{2a\alpha}{L}\right).
\]

The circumcenter of \(\triangle ABC\) lies on the perpendicular bisector of \(BC\), so \(O=(\Delta/2,k)\). From \(OA=OB\),
\[
-2ak+a^2=bc,
\]
hence
\[
O=\left(\frac{\Delta}{2},\frac{\alpha}{2a}\right).
\]

Assume \(\alpha\ne0\). Define
\[
\Phi(x,y)=x^2+y^2-\Delta x-bc.
\]
Every circle through \(B=(-b,0)\) and \(C=(c,0)\) has equation
\[
\Phi(x,y)+\lambda y=0.
\]
Since \(O_y=\alpha/(2a)\ne0\), the circle through \(B,O,C\) is determined by
\[
\frac{\Phi(x,y)}{y}=\frac{\Phi(O)}{O_y}.
\]
Thus it suffices to prove
\[
\frac{\Phi(P)}s=\frac{\Phi(O)}{O_y}.
\]

Compute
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
hence
\[
\frac{\Phi(P)}s
=
\frac{\alpha^2-\alpha\Delta^2-bcL}{2a\alpha}.
\]
Using
\[
\alpha\Delta^2+bcL
=
(a^2-bc)\Delta^2+bc(4a^2+\Delta^2)
=
a^2(\Delta^2+4bc)
=
a^2(b+c)^2,
\]
we get
\[
\frac{\Phi(P)}s
=
\frac{\alpha^2-a^2(b+c)^2}{2a\alpha}
=
\frac{\Phi(O)}{O_y}.
\]
Therefore \(P\) lies on the circle through \(B,O,C\).

If \(\alpha=0\), then
\[
O=\left(\frac{\Delta}{2},0\right),\qquad P=(0,0),
\]
so \(B,O,C,P\) all lie on \(BC\). This is the degenerate limiting circle case; if the circumcircle of \(\triangle BOC\) is required to be genuine, this collinear case is excluded.

Proof detail:
Proof of Step 9.

Let
\[
\Delta=c-b,\qquad \alpha=a^2-bc,\qquad L=4a^2+\Delta^2.
\]
By Step 8,
\[
P=(r,s)=\left(\frac{\Delta\alpha}{L},\frac{2a\alpha}{L}\right).
\]

First compute the circumcenter \(O\) of \(\triangle ABC\). Since \(B=(-b,0)\) and \(C=(c,0)\), the perpendicular bisector of \(BC\) is
\[
x=\frac{c-b}{2}=\frac{\Delta}{2}.
\]
Write \(O=(\Delta/2,k)\). From \(OA=OB\),
\[
\left(\frac{\Delta}{2}\right)^2+(k-a)^2
=
\left(\frac{b+c}{2}\right)^2+k^2.
\]
Thus
\[
-2ak+a^2=bc,
\]
so
\[
k=\frac{a^2-bc}{2a}=\frac{\alpha}{2a}.
\]
Hence
\[
O=\left(\frac{c-b}{2},\frac{a^2-bc}{2a}\right).
\]

Assume first that \(\alpha\ne0\), so \(B,O,C\) are not collinear. Define
\[
\Phi(x,y)=x^2+y^2-\Delta x-bc.
\]
Every circle through \(B\) and \(C\) has equation
\[
\Phi(x,y)+\lambda y=0,
\]
because substituting \(B=(-b,0)\) and \(C=(c,0)\) forces the coefficients of \(x\) and the constant term to be \(-\Delta\) and \(-bc\).

Since \(O_y=\alpha/(2a)\ne0\), the circle through \(B,O,C\) is determined by
\[
\frac{\Phi(x,y)}{y}=\frac{\Phi(O)}{O_y}.
\]
So it is enough to prove
\[
\frac{\Phi(P)}{s}=\frac{\Phi(O)}{O_y}.
\]

Now
\[
\Phi(O)
=
\frac{\Delta^2}{4}+\frac{\alpha^2}{4a^2}-\frac{\Delta^2}{2}-bc
=
\frac{\alpha^2}{4a^2}-\frac{(b+c)^2}{4},
\]
hence
\[
\frac{\Phi(O)}{O_y}
=
\frac{\alpha^2-a^2(b+c)^2}{2a\alpha}.
\]

Also,
\[
r^2+s^2
=
\frac{\alpha^2(\Delta^2+4a^2)}{L^2}
=
\frac{\alpha^2}{L}.
\]
Therefore
\[
\Phi(P)
=
\frac{\alpha^2}{L}-\frac{\alpha\Delta^2}{L}-bc
=
\frac{\alpha^2-\alpha\Delta^2-bcL}{L}.
\]
Since \(s=2a\alpha/L\),
\[
\frac{\Phi(P)}s
=
\frac{\alpha^2-\alpha\Delta^2-bcL}{2a\alpha}.
\]
But
\[
\alpha\Delta^2+bcL
=
(a^2-bc)\Delta^2+bc(4a^2+\Delta^2)
=
a^2(\Delta^2+4bc)
=
a^2(b+c)^2.
\]
Thus
\[
\frac{\Phi(P)}s
=
\frac{\alpha^2-a^2(b+c)^2}{2a\alpha}
=
\frac{\Phi(O)}{O_y}.
\]
So \(P\) lies on the circle through \(B,O,C\).

Finally, if \(\alpha=a^2-bc=0\), then
\[
O=\left(\frac{c-b}{2},0\right)
\]
lies on \(BC\), and Step 8 gives
\[
P=(0,0).
\]
Thus \(P\) lies on the line \(BC\), the degenerate limiting circle through \(B,O,C\). If “circumcircle of triangle \(BOC\)” is taken literally as a genuine circle, this right-angle case is excluded by the non-collinearity required for \(\triangle BOC\).
