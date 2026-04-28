# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
The following proof step was proved:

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

If this step establishes a reusable proposition (lemma, claim, or intermediate result) that later steps could cite, respond with exactly two lines:
ID: <short_identifier>
STATEMENT: <precise mathematical statement>

If nothing reusable was proved, respond with: NONE
