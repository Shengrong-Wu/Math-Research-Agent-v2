# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
The following proof step was proved:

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

If this step establishes a reusable proposition (lemma, claim, or intermediate result) that later steps could cite, respond with exactly two lines:
ID: <short_identifier>
STATEMENT: <precise mathematical statement>

If nothing reusable was proved, respond with: NONE
