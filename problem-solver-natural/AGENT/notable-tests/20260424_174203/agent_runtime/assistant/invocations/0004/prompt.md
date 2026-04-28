# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
The following proof step was proved:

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

If this step establishes a reusable proposition (lemma, claim, or intermediate result) that later steps could cite, respond with exactly two lines:
ID: <short_identifier>
STATEMENT: <precise mathematical statement>

If nothing reusable was proved, respond with: NONE
