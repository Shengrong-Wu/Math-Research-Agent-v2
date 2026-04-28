# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
The following proof step was proved:

Proof of Step 2.

Fix once and for all a constant \(K>4\). For each large \(x\), let \(L=\log_* x\). Choose an initial scale \(B_0=B_0(x)\ge 2\) with \(B_0\to\infty\) and \(\log_* B_0=o(L)\), and define

\[
B_{j+1}=\exp(\exp(KB_j\log B_j)).
\]

Let \(J\) be the largest \(j\) such that

\[
K B_j\log B_j\le \frac12\log\log x.
\]

By the certified scale-depth bound, for some absolute \(c>0\),

\[
J\ge c\log_* x-o(\log_* x).
\]

By the certified uniform prime-successor covering lemma, outside an exceptional set \(E_{\mathrm{low}}(x)\subseteq \{1,\dots,\lfloor x\rfloor\}\) with

\[
|E_{\mathrm{low}}(x)|=o(x),
\]

the following holds: for every \(j<J\) and every prime \(p\le B_j\), there is a prime divisor \(q\mid n\) such that

\[
q\le B_{j+1}, \qquad q\equiv 1 \pmod p.
\]

Now fix \(n\notin E_{\mathrm{low}}(x)\). Start with the seed prime \(2\le B_0\). Applying the covering property at \(j=0\) to \(p=2\), we get a prime \(p_1\mid n\) with \(p_1\le B_1\). Then apply the covering property at \(j=1\) to \(p_1\), obtaining \(p_2\mid n\) with

\[
p_2\le B_2,\qquad p_2\equiv 1\pmod {p_1}.
\]

Continuing inductively, for \(1\le i<J\), since \(p_i\le B_i\), the covering property gives a prime \(p_{i+1}\mid n\) such that

\[
p_{i+1}\le B_{i+1},\qquad p_{i+1}\equiv 1\pmod {p_i}.
\]

Also \(p_{i+1}\equiv 1\pmod {p_i}\) implies \(p_{i+1}>p_i\), since \(p_{i+1}=1+m p_i\) with \(m\ge 1\). Hence

\[
p_1<p_2<\cdots <p_J
\]

is an admissible prime chain of divisors of \(n\). Therefore

\[
h(n)\ge J\ge c\log_* x-o(\log_* x)
\]

for all \(n\le x\) outside \(o(x)\) exceptions.

Finally, every admissible prime chain is also an admissible divisor chain, because primes dividing \(n\) are divisors of \(n\). Thus \(H(n)\ge h(n)\). Since the error term is \(o(\log_* x)\), for sufficiently large \(x\),

\[
h(n)\ge \frac c2\log_* x,
\]

and therefore

\[
H(n)\ge h(n)\ge \frac c2\log_* x
\]

outside \(o(x)\) exceptional integers \(n\le x\). This proves the lower certificate.

If this step establishes a reusable proposition (lemma, claim, or intermediate result) that later steps could cite, respond with exactly two lines:
ID: <short_identifier>
STATEMENT: <precise mathematical statement>

If nothing reusable was proved, respond with: NONE
