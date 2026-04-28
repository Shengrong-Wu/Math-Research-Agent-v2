# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
The following proof step was proved:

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

If this step establishes a reusable proposition (lemma, claim, or intermediate result) that later steps could cite, respond with exactly two lines:
ID: <short_identifier>
STATEMENT: <precise mathematical statement>

If nothing reusable was proved, respond with: NONE
