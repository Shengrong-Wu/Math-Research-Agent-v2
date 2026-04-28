# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
The following proof step was proved:

**Step 4 Proof**

Let \(\mathbb P_x\) denote probability for a uniformly chosen integer \(n\le x\). Fix \(j<J\) and a prime \(p\le B_j\), and put
\[
Y=B_{j+1},\qquad 
\mathcal Q_{j,p}=\{q\le Y:q\text{ prime},\ q\equiv 1\pmod p\}.
\]
We must bound
\[
\mathbb P_x(q\nmid n\text{ for every }q\in\mathcal Q_{j,p}).
\]

By Step 3,
\[
A_{j,p}:=\sum_{q\in\mathcal Q_{j,p}}\frac1q
\ge \frac K3\log B_j.
\]

We use a standard Brun upper-bound argument. For completeness, here is the required form. If \(\mathcal Q\) is any finite set of primes \(\le Y\), and
\[
A=\sum_{q\in\mathcal Q}\frac1q\ge 1,
\]
then, with \(k=\lceil 2A\rceil\),
\[
\#\{n\le x:q\nmid n\ \forall q\in\mathcal Q\}
\le 2xe^{-A}+O\bigl((2k+1)Y^{2k}\bigr).
\]
Indeed, if \(r(n)=\#\{q\in\mathcal Q:q\mid n\}\), then Bonferroni gives
\[
1_{r(n)=0}\le \sum_{m=0}^{2k}(-1)^m\binom{r(n)}m.
\]
Summing over \(n\le x\),
\[
S\le \sum_{m=0}^{2k}(-1)^m
\sum_{\substack{q_1<\cdots<q_m\\ q_i\in\mathcal Q}}
\left\lfloor \frac{x}{q_1\cdots q_m}\right\rfloor .
\]
Replacing floors by \(x/(q_1\cdots q_m)+O(1)\), the total error is
\[
O\left(\sum_{m\le 2k}\binom{|\mathcal Q|}{m}\right)
=O((2k+1)Y^{2k}).
\]
The main term is the even truncated expansion of \(\prod_{q\in\mathcal Q}(1-1/q)\). If \(E_m\) is the \(m\)-th elementary symmetric sum of the numbers \(1/q\), then
\[
\sum_{m=0}^{2k}(-1)^mE_m
\le \prod_{q\in\mathcal Q}\left(1-\frac1q\right)
+\sum_{m\ge 2k+1}E_m.
\]
Since \(\prod(1-1/q)\le e^{-A}\) and \(E_m\le A^m/m!\), while \(2k+1\ge 4A\), the tail is \(\le e^{-A}\) for large \(A\). Hence the displayed sieve bound follows.

Apply this with \(\mathcal Q=\mathcal Q_{j,p}\). Since \(j<J\),
\[
\log Y=\exp(KB_j\log B_j)\le (\log x)^{1/2}.
\]
Also
\[
A_{j,p}\le \sum_{q\le Y}\frac1q\le \log\log Y+O(1)
=KB_j\log B_j+O(1)
\le \tfrac12\log\log x+O(1).
\]
Thus \(k\ll \log\log x\), uniformly in \(j,p\), and
\[
(2k+1)Y^{2k}
\le \exp\{o(\log x)\}.
\]
Therefore
\[
\frac{(2k+1)Y^{2k}}x=o(B_j^{-K/4}),
\]
uniformly, because \(K B_j\log B_j\le \tfrac12\log\log x\) implies \(\log B_j\ll\log\log\log x\).

Hence
\[
\mathbb P_x(q\nmid n\ \forall q\in\mathcal Q_{j,p})
\le 2e^{-A_{j,p}}+o(B_j^{-K/4}).
\]
Using Step 3 again,
\[
2e^{-A_{j,p}}
\le 2B_j^{-K/3}
\le \frac12 B_j^{-K/4}
\]
for all sufficiently large \(x\), since \(B_j\ge B_0\to\infty\). Therefore
\[
\mathbb P_x(q\nmid n\ \forall q\in\mathcal Q_{j,p})
\le B_j^{-K/4}.
\]

Now take the union bound over all \(j<J\) and all primes \(p\le B_j\). The exceptional probability is at most
\[
\sum_{j<J}\sum_{\substack{p\le B_j\\ p\text{ prime}}}B_j^{-K/4}
\le \sum_{j<J} B_j^{1-K/4}.
\]
Choose \(K>4\), so \(\eta=K/4-1>0\). Since \(B_{j+1}=\exp(\exp(KB_j\log B_j))\), for large \(x\) the sequence \(B_j\) grows so fast that
\[
\sum_{j<J}B_j^{-\eta}\le 2B_0^{-\eta}=o(1).
\]
Thus the probability that any pair \((j,p)\) fails is \(o(1)\).

Consequently, for all but \(o(x)\) integers \(n\le x\), for every \(j<J\) and every prime \(p\le B_j\), there exists a prime
\[
q\mid n,\qquad q\le B_{j+1},\qquad q\equiv 1\pmod p.
\]
This proves the uniform prime-successor covering lemma.

If this step establishes a reusable proposition (lemma, claim, or intermediate result) that later steps could cite, respond with exactly two lines:
ID: <short_identifier>
STATEMENT: <precise mathematical statement>

If nothing reusable was proved, respond with: NONE
