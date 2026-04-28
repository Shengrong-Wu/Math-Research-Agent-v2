# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
The following proof step was proved:

Step 3 follows directly from the recorded upper certificate `ae_divisor_chain_logstar_bound`.

Let \(L(x)=\log_* x\). The certified upper bound says: for a fixed numerical choice of the auxiliary parameter, say \(\alpha=1/2\), there is an exceptional set \(E_0(x)\subseteq\{1,\dots,\lfloor x\rfloor\}\) with

\[
|E_0(x)|=o(x),
\]

such that for every \(n\notin E_0(x)\), every divisor chain

\[
d_1<\cdots<d_u,\qquad d_i\mid n,\qquad d_{i+1}\equiv 1\pmod{d_i}
\]

has length

\[
u\le 2\log_* x+o(\log_* x).
\]

Equivalently, there is a function \(\varepsilon(x)\to 0\) such that outside \(E_0(x)\),

\[
u\le (2+\varepsilon(x))L(x).
\]

For all sufficiently large \(x\), \(|\varepsilon(x)|\le 1\), hence outside \(E_0(x)\),

\[
u\le 3L(x).
\]

Thus, taking the absolute constant

\[
C=3,
\]

we have shown that, outside \(o(x)\) integers \(n\le x\), every admissible divisor chain has length at most

\[
C\log_* x.
\]

It remains only to justify the stated equivalence with \(H(n)\). For each fixed \(n\), there are only finitely many divisors of \(n\), hence only finitely many admissible divisor chains. By definition, \(H(n)\) is the maximum possible length \(u\) of such a chain. Therefore:

- if every admissible divisor chain has length \(u\le C\log_*x\), then in particular the maximal one has length \(H(n)\le C\log_*x\);
- conversely, if \(H(n)\le C\log_*x\), then every admissible chain has length \(u\le H(n)\le C\log_*x\).

Hence the upper certificate is precisely:

\[
H(n)\le C\log_*x
\]

for all but \(o(x)\) integers \(n\le x\). This proves Step 3.

If this step establishes a reusable proposition (lemma, claim, or intermediate result) that later steps could cite, respond with exactly two lines:
ID: <short_identifier>
STATEMENT: <precise mathematical statement>

If nothing reusable was proved, respond with: NONE
