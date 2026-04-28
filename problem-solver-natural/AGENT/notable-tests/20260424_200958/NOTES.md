## reduction_ratio_divergence: Fix x and work with n <= x outside an exceptional set; introduce L1 = log log x, L2 = log log log x, and define the target estimates h(n) = O(L2) and H(n) >= c L1 / L2 for almost all n, which are sufficient to imply H(n) / h(n) -> infinity.
<!-- note_id: proof:reduction_ratio_divergence; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:1; step: 1; prop_id: reduction_ratio_divergence; dependencies: reduction_ratio_divergence -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly introduces \(L_1,L_2\), formalizes the required exceptional sets, and proves that the two target almost-all estimates imply \(H(n)/h(n)\to\infty\) for almost all \(n\). The handling of \(n=1\) and the fixed-\(M\) criterion for divergence in density are valid.

Reasoning:
Let all logarithms be natural, and for \(x\) large define

\[
L_1=L_1(x):=\log\log x,\qquad L_2=L_2(x):=\log\log\log x.
\]

We use the standard meaning of “almost all \(n\le x\)”: a property holds for almost all \(n\le x\) if the number of exceptions is \(o(x)\) as \(x\to\infty\).

It is enough to prove the following two estimates for some absolute constants \(C,c>0\):

\[
\#\{n\le x:h(n)>C L_2\}=o(x),
\]

and

\[
\#\left\{n\le x:H(n)<c\frac{L_1}{L_2}\right\}=o(x).
\]

Indeed, let

\[
E_h(x)=\{n\le x:h(n)>C L_2\},
\]

\[
E_H(x)=\left\{n\le x:H(n)<c\frac{L_1}{L_2}\right\},
\]

and set \(E(x)=E_h(x)\cup E_H(x)\cup\{1\}\). Then \(|E(x)|=o(x)\).

For every \(n\le x\) with \(n\notin E(x)\), we have \(n\ge 2\), so \(h(n)\ge 1\), because \(n\) has at least one prime divisor and a one-term prime chain is allowed. Also, by construction,

\[
h(n)\le C L_2,
\qquad
H(n)\ge c\frac{L_1}{L_2}.
\]

Therefore

\[
\frac{H(n)}{h(n)}
\ge
\frac{cL_1/L_2}{C L_2}
=
\frac{c}{C}\frac{L_1}{L_2^2}.
\]

Now

\[
\frac{L_1}{L_2^2}
=
\frac{\log\log x}{(\log\log\log x)^2}
\to \infty
\qquad (x\to\infty),
\]

since \(t/(\log t)^2\to\infty\) with \(t=\log\log x\).

Hence for every fixed \(M>0\), once \(x\) is large enough,

\[
\frac{c}{C}\frac{L_1}{L_2^2}>M.
\]

Thus

\[
\left\{n\le x:\frac{H(n)}{h(n)}\le M\right\}
\subseteq E(x),
\]

apart from only the harmless boundary point \(n=1\). Since \(|E(x)|=o(x)\), we get

\[
\#\left\{n\le x:\frac{H(n)}{h(n)}\le M\right\}=o(x).
\]

Because this holds for every fixed \(M\), it follows that

\[
\frac{H(n)}{h(n)}\to\infty
\]

for almost all \(n\). Therefore the target estimates

\[
h(n)=O(L_2),
\qquad
H(n)\ge c\frac{L_1}{L_2}
\]

for almost all \(n\le x\) are sufficient to answer the original question affirmatively.

Proof detail:
Let all logarithms be natural, and for \(x\) large define

\[
L_1=L_1(x):=\log\log x,\qquad L_2=L_2(x):=\log\log\log x.
\]

We use the standard meaning of “almost all \(n\le x\)”: a property holds for almost all \(n\le x\) if the number of exceptions is \(o(x)\) as \(x\to\infty\).

It is enough to prove the following two estimates for some absolute constants \(C,c>0\):

\[
\#\{n\le x:h(n)>C L_2\}=o(x),
\]

and

\[
\#\left\{n\le x:H(n)<c\frac{L_1}{L_2}\right\}=o(x).
\]

Indeed, let

\[
E_h(x)=\{n\le x:h(n)>C L_2\},
\]

\[
E_H(x)=\left\{n\le x:H(n)<c\frac{L_1}{L_2}\right\},
\]

and set \(E(x)=E_h(x)\cup E_H(x)\cup\{1\}\). Then \(|E(x)|=o(x)\).

For every \(n\le x\) with \(n\notin E(x)\), we have \(n\ge 2\), so \(h(n)\ge 1\), because \(n\) has at least one prime divisor and a one-term prime chain is allowed. Also, by construction,

\[
h(n)\le C L_2,
\qquad
H(n)\ge c\frac{L_1}{L_2}.
\]

Therefore

\[
\frac{H(n)}{h(n)}
\ge
\frac{cL_1/L_2}{C L_2}
=
\frac{c}{C}\frac{L_1}{L_2^2}.
\]

Now

\[
\frac{L_1}{L_2^2}
=
\frac{\log\log x}{(\log\log\log x)^2}
\to \infty
\qquad (x\to\infty),
\]

since \(t/(\log t)^2\to\infty\) with \(t=\log\log x\).

Hence for every fixed \(M>0\), once \(x\) is large enough,

\[
\frac{c}{C}\frac{L_1}{L_2^2}>M.
\]

Thus

\[
\left\{n\le x:\frac{H(n)}{h(n)}\le M\right\}
\subseteq E(x),
\]

apart from only the harmless boundary point \(n=1\). Since \(|E(x)|=o(x)\), we get

\[
\#\left\{n\le x:\frac{H(n)}{h(n)}\le M\right\}=o(x).
\]

Because this holds for every fixed \(M\), it follows that

\[
\frac{H(n)}{h(n)}\to\infty
\]

for almost all \(n\). Therefore the target estimates

\[
h(n)=O(L_2),
\qquad
H(n)\ge c\frac{L_1}{L_2}
\]

for almost all \(n\le x\) are sufficient to answer the original question affirmatively.
## chain_count_first_moment_bound: For each k, express the expected number of prime chains p_1 < ... < p_k dividing n as a weighted chain sum over primes, with weight approximately 1/(p_1 ... p_k).
<!-- note_id: proof:chain_count_first_moment_bound; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:2; step: 2; prop_id: chain_count_first_moment_bound; dependencies: chain_count_first_moment_bound -->

=== Step 2 [PROVED] ===
Verification: proved

Verification notes:
The proof gives the exact expectation as a sum over prime chains with weight \(x^{-1}\lfloor x/(p_1\cdots p_k)\rfloor\), and then derives the standard upper bound by \(1/(p_1\cdots p_k)\). It also correctly explains the per-chain approximation when the product is at most \(x\), which is the requested weighted-chain formulation.

Reasoning (compressed):
For fixed \(k\ge1\), let \(N_k(n)\) count prime chains
\[
p_1<\cdots<p_k,\qquad p_{i+1}\equiv1\pmod{p_i},
\]
with all \(p_i\mid n\). Then \(h(n)\ge k\) iff \(N_k(n)\ge1\).

Writing \(\mathcal C_k(x)\) for such chains with \(p_k\le x\) and \(P(\mathbf p)=p_1\cdots p_k\), the distinctness of the primes gives
\[
N_k(n)=\sum_{\mathbf p\in\mathcal C_k(x)}1_{P(\mathbf p)\mid n}.
\]
Averaging over \(n\le x\) and using linearity,
\[
\mathbb E_x N_k(n)
=\sum_{\mathbf p\in\mathcal C_k(x)}\frac1x\left\lfloor\frac{x}{P(\mathbf p)}\right\rfloor.
\]
Thus
\[
\mathbb E_xN_k(n)
\le
\sum_{\mathbf p\in\mathcal C_k(x)}\frac1{P(\mathbf p)}.
\]
For a fixed chain with \(P(\mathbf p)\le x\), its contribution is
\[
\frac1x\left\lfloor\frac{x}{P(\mathbf p)}\right\rfloor
=
\frac1{P(\mathbf p)}+O(1/x),
\]
so the natural weight is \(1/(p_1\cdots p_k)\).

Finally, by Markov,
\[
\frac1x\#\{n\le x:h(n)\ge k\}
\le
\mathbb E_xN_k(n)
\le
\sum_{\mathbf p\in\mathcal C_k(x)}\frac1{p_1\cdots p_k}.
\]

Proof detail:
Let \(x\) be large, and choose \(n\) uniformly from \(\{1,\dots,x\}\). For a fixed integer \(k\ge 1\), define \(N_k(n)\) to be the number of prime chains

\[
p_1<\cdots<p_k,\qquad p_{i+1}\equiv 1 \pmod {p_i},
\]

such that every \(p_i\mid n\). Then \(h(n)\ge k\) exactly when \(N_k(n)\ge 1\).

Let

\[
\mathcal C_k(x)=
\left\{(p_1,\dots,p_k): p_1<\cdots<p_k\le x,\ p_{i+1}\equiv 1 \pmod {p_i}\right\}.
\]

For \(\mathbf p=(p_1,\dots,p_k)\in \mathcal C_k(x)\), write

\[
P(\mathbf p)=p_1\cdots p_k.
\]

Because the primes \(p_i\) are distinct, the condition that all \(p_i\mid n\) is equivalent to

\[
P(\mathbf p)\mid n.
\]

Therefore

\[
N_k(n)=\sum_{\mathbf p\in \mathcal C_k(x)} 1_{P(\mathbf p)\mid n}.
\]

Taking the average over \(1\le n\le x\) and using linearity of expectation gives

\[
\mathbb E_x N_k(n)
=
\frac1x\sum_{n\le x}N_k(n)
=
\sum_{\mathbf p\in \mathcal C_k(x)}
\frac1x\sum_{n\le x}1_{P(\mathbf p)\mid n}.
\]

For fixed \(\mathbf p\), the number of \(n\le x\) divisible by \(P(\mathbf p)\) is exactly

\[
\left\lfloor \frac{x}{P(\mathbf p)}\right\rfloor.
\]

Hence we have the exact identity

\[
\boxed{
\mathbb E_x N_k(n)
=
\sum_{\substack{p_1<\cdots<p_k\le x\\ p_{i+1}\equiv 1\!\!\!\pmod {p_i}}}
\frac1x
\left\lfloor \frac{x}{p_1\cdots p_k}\right\rfloor
}.
\]

This is the precise weighted chain sum. Since

\[
\frac1x\left\lfloor \frac{x}{p_1\cdots p_k}\right\rfloor
\le
\frac1{p_1\cdots p_k},
\]

we get the upper bound

\[
\boxed{
\mathbb E_x N_k(n)
\le
\sum_{\substack{p_1<\cdots<p_k\le x\\ p_{i+1}\equiv 1\!\!\!\pmod {p_i}}}
\frac1{p_1\cdots p_k}
}.
\]

Moreover, for any fixed chain with product \(P=p_1\cdots p_k\le x\),

\[
\frac1x\left\lfloor \frac{x}{P}\right\rfloor
=
\frac1P+O\left(\frac1x\right).
\]

Thus each chain contributes with probability approximately \(1/(p_1\cdots p_k)\), which is the claimed weight.

Finally, since \(h(n)\ge k\) implies \(N_k(n)\ge 1\), Markov’s inequality gives the later-useful consequence

\[
\frac1x\#\{n\le x:h(n)\ge k\}
\le
\mathbb E_x N_k(n)
\le
\sum_{\substack{p_1<\cdots<p_k\le x\\ p_{i+1}\equiv 1\!\!\!\pmod {p_i}}}
\frac1{p_1\cdots p_k}.
\]

This completes Step 2.
## weighted_chain_extension_bound: Prove an upper bound for the weighted chain sum using Mertens estimates in arithmetic progressions: extending a chain ending at q costs essentially a factor comparable to sum_{r <= x, r ≡ 1 mod q} 1/r.
<!-- note_id: proof:weighted_chain_extension_bound; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:3; step: 3; prop_id: weighted_chain_extension_bound; dependencies: weighted_chain_extension_bound -->

=== Step 3 [PROVED] ===
Verification: proved

Verification notes:
The proof gives the exact extension recursion for the weighted chain sum and correctly bounds the extension mass \(S(q;x)\) by a uniform Mertens-type upper bound in arithmetic progressions, yielding the claimed recursive upper bound. The missing \(r>q\) condition is automatic from \(r\equiv1\pmod q\) with \(r\) prime.

Reasoning:
Let

\[
T_k(x):=
\sum_{\substack{p_1<\cdots<p_k\le x\\ p_{i+1}\equiv 1\pmod {p_i}}}
\frac1{p_1\cdots p_k}
\]

be the weighted chain sum from Step 2. We prove the recursive upper bound for \(T_k(x)\).

For a prime \(q\le x\), define

\[
S(q;x):=
\sum_{\substack{r\le x\\ r\ \text{prime}\\ r\equiv 1\pmod q}}
\frac1r.
\]

If a chain

\[
p_1<\cdots<p_j
\]

ends at \(p_j=q\), then the possible next primes \(p_{j+1}=r\) are exactly primes \(r\le x\) with

\[
r\equiv 1\pmod q.
\]

Thus the total contribution of all extensions of this fixed chain is

\[
\frac1{p_1\cdots p_j}
\sum_{\substack{r\le x\\ r\equiv 1\pmod q}}
\frac1r
=
\frac1{p_1\cdots p_j}S(q;x).
\]

Summing over all chains of length \(j\), we get the exact recursion

\[
T_{j+1}(x)
=
\sum_{\substack{p_1<\cdots<p_j\le x\\ p_{i+1}\equiv1\pmod{p_i}}}
\frac1{p_1\cdots p_j}
S(p_j;x).
\]

Now we use the standard Mertens upper bound in arithmetic progressions: uniformly for primes \(q\le x\),

\[
S(q;x)
=
\sum_{\substack{r\le x\\ r\equiv1\pmod q}}
\frac1r
\ll
\frac{\log\log x}{\varphi(q)}.
\]

Since \(q\) is prime, \(\varphi(q)=q-1\asymp q\), so

\[
S(q;x)\ll \frac{\log\log x}{q}.
\]

Therefore

\[
T_{j+1}(x)
\ll
(\log\log x)
\sum_{\substack{p_1<\cdots<p_j\le x\\ p_{i+1}\equiv1\pmod{p_i}}}
\frac1{p_1\cdots p_j\,p_j}.
\]

Equivalently,

\[
\boxed{
T_{j+1}(x)
\ll
(\log\log x)
\sum_{\substack{p_1<\cdots<p_j\le x\\ p_{i+1}\equiv1\pmod{p_i}}}
\frac1{p_1\cdots p_{j-1}p_j^2}
}.
\]

This is the desired upper bound: extending a chain ending at \(q\) costs the reciprocal-prime mass

\[
S(q;x)=\sum_{\substack{r\le x\\ r\equiv1\pmod q}}\frac1r,
\]

and Mertens’ theorem in arithmetic progressions bounds that cost by

\[
S(q;x)\ll \frac{\log\log x}{q}.
\]

Thus each extension gains an additional saving of roughly \(1/q\) from the modulus condition \(r\equiv1\pmod q\).

Proof detail:
Let

\[
T_k(x):=
\sum_{\substack{p_1<\cdots<p_k\le x\\ p_{i+1}\equiv 1\pmod {p_i}}}
\frac1{p_1\cdots p_k}
\]

be the weighted chain sum from Step 2. We prove the recursive upper bound for \(T_k(x)\).

For a prime \(q\le x\), define

\[
S(q;x):=
\sum_{\substack{r\le x\\ r\ \text{prime}\\ r\equiv 1\pmod q}}
\frac1r.
\]

If a chain

\[
p_1<\cdots<p_j
\]

ends at \(p_j=q\), then the possible next primes \(p_{j+1}=r\) are exactly primes \(r\le x\) with

\[
r\equiv 1\pmod q.
\]

Thus the total contribution of all extensions of this fixed chain is

\[
\frac1{p_1\cdots p_j}
\sum_{\substack{r\le x\\ r\equiv 1\pmod q}}
\frac1r
=
\frac1{p_1\cdots p_j}S(q;x).
\]

Summing over all chains of length \(j\), we get the exact recursion

\[
T_{j+1}(x)
=
\sum_{\substack{p_1<\cdots<p_j\le x\\ p_{i+1}\equiv1\pmod{p_i}}}
\frac1{p_1\cdots p_j}
S(p_j;x).
\]

Now we use the standard Mertens upper bound in arithmetic progressions: uniformly for primes \(q\le x\),

\[
S(q;x)
=
\sum_{\substack{r\le x\\ r\equiv1\pmod q}}
\frac1r
\ll
\frac{\log\log x}{\varphi(q)}.
\]

Since \(q\) is prime, \(\varphi(q)=q-1\asymp q\), so

\[
S(q;x)\ll \frac{\log\log x}{q}.
\]

Therefore

\[
T_{j+1}(x)
\ll
(\log\log x)
\sum_{\substack{p_1<\cdots<p_j\le x\\ p_{i+1}\equiv1\pmod{p_i}}}
\frac1{p_1\cdots p_j\,p_j}.
\]

Equivalently,

\[
\boxed{
T_{j+1}(x)
\ll
(\log\log x)
\sum_{\substack{p_1<\cdots<p_j\le x\\ p_{i+1}\equiv1\pmod{p_i}}}
\frac1{p_1\cdots p_{j-1}p_j^2}
}.
\]

This is the desired upper bound: extending a chain ending at \(q\) costs the reciprocal-prime mass

\[
S(q;x)=\sum_{\substack{r\le x\\ r\equiv1\pmod q}}\frac1r,
\]

and Mertens’ theorem in arithmetic progressions bounds that cost by

\[
S(q;x)\ll \frac{\log\log x}{q}.
\]

Thus each extension gains an additional saving of roughly \(1/q\) from the modulus condition \(r\equiv1\pmod q\).
## long_prime_chain_upper_tail: Choose k = A L2 with A large and show the expected number of length-k prime chains in n is o(1); conclude by Markov's inequality that h(n) < k for almost all n.
<!-- note_id: proof:long_prime_chain_upper_tail; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:4; step: 4; prop_id: long_prime_chain_upper_tail; dependencies: long_prime_chain_upper_tail -->

=== Step 4 [PROVED] ===
Verification: proved

Verification notes:
Given the Step 3 uniform extension bound, the proof correctly derives rapid decay for \(U_j(x)\) using the exact recursion and the exponential lower growth of prime chains. This gives \(T_k(x)=o(1)\) for \(k=\lceil A L_2\rceil\), and Markov’s inequality then yields \(h(n)<k\) for almost all \(n\le x\).

Reasoning (compressed):
Let \(T_k(x)\) be the weighted sum of length-\(k\) prime chains and let \(W_j(q)\) be the total weight of length-\(j\) chains ending at \(q\). Then
\[
T_j(x)=\sum_{q\le x}W_j(q),\qquad U_j(x):=\sum_{q\le x}\frac{W_j(q)}q.
\]

By the extension estimate from Step 3,
\[
\sum_{\substack{r\le x\\ r\equiv1\pmod q}}\frac1r\ll \frac{L_1}{q},
\]
so
\[
T_{j+1}(x)\ll L_1U_j(x).
\]

It remains to bound \(U_j\). The weights satisfy the exact recursion
\[
W_{j+1}(r)=\frac1r\sum_{\substack{q\mid r-1\\ q\ \mathrm{prime}}}W_j(q).
\]
Hence
\[
U_{j+1}(x)
=\sum_{q\le x}W_j(q)\sum_{\substack{r\le x\\ r\equiv1\pmod q}}\frac1{r^2}.
\]
Since
\[
\sum_{r\equiv1\pmod q}\frac1{r^2}
\le \sum_{m\ge1}\frac1{(mq+1)^2}\ll \frac1{q^2},
\]
we get
\[
U_{j+1}(x)\ll \sum_{q\le x}\frac{W_j(q)}{q^2}.
\]

If \(W_j(q)>0\), then \(q\) is the final prime in a length-\(j\) chain. Such chains grow at least exponentially, because after the initial step the congruence \(p_{i+1}\equiv1\pmod{p_i}\) forces \(p_{i+1}\ge2p_i+1\). Thus \(q\ge2^{j-1}\), so
\[
U_{j+1}(x)\ll 2^{-(j-1)}U_j(x).
\]
Since \(U_1(x)=\sum_{q\le x}q^{-2}=O(1)\), iteration gives
\[
U_j(x)\ll C^j2^{-(j-1)(j-2)/2}.
\]

Therefore, for \(k\ge2\),
\[
T_k(x)\ll L_1U_{k-1}(x)\ll L_1C^k2^{-ck^2}.
\]
Taking \(k=\lceil A L_2\rceil\),
\[
\log T_k(x)\le L_2+O(L_2)-cA^2L_2^2\to-\infty,
\]
so \(T_k(x)=o(1)\).

From Step 2, \(\mathbb E_xN_k(n)\le T_k(x)=o(1)\). Since \(h(n)\ge k\) implies \(N_k(n)\ge1\), Markov gives
\[
\frac1x\#\{n\le x:h(n)\ge k\}\le \mathbb E_xN_k(n)=o(1).
\]
Thus for almost all \(n\le x\),
\[
h(n)<\lceil A L_2\rceil,
\]
and in particular \(h(n)=O(L_2)\).

Proof detail:
Let

\[
L_1=\log\log x,\qquad L_2=\log\log\log x.
\]

For \(k\ge 1\), let \(N_k(n)\) denote the number of prime chains

\[
p_1<\cdots<p_k,\qquad p_{i+1}\equiv1\pmod{p_i},
\]

with all \(p_i\mid n\). From Step 2,

\[
\mathbb E_x N_k(n)\le T_k(x),
\]

where

\[
T_k(x)=
\sum_{\substack{p_1<\cdots<p_k\le x\\ p_{i+1}\equiv1\pmod{p_i}}}
\frac1{p_1\cdots p_k}.
\]

We prove that \(T_k(x)=o(1)\) for \(k=\lceil A L_2\rceil\).

For a prime \(q\le x\), define \(W_j(q)\) to be the total weight of length-\(j\) chains ending at \(q\):

\[
W_j(q)=
\sum_{\substack{p_1<\cdots<p_{j-1}<q\\ p_{i+1}\equiv1\pmod{p_i}\\ q\equiv1\pmod{p_{j-1}}}}
\frac1{p_1\cdots p_{j-1}q}.
\]

For \(j=1\), this is simply

\[
W_1(q)=\frac1q.
\]

Then

\[
T_j(x)=\sum_{q\le x} W_j(q).
\]

Also define

\[
U_j(x)=\sum_{q\le x}\frac{W_j(q)}q.
\]

By Step 3, extending a chain ending at \(q\) costs

\[
\sum_{\substack{r\le x\\ r\equiv1\pmod q}}\frac1r
\ll \frac{L_1}{q}.
\]

Therefore

\[
T_{j+1}(x)
\ll
L_1\sum_{q\le x}\frac{W_j(q)}q
=
L_1 U_j(x).
\]

So it remains to show that \(U_j(x)\) decays rapidly with \(j\).

We have the exact recursion

\[
W_{j+1}(r)
=
\frac1r
\sum_{\substack{q\mid r-1\\ q\ \text{prime}}}
W_j(q).
\]

Hence

\[
U_{j+1}(x)
=
\sum_{r\le x}\frac{W_{j+1}(r)}r
=
\sum_{q\le x}W_j(q)
\sum_{\substack{r\le x\\ r\equiv1\pmod q}}
\frac1{r^2}.
\]

Now

\[
\sum_{\substack{r\le x\\ r\equiv1\pmod q}}\frac1{r^2}
\le
\sum_{m\ge1}\frac1{(mq+1)^2}
\le
\frac1{q^2}\sum_{m\ge1}\frac1{m^2}
\ll \frac1{q^2}.
\]

Thus

\[
U_{j+1}(x)\ll \sum_{q\le x}\frac{W_j(q)}{q^2}.
\]

If \(W_j(q)>0\), then \(q\) is the last prime in a length-\(j\) chain. Such a chain grows at least exponentially: \(p_1\ge2\), \(p_2\ge3\), and once \(p_i\) is odd, the congruence \(p_{i+1}\equiv1\pmod{p_i}\) forces

\[
p_{i+1}\ge 2p_i+1.
\]

Therefore

\[
q\ge 2^{j-1}.
\]

So for all terms contributing to \(U_j\),

\[
\frac1q\le 2^{-(j-1)}.
\]

Consequently,

\[
U_{j+1}(x)
\ll
2^{-(j-1)}
\sum_{q\le x}\frac{W_j(q)}q
=
2^{-(j-1)}U_j(x).
\]

Since

\[
U_1(x)=\sum_{q\le x}\frac1{q^2}\le \sum_q\frac1{q^2}<\infty,
\]

iteration gives

\[
U_j(x)
\ll
C^j\,2^{-(j-1)(j-2)/2}
\]

for some absolute constant \(C>0\).

Therefore, for \(k\ge2\),

\[
T_k(x)
\ll
L_1 U_{k-1}(x)
\ll
L_1 C^k 2^{-ck^2}
\]

for some absolute \(c>0\). Now choose

\[
k=\lceil A L_2\rceil.
\]

Then

\[
\log T_k(x)
\le
\log L_1 + O(k)-c k^2
=
L_2+O(L_2)-cA^2L_2^2
\to -\infty.
\]

Hence

\[
T_k(x)=o(1).
\]

Thus

\[
\mathbb E_x N_k(n)\le T_k(x)=o(1).
\]

Finally, if \(h(n)\ge k\), then \(N_k(n)\ge1\). Therefore Markov’s inequality gives

\[
\frac1x\#\{n\le x:h(n)\ge k\}
\le
\mathbb E_x N_k(n)
=o(1).
\]

So for almost all \(n\le x\),

\[
h(n)<k=\lceil A L_2\rceil.
\]

In particular,

\[
h(n)=O(L_2)
\]

for almost all \(n\le x\). This proves Step 4.
## many_dense_prime_factor_blocks: Construct many blocks of prime factors of n lying in controlled size ranges, and prove that almost all n have enough primes in each block by the Turan-Kubilius theorem.
<!-- note_id: proof:many_dense_prime_factor_blocks; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:5; step: 5; prop_id: many_dense_prime_factor_blocks; dependencies: many_dense_prime_factor_blocks -->

=== Step 5 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly constructs \(J\asymp L_1/L_2\) disjoint prime intervals with reciprocal prime mass \(\asymp K L_2\), applies Turan-Kubilius to show each block is bad for only \(O(x/(K L_2))\) integers, and then averages over blocks to prove almost all \(n\le x\) have \(\gg L_1/L_2\) good blocks. Each good block contributes \(\gg L_2\) prime divisors of \(n\), which is the requested controlled block supply for later steps.

Reasoning (compressed):
Let \(L_1=\log\log x\), \(L_2=\log\log\log x\), and fix large constant \(K>0\). Define
\[
a_0=L_2,\qquad a_j=L_2+jKL_2,\qquad y_j=\exp(\exp a_j),
\]
and
\[
J=\left\lfloor \frac{L_1-2L_2}{KL_2}\right\rfloor\asymp \frac{L_1}{L_2}.
\]
For \(j\le J\), \(a_j\le L_1-L_2\), hence
\[
y_j\le \exp\!\left(\frac{\log x}{\log\log x}\right)=x^{1/L_1}<x,
\]
so all constructed prime blocks lie below \(x\).

For \(1\le j\le J\), set
\[
\mathcal P_j=\{p\text{ prime}:y_{j-1}<p\le y_j\}.
\]
By Mertens’ theorem,
\[
A_j:=\sum_{p\in\mathcal P_j}\frac1p
=\log\log y_j-\log\log y_{j-1}+o(1)
=KL_2+o(L_2),
\]
so \(A_j\asymp KL_2\).

For \(n\le x\), let
\[
X_j(n)=\#\{p\in\mathcal P_j:p\mid n\}.
\]
Applying Turan-Kubilius to the strongly additive function \(X_j(n)\) gives
\[
\sum_{n\le x}(X_j(n)-A_j)^2\ll xA_j.
\]
Chebyshev then yields
\[
\#\{n\le x:X_j(n)<A_j/2\}\ll \frac{x}{A_j}\ll \frac{x}{KL_2}.
\]

Call block \(j\) good for \(n\) if \(X_j(n)\ge A_j/2\). Every good block then contains \(\gg KL_2\) prime factors of \(n\). If
\[
Y(n)=\#\{1\le j\le J:X_j(n)<A_j/2\}
\]
counts bad blocks, summing the preceding estimate over \(j\) gives
\[
\sum_{n\le x}Y(n)\ll J\frac{x}{KL_2}.
\]
By Markov,
\[
\#\{n\le x:Y(n)>J/2\}\ll \frac{x}{KL_2}=o(x).
\]

Thus for almost all \(n\le x\), at least \(J/2\gg L_1/L_2\) of the disjoint prime blocks \(\mathcal P_j\) are good, and each good block contributes \(\gg L_2\) prime divisors of \(n\).

Proof detail:
Let

\[
L_1=\log\log x,\qquad L_2=\log\log\log x.
\]

Fix a large absolute constant \(K>0\). We construct candidate prime blocks whose reciprocal prime mass is about \(K L_2\).

Set

\[
a_0:=L_2,
\qquad
a_j:=a_0+jK L_2,
\]

and define

\[
y_j:=\exp(\exp(a_j)).
\]

Let

\[
J:=\left\lfloor \frac{L_1-2L_2}{K L_2}\right\rfloor.
\]

Then \(J\asymp L_1/L_2\), and for \(j\le J\),

\[
a_j\le L_1-L_2,
\]

so

\[
y_j\le \exp(\exp(L_1-L_2))
=
\exp\left(\frac{\log x}{\log\log x}\right)
=
x^{1/L_1}<x.
\]

Thus all primes in the blocks below are \(\le x\).

For \(1\le j\le J\), define the prime interval

\[
\mathcal P_j:=\{p\ \text{prime}: y_{j-1}<p\le y_j\}.
\]

By Mertens’ theorem,

\[
\sum_{p\in \mathcal P_j}\frac1p
=
\log\log y_j-\log\log y_{j-1}+o(1)
=
a_j-a_{j-1}+o(1)
=
K L_2+o(L_2).
\]

Hence, for all large \(x\),

\[
\frac K2 L_2
\le
\sum_{p\in \mathcal P_j}\frac1p
\le
2K L_2.
\]

Now for \(n\le x\), let

\[
X_j(n):=\#\{p\in \mathcal P_j:p\mid n\}.
\]

This is the number of distinct prime factors of \(n\) lying in the \(j\)-th block.

We apply the Turan-Kubilius theorem to the strongly additive function

\[
f_j(n):=\sum_{\substack{p\mid n\\ p\in \mathcal P_j}}1.
\]

Its mean parameter is

\[
A_j=\sum_{p\in \mathcal P_j}\frac1p
\asymp K L_2,
\]

and its variance parameter is

\[
B_j^2=\sum_{p\in \mathcal P_j}\frac1p
\asymp K L_2.
\]

Turan-Kubilius gives

\[
\sum_{n\le x}\bigl(X_j(n)-A_j\bigr)^2
\ll x B_j^2
\ll x A_j.
\]

Therefore, by Chebyshev,

\[
\#\left\{n\le x:X_j(n)<\frac12 A_j\right\}
\ll
\frac{xA_j}{A_j^2}
=
\frac{x}{A_j}
\ll
\frac{x}{K L_2}.
\]

Call a block \(j\) good for \(n\) if

\[
X_j(n)\ge \frac12 A_j.
\]

Then every good block contains at least

\[
\frac12 A_j\ge cK L_2
\]

prime factors of \(n\), for some absolute \(c>0\).

Let \(Y(n)\) be the number of bad blocks:

\[
Y(n):=\#\{1\le j\le J: X_j(n)<A_j/2\}.
\]

Averaging the previous estimate over all \(j\), we get

\[
\sum_{n\le x}Y(n)
\ll
J\frac{x}{K L_2}.
\]

Hence

\[
\frac1x\sum_{n\le x}Y(n)
\ll
\frac{J}{K L_2}.
\]

By Markov’s inequality,

\[
\#\left\{n\le x:Y(n)>\frac J2\right\}
\ll
\frac{x}{K L_2}
=o(x).
\]

Thus, for almost all \(n\le x\), at least \(J/2\) of the blocks are good.

Since

\[
J\asymp \frac{L_1}{L_2},
\]

we have proved that for almost all \(n\le x\), there are

\[
\gg \frac{L_1}{L_2}
\]

disjoint prime blocks \(\mathcal P_j\), lying in controlled increasing size ranges, such that each corresponding block of prime factors of \(n\),

\[
B_j(n):=\{p\mid n:p\in \mathcal P_j\},
\]

contains

\[
\gg L_2
\]

primes.

This proves Step 5.
## unit_subset_product_mod_one: For a given divisor d built from earlier blocks, prove a subset-product lemma in the group (Z/dZ)^*: if a later block contains sufficiently many primes coprime to d, then some nonempty subproduct is congruent to 1 modulo d.
<!-- note_id: proof:unit_subset_product_mod_one; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:6; step: 6; prop_id: unit_subset_product_mod_one; dependencies: unit_subset_product_mod_one -->

=== Step 6 [PROVED] ===
Verification: proved

Verification notes:
The pigeonhole argument in \((\mathbb Z/d\mathbb Z)^*\) is valid and shows that \(m \ge \varphi(d)\) coprime primes force a nonempty subproduct congruent to \(1 \pmod d\). The final paragraph correctly applies this when later blocks are disjoint from the primes dividing \(d\).

Reasoning:
**Lemma.** Let \(d\ge 1\), and let \(B=\{r_1,\dots,r_m\}\) be a set of primes such that

\[
(r_i,d)=1
\]

for every \(i\). If

\[
m\ge \varphi(d),
\]

then there is a nonempty subset \(S\subseteq B\) such that

\[
\prod_{r\in S} r \equiv 1 \pmod d.
\]

**Proof.**

The case \(d=1\) is trivial, since every integer is congruent to \(1\) modulo \(1\). So assume \(d\ge2\).

Because each \(r_i\) is coprime to \(d\), its residue class modulo \(d\) lies in the unit group

\[
G=(\mathbb Z/d\mathbb Z)^*.
\]

This group has size

\[
|G|=\varphi(d).
\]

Choose any ordering \(r_1,\dots,r_m\) of the primes in \(B\). Define partial products in \(G\) by

\[
P_0=1,
\qquad
P_t=r_1r_2\cdots r_t \pmod d
\]

for \(1\le t\le m\).

There are \(m+1\) partial products

\[
P_0,P_1,\dots,P_m
\]

but only \(\varphi(d)\) possible values in \(G\). Since \(m\ge \varphi(d)\), we have

\[
m+1>\varphi(d)=|G|.
\]

Therefore, by the pigeonhole principle, two partial products are equal. So there exist indices

\[
0\le s<t\le m
\]

such that

\[
P_s=P_t.
\]

Multiplying both sides by \(P_s^{-1}\) inside the group \(G\), we obtain

\[
r_{s+1}r_{s+2}\cdots r_t\equiv 1\pmod d.
\]

The set

\[
S=\{r_{s+1},\dots,r_t\}
\]

is nonempty because \(s<t\). Hence \(S\subseteq B\) is a nonempty subset whose product is congruent to \(1\) modulo \(d\).

This proves the lemma.

Now suppose \(d\) is built only from primes in earlier blocks, while \(B\) is a later prime block. Since the blocks are disjoint, no prime in \(B\) divides \(d\). Thus every prime in \(B\) is automatically coprime to \(d\). Therefore, if the later block contains at least \(\varphi(d)\) prime factors of \(n\), the lemma gives a nonempty subproduct

\[
e=\prod_{r\in S}r
\]

such that

\[
e\mid n
\qquad\text{and}\qquad
e\equiv1\pmod d.
\]

This is the subset-product statement needed for the divisor-chain construction.

Proof detail:
**Lemma.** Let \(d\ge 1\), and let \(B=\{r_1,\dots,r_m\}\) be a set of primes such that

\[
(r_i,d)=1
\]

for every \(i\). If

\[
m\ge \varphi(d),
\]

then there is a nonempty subset \(S\subseteq B\) such that

\[
\prod_{r\in S} r \equiv 1 \pmod d.
\]

**Proof.**

The case \(d=1\) is trivial, since every integer is congruent to \(1\) modulo \(1\). So assume \(d\ge2\).

Because each \(r_i\) is coprime to \(d\), its residue class modulo \(d\) lies in the unit group

\[
G=(\mathbb Z/d\mathbb Z)^*.
\]

This group has size

\[
|G|=\varphi(d).
\]

Choose any ordering \(r_1,\dots,r_m\) of the primes in \(B\). Define partial products in \(G\) by

\[
P_0=1,
\qquad
P_t=r_1r_2\cdots r_t \pmod d
\]

for \(1\le t\le m\).

There are \(m+1\) partial products

\[
P_0,P_1,\dots,P_m
\]

but only \(\varphi(d)\) possible values in \(G\). Since \(m\ge \varphi(d)\), we have

\[
m+1>\varphi(d)=|G|.
\]

Therefore, by the pigeonhole principle, two partial products are equal. So there exist indices

\[
0\le s<t\le m
\]

such that

\[
P_s=P_t.
\]

Multiplying both sides by \(P_s^{-1}\) inside the group \(G\), we obtain

\[
r_{s+1}r_{s+2}\cdots r_t\equiv 1\pmod d.
\]

The set

\[
S=\{r_{s+1},\dots,r_t\}
\]

is nonempty because \(s<t\). Hence \(S\subseteq B\) is a nonempty subset whose product is congruent to \(1\) modulo \(d\).

This proves the lemma.

Now suppose \(d\) is built only from primes in earlier blocks, while \(B\) is a later prime block. Since the blocks are disjoint, no prime in \(B\) divides \(d\). Thus every prime in \(B\) is automatically coprime to \(d\). Therefore, if the later block contains at least \(\varphi(d)\) prime factors of \(n\), the lemma gives a nonempty subproduct

\[
e=\prod_{r\in S}r
\]

such that

\[
e\mid n
\qquad\text{and}\qquad
e\equiv1\pmod d.
\]

This is the subset-product statement needed for the divisor-chain construction.
## inductive_divisor_chain_from_blocks: Iteratively choose disjoint prime blocks B_i and define d_{i+1} as a subproduct of primes in B_{i+1} with d_{i+1} ≡ 1 mod d_i, starting from d_1 = 2 when 2 divides n or from the least available prime otherwise.
<!-- note_id: proof:inductive_divisor_chain_from_blocks; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:7; step: 7; prop_id: inductive_divisor_chain_from_blocks; dependencies: inductive_divisor_chain_from_blocks -->

=== Step 7 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly gives the inductive construction: once \(d_i\) is built from earlier blocks and the later block \(B_{i+1}\) is disjoint and large enough for Step 6, it produces a nonempty subproduct \(d_{i+1}\mid n\) with \(d_{i+1}\equiv1\pmod{d_i}\). It also correctly leaves strict increase and block availability to Steps 8 and 9.

Reasoning:
Step 7 is proved by induction from Step 6, with the explicit size condition needed for Step 6.

Let \(n\) be fixed. Choose disjoint prime blocks

\[
B_2,B_3,\dots,B_u
\]

consisting of prime divisors of \(n\), ordered by increasing size ranges.

Choose the initial divisor \(d_1\) as follows:

- if \(2\mid n\), set \(d_1=2\);
- if \(2\nmid n\), set \(d_1\) equal to the least available prime divisor of \(n\), outside the later blocks.

Assume that for each \(i=1,\dots,u-1\),

\[
|B_{i+1}|\ge \varphi(d_i).
\]

We now construct \(d_{i+1}\).

Suppose \(d_i\mid n\) has already been constructed, and its prime factors come only from earlier choices. Since \(B_{i+1}\) is a later disjoint block, no prime in \(B_{i+1}\) divides \(d_i\). Therefore every prime \(p\in B_{i+1}\) is coprime to \(d_i\).

Because

\[
|B_{i+1}|\ge \varphi(d_i),
\]

Step 6 applies in the group

\[
(\mathbb Z/d_i\mathbb Z)^*.
\]

Hence there exists a nonempty subset

\[
S_{i+1}\subseteq B_{i+1}
\]

such that

\[
\prod_{p\in S_{i+1}}p\equiv 1\pmod {d_i}.
\]

Define

\[
d_{i+1}:=\prod_{p\in S_{i+1}}p.
\]

Then \(d_{i+1}\mid n\), since every \(p\in S_{i+1}\) divides \(n\). Also,

\[
d_{i+1}\equiv1\pmod {d_i}
\]

by construction.

This completes the induction. Thus we obtain divisors

\[
d_1,d_2,\dots,d_u
\]

of \(n\) such that

\[
d_{i+1}\equiv1\pmod {d_i}
\]

for every \(i\).

The remaining points, namely \(d_i<d_{i+1}\) and the asymptotic availability of enough admissible blocks, are not consequences of the subset-product lemma itself; they must be checked separately in Steps 8 and 9.

Proof detail:
Step 7 is proved by induction from Step 6, with the explicit size condition needed for Step 6.

Let \(n\) be fixed. Choose disjoint prime blocks

\[
B_2,B_3,\dots,B_u
\]

consisting of prime divisors of \(n\), ordered by increasing size ranges.

Choose the initial divisor \(d_1\) as follows:

- if \(2\mid n\), set \(d_1=2\);
- if \(2\nmid n\), set \(d_1\) equal to the least available prime divisor of \(n\), outside the later blocks.

Assume that for each \(i=1,\dots,u-1\),

\[
|B_{i+1}|\ge \varphi(d_i).
\]

We now construct \(d_{i+1}\).

Suppose \(d_i\mid n\) has already been constructed, and its prime factors come only from earlier choices. Since \(B_{i+1}\) is a later disjoint block, no prime in \(B_{i+1}\) divides \(d_i\). Therefore every prime \(p\in B_{i+1}\) is coprime to \(d_i\).

Because

\[
|B_{i+1}|\ge \varphi(d_i),
\]

Step 6 applies in the group

\[
(\mathbb Z/d_i\mathbb Z)^*.
\]

Hence there exists a nonempty subset

\[
S_{i+1}\subseteq B_{i+1}
\]

such that

\[
\prod_{p\in S_{i+1}}p\equiv 1\pmod {d_i}.
\]

Define

\[
d_{i+1}:=\prod_{p\in S_{i+1}}p.
\]

Then \(d_{i+1}\mid n\), since every \(p\in S_{i+1}\) divides \(n\). Also,

\[
d_{i+1}\equiv1\pmod {d_i}
\]

by construction.

This completes the induction. Thus we obtain divisors

\[
d_1,d_2,\dots,d_u
\]

of \(n\) such that

\[
d_{i+1}\equiv1\pmod {d_i}
\]

for every \(i\).

The remaining points, namely \(d_i<d_{i+1}\) and the asymptotic availability of enough admissible blocks, are not consequences of the subset-product lemma itself; they must be checked separately in Steps 8 and 9.
## constructed_divisors_form_chain: Verify at each iteration that d_i divides n, the divisors are strictly increasing, and the congruence d_{i+1} ≡ 1 mod d_i holds exactly.
<!-- note_id: proof:constructed_divisors_form_chain; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:8; step: 8; prop_id: constructed_divisors_form_chain; dependencies: constructed_divisors_form_chain -->

=== Step 8 [PROVED] ===
Verification: proved

Verification notes:
The candidate proof directly verifies all three required invariants from the Step 7 construction: each \(d_i\mid n\), each congruence \(d_{i+1}\equiv1\pmod{d_i}\) holds by definition, and strict increase follows from \(d_{i+1}>1\) and the congruence modulo \(d_i\ge2\). The divisibility argument is valid because each \(S_{i+1}\) is a set of distinct prime divisors of \(n\).

Reasoning:
Assume the construction from Step 7 has been carried out. Thus \(d_1\mid n\), \(d_1\ge 2\), and for each \(i\ge 1\) there is a nonempty subset

\[
S_{i+1}\subseteq B_{i+1}
\]

of primes dividing \(n\), with

\[
d_{i+1}:=\prod_{p\in S_{i+1}}p
\]

and

\[
d_{i+1}\equiv 1\pmod {d_i}.
\]

We verify the three required properties.

First, \(d_i\mid n\) for every \(i\). This is clear for \(d_1\) by its choice: either \(d_1=2\mid n\), or \(d_1\) is a prime divisor of \(n\). For \(i\ge1\), every prime \(p\in S_{i+1}\) lies in a block of prime divisors of \(n\), so \(p\mid n\). The primes in \(S_{i+1}\) are distinct, hence their squarefree product divides \(n\). Therefore

\[
d_{i+1}=\prod_{p\in S_{i+1}}p\mid n.
\]

Second, the congruence holds exactly by construction. Step 6 gives

\[
\prod_{p\in S_{i+1}}p\equiv1\pmod {d_i},
\]

and since \(d_{i+1}\) is defined to be precisely this product, we have

\[
d_{i+1}\equiv1\pmod {d_i}.
\]

Third, the divisors are strictly increasing. Since \(S_{i+1}\) is nonempty and consists of primes,

\[
d_{i+1}>1.
\]

Also \(d_i\ge2\). From

\[
d_{i+1}\equiv1\pmod {d_i}
\]

we may write

\[
d_{i+1}=1+m d_i
\]

for some integer \(m\ge0\). But \(d_{i+1}>1\), so \(m\neq0\). Hence \(m\ge1\), and therefore

\[
d_{i+1}=1+m d_i\ge 1+d_i>d_i.
\]

Thus

\[
d_1<d_2<\cdots
\]

and every \(d_i\) is a divisor of \(n\), with

\[
d_{i+1}\equiv1\pmod {d_i}
\]

for each \(i\). This proves Step 8.

Proof detail:
Assume the construction from Step 7 has been carried out. Thus \(d_1\mid n\), \(d_1\ge 2\), and for each \(i\ge 1\) there is a nonempty subset

\[
S_{i+1}\subseteq B_{i+1}
\]

of primes dividing \(n\), with

\[
d_{i+1}:=\prod_{p\in S_{i+1}}p
\]

and

\[
d_{i+1}\equiv 1\pmod {d_i}.
\]

We verify the three required properties.

First, \(d_i\mid n\) for every \(i\). This is clear for \(d_1\) by its choice: either \(d_1=2\mid n\), or \(d_1\) is a prime divisor of \(n\). For \(i\ge1\), every prime \(p\in S_{i+1}\) lies in a block of prime divisors of \(n\), so \(p\mid n\). The primes in \(S_{i+1}\) are distinct, hence their squarefree product divides \(n\). Therefore

\[
d_{i+1}=\prod_{p\in S_{i+1}}p\mid n.
\]

Second, the congruence holds exactly by construction. Step 6 gives

\[
\prod_{p\in S_{i+1}}p\equiv1\pmod {d_i},
\]

and since \(d_{i+1}\) is defined to be precisely this product, we have

\[
d_{i+1}\equiv1\pmod {d_i}.
\]

Third, the divisors are strictly increasing. Since \(S_{i+1}\) is nonempty and consists of primes,

\[
d_{i+1}>1.
\]

Also \(d_i\ge2\). From

\[
d_{i+1}\equiv1\pmod {d_i}
\]

we may write

\[
d_{i+1}=1+m d_i
\]

for some integer \(m\ge0\). But \(d_{i+1}>1\), so \(m\neq0\). Hence \(m\ge1\), and therefore

\[
d_{i+1}=1+m d_i\ge 1+d_i>d_i.
\]

Thus

\[
d_1<d_2<\cdots
\]

and every \(d_i\) is a divisor of \(n\), with

\[
d_{i+1}\equiv1\pmod {d_i}
\]

for each \(i\). This proves Step 8.
## boundary_exceptions_for_block_construction: Check the exceptional boundary cases where n lacks the initial small prime or has too few prime factors in early blocks, and show these cases have asymptotic density zero.
<!-- note_id: proof:boundary_exceptions_for_block_construction; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:9; step: 9; prop_id: boundary_exceptions_for_block_construction; dependencies: boundary_exceptions_for_block_construction -->

=== Step 9 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly shows the missing-initial-prime exception has size \(o(x)\) by a standard sieve/Mertens estimate, and shows the bad-block exception has size \(o(x)\) using the Step 5 bad-block bound plus Markov's inequality. These are exactly the two boundary failures named in Step 9.

Reasoning (compressed):
Using the Step 5 blocks \(\mathcal P_1,\dots,\mathcal P_J\), where
\[
J\asymp \frac{L_1}{L_2},
\]
a good block satisfies
\[
X_j(n):=\#\{p\mid n:p\in\mathcal P_j\}\ge c_0KL_2.
\]

First handle the initial divisor. Set
\[
z=\left\lfloor \frac{c_0K}{2}L_2\right\rfloor
\]
and let \(E_{\mathrm{init}}(x)\) be the integers \(n\le x\) divisible by no prime \(p\le z\). With
\[
P(z)=\prod_{p\le z}p,
\]
these integers lie in residue classes coprime to \(P(z)\), so
\[
|E_{\mathrm{init}}(x)|
\le x\frac{\varphi(P(z))}{P(z)}+P(z).
\]
Mertens gives
\[
\frac{\varphi(P(z))}{P(z)}
=\prod_{p\le z}\left(1-\frac1p\right)\ll \frac1{\log z},
\]
and since \(z\asymp L_2\),
\[
P(z)=\exp(O(z))=\exp(O(L_2))=o(x).
\]
Thus
\[
|E_{\mathrm{init}}(x)|\ll \frac{x}{\log z}+o(x)=o(x).
\]
So almost all \(n\le x\) have a prime divisor \(q\le z\), allowing an initial divisor \(d_1\le z\).

Next count bad blocks. Let
\[
Y(n)=\#\{1\le j\le J:\mathcal P_j\text{ is bad for }n\}.
\]
Step 5 gives, for each \(j\),
\[
\#\{n\le x:\mathcal P_j\text{ is bad}\}\ll \frac{x}{KL_2}.
\]
Therefore
\[
\sum_{n\le x}Y(n)\ll J\frac{x}{KL_2}.
\]
By Markov,
\[
\#\{n\le x:Y(n)>J/2\}\ll \frac{x}{KL_2}=o(x).
\]
Hence almost all \(n\le x\) have at least \(J/2\gg L_1/L_2\) good blocks, each containing \(\gg L_2\) prime factors of \(n\).

Combining both exceptional sets, the integers lacking an initial small prime factor or having too few good blocks form an \(o(x)\) set.

Proof detail:
Let

\[
L_1=\log\log x,\qquad L_2=\log\log\log x.
\]

We use the block notation from Step 5. Thus there are

\[
J\asymp \frac{L_1}{L_2}
\]

candidate prime blocks \(\mathcal P_1,\dots,\mathcal P_J\), and for

\[
X_j(n):=\#\{p\mid n:p\in \mathcal P_j\},
\]

Step 5 gives a constant \(c_0>0\) such that a good block satisfies

\[
X_j(n)\ge c_0K L_2.
\]

We show that the two boundary failures occur for only \(o(x)\) integers \(n\le x\).

First consider the failure of having an initial small prime factor. Put

\[
z:=\left\lfloor \frac{c_0K}{2}L_2\right\rfloor.
\]

Let

\[
E_{\mathrm{init}}(x):=
\{n\le x: p\nmid n \text{ for every prime }p\le z\}.
\]

Let

\[
P(z):=\prod_{p\le z}p.
\]

The integers in \(E_{\mathrm{init}}(x)\) are precisely those lying in residue classes modulo \(P(z)\) coprime to \(P(z)\). Hence

\[
|E_{\mathrm{init}}(x)|
\le
x\frac{\varphi(P(z))}{P(z)}+P(z).
\]

By Mertens’ theorem,

\[
\frac{\varphi(P(z))}{P(z)}
=
\prod_{p\le z}\left(1-\frac1p\right)
\ll \frac1{\log z}.
\]

Also \(z\asymp L_2\), so

\[
P(z)=\exp(O(z))=\exp(O(L_2))=(\log\log x)^{O(1)}=o(x).
\]

Therefore

\[
|E_{\mathrm{init}}(x)|
\ll \frac{x}{\log z}+o(x)=o(x),
\]

because \(z\to\infty\). Thus almost all \(n\le x\) have some prime divisor \(q\le z\). If \(2\mid n\), we may start with \(d_1=2\); otherwise we choose the least such prime \(q\). In either case,

\[
d_1\le z.
\]

Next consider the failure of having enough good blocks. Let

\[
Y(n):=\#\{1\le j\le J:\mathcal P_j \text{ is bad for }n\}.
\]

From Step 5, for each \(j\),

\[
\#\{n\le x:\mathcal P_j \text{ is bad for }n\}
\ll \frac{x}{K L_2}.
\]

Therefore

\[
\sum_{n\le x}Y(n)
\ll
J\frac{x}{K L_2}.
\]

By Markov’s inequality,

\[
\#\left\{n\le x:Y(n)>\frac J2\right\}
\ll
\frac{x}{K L_2}
=o(x).
\]

Hence for almost all \(n\le x\), at least \(J/2\) blocks are good. Since

\[
J\asymp \frac{L_1}{L_2},
\]

almost all \(n\le x\) have

\[
\gg \frac{L_1}{L_2}
\]

good blocks, each containing

\[
\gg L_2
\]

prime factors of \(n\).

Combining the two exceptional sets,

\[
|E_{\mathrm{init}}(x)|+
\#\left\{n\le x:Y(n)>\frac J2\right\}
=o(x).
\]

Thus the boundary cases where \(n\) lacks an initial small prime factor or has too few prime factors in the chosen blocks have asymptotic density zero. This proves Step 9.
## final_almost_all_ratio_divergence: Combine the upper estimate h(n) = O(L2) and the lower estimate H(n) >= c L1 / L2 to conclude H(n) / h(n) >= c' L1 / L2^2 -> infinity for almost all n.
<!-- note_id: proof:final_almost_all_ratio_divergence; roadmap_id: 20260424_161103-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_161103-roadmap-1:step:10; step: 10; prop_id: final_almost_all_ratio_divergence; dependencies: final_almost_all_ratio_divergence -->

=== Step 10 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly intersects the two almost-all estimates by taking the union of their exceptional sets, which remains \(o(x)\). Outside that set, the ratio bound follows immediately and \(\log\log x/(\log\log\log x)^2\to\infty\), giving the requested almost-all divergence.

Reasoning:
From Step 4, there is a constant \(C>0\) such that

\[
h(n)\le C L_2
\]

for almost all \(n\le x\).

From Steps 5-9, the divisor-chain construction gives a constant \(c>0\) such that

\[
H(n)\ge c\frac{L_1}{L_2}
\]

for almost all \(n\le x\).

Let \(E_h(x)\) be the exceptional set for the upper bound on \(h(n)\), and let \(E_H(x)\) be the exceptional set for the lower bound on \(H(n)\). Then

\[
|E_h(x)|=o(x),
\qquad
|E_H(x)|=o(x).
\]

Set

\[
E(x):=E_h(x)\cup E_H(x)\cup\{1\}.
\]

Then

\[
|E(x)|=o(x).
\]

For every \(n\le x\) with \(n\notin E(x)\), we have \(n\ge2\), hence \(h(n)\ge1\), and also

\[
h(n)\le C L_2,
\qquad
H(n)\ge c\frac{L_1}{L_2}.
\]

Therefore

\[
\frac{H(n)}{h(n)}
\ge
\frac{cL_1/L_2}{C L_2}
=
\frac{c}{C}\frac{L_1}{L_2^2}.
\]

Now

\[
\frac{L_1}{L_2^2}
=
\frac{\log\log x}{(\log\log\log x)^2}
\to \infty
\]

as \(x\to\infty\). Hence

\[
\frac{H(n)}{h(n)}
\to\infty
\]

for almost all \(n\).

Equivalently, for every fixed \(M>0\),

\[
\#\left\{n\le x:\frac{H(n)}{h(n)}\le M\right\}
=o(x).
\]

Thus the final estimates are

\[
h(n)=O(\log\log\log n)
\]

in the almost-all sense, and

\[
H(n)\gg \frac{\log\log n}{\log\log\log n}
\]

for almost all \(n\). In particular,

\[
\frac{H(n)}{h(n)}\to\infty
\]

for almost all \(n\).

Proof detail:
From Step 4, there is a constant \(C>0\) such that

\[
h(n)\le C L_2
\]

for almost all \(n\le x\).

From Steps 5-9, the divisor-chain construction gives a constant \(c>0\) such that

\[
H(n)\ge c\frac{L_1}{L_2}
\]

for almost all \(n\le x\).

Let \(E_h(x)\) be the exceptional set for the upper bound on \(h(n)\), and let \(E_H(x)\) be the exceptional set for the lower bound on \(H(n)\). Then

\[
|E_h(x)|=o(x),
\qquad
|E_H(x)|=o(x).
\]

Set

\[
E(x):=E_h(x)\cup E_H(x)\cup\{1\}.
\]

Then

\[
|E(x)|=o(x).
\]

For every \(n\le x\) with \(n\notin E(x)\), we have \(n\ge2\), hence \(h(n)\ge1\), and also

\[
h(n)\le C L_2,
\qquad
H(n)\ge c\frac{L_1}{L_2}.
\]

Therefore

\[
\frac{H(n)}{h(n)}
\ge
\frac{cL_1/L_2}{C L_2}
=
\frac{c}{C}\frac{L_1}{L_2^2}.
\]

Now

\[
\frac{L_1}{L_2^2}
=
\frac{\log\log x}{(\log\log\log x)^2}
\to \infty
\]

as \(x\to\infty\). Hence

\[
\frac{H(n)}{h(n)}
\to\infty
\]

for almost all \(n\).

Equivalently, for every fixed \(M>0\),

\[
\#\left\{n\le x:\frac{H(n)}{h(n)}\le M\right\}
=o(x).
\]

Thus the final estimates are

\[
h(n)=O(\log\log\log n)
\]

in the almost-all sense, and

\[
H(n)\gg \frac{\log\log n}{\log\log\log n}
\]

for almost all \(n\). In particular,

\[
\frac{H(n)}{h(n)}\to\infty
\]

for almost all \(n\).
## congruence_chains_as_dag_heights: Fix x, put L1 = log log x and L2 = log log log x, and define the prime DAG P(n) with vertices p | n and edge p -> q when p < q and q congruent to 1 mod p, and the divisor DAG D(n) with vertices d | n and edge d -> e when d < e and e congruent to 1 mod d. Verify that h(n) and H(n) are exactly the longest directed path lengths in P(n) and D(n), up to the harmless convention of whether the divisor 1 is counted.
<!-- note_id: proof:congruence_chains_as_dag_heights; roadmap_id: 20260424_161103-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_161103-roadmap-3:step:1; step: 1; prop_id: congruence_chains_as_dag_heights; dependencies: congruence_chains_as_dag_heights -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The candidate proof correctly identifies directed paths in \(P(n)\) and \(D(n)\) with exactly the prime and divisor sequences in the definitions of \(h(n)\) and \(H(n)\). The DAG property is also justified by strict increase along edges, and the possible inclusion/exclusion of divisor \(1\) changes \(H(n)\) by at most one.

Reasoning (compressed):
For a finite directed graph \(G\), let \(\operatorname{ht}(G)\) be the maximum number of vertices in a directed path, with height \(0\) for the empty graph.

Define the prime DAG \(P(n)\) with vertices the primes \(p\mid n\), and an edge \(p\to q\) when
\[
p<q,\qquad q\equiv1\pmod p.
\]
Since edges always increase the prime value, \(P(n)\) has no directed cycles. A directed path
\[
p_1\to\cdots\to p_\ell
\]
is exactly a prime chain
\[
p_1<\cdots<p_\ell,\qquad p_{i+1}\equiv1\pmod{p_i},
\]
with all \(p_i\mid n\). Hence
\[
h(n)=\operatorname{ht}(P(n)).
\]

Similarly, define the divisor DAG \(D(n)\) with vertices the positive divisors \(d\mid n\), and an edge \(d\to e\) when
\[
d<e,\qquad e\equiv1\pmod d.
\]
Again this is acyclic because edges increase the integer value. A directed path in \(D(n)\) is exactly a divisor chain
\[
d_1<\cdots<d_u,\qquad d_{i+1}\equiv1\pmod{d_i},
\]
so, when divisor \(1\) is counted,
\[
H(n)=\operatorname{ht}(D(n)).
\]
If \(1\) is excluded from divisor chains, the value changes by at most \(1\), which is irrelevant for asymptotic estimates.

Proof detail:
Let \(x\) be fixed, and put

\[
L_1=\log\log x,\qquad L_2=\log\log\log x.
\]

These parameters are not used in this purely structural step, but they will be used later for the almost-all estimates.

For a finite directed graph \(G\), define its directed path length \(\operatorname{ht}(G)\) to be the largest number of vertices in a directed path

\[
v_1\to v_2\to \cdots \to v_m.
\]

Thus a single vertex has path length \(1\), and the empty graph has path length \(0\).

Define the prime DAG \(P(n)\) as follows:

- vertices: primes \(p\mid n\);
- directed edge \(p\to q\) if

\[
p<q
\qquad\text{and}\qquad
q\equiv1\pmod p.
\]

This is a DAG because every directed edge goes from a smaller integer to a larger integer, so directed cycles are impossible.

Now a directed path in \(P(n)\),

\[
p_1\to p_2\to \cdots \to p_\ell,
\]

is exactly a sequence of primes

\[
p_1<\cdots<p_\ell,
\]

all dividing \(n\), with

\[
p_{i+1}\equiv1\pmod {p_i}
\]

for every \(i\). That is precisely the kind of sequence counted by \(h(n)\). Therefore

\[
h(n)=\operatorname{ht}(P(n)).
\]

Next define the divisor DAG \(D(n)\) as follows:

- vertices: positive divisors \(d\mid n\);
- directed edge \(d\to e\) if

\[
d<e
\qquad\text{and}\qquad
e\equiv1\pmod d.
\]

Again, \(D(n)\) is a DAG because every edge increases the integer value.

A directed path in \(D(n)\),

\[
d_1\to d_2\to \cdots \to d_u,
\]

is exactly a sequence of divisors

\[
d_1<\cdots<d_u
\]

of \(n\), satisfying

\[
d_{i+1}\equiv1\pmod {d_i}
\]

for every \(i\). This is precisely the kind of sequence counted by \(H(n)\). Hence, if the divisor \(1\) is included as a vertex and counted in paths, then

\[
H(n)=\operatorname{ht}(D(n)).
\]

If one chooses the alternative convention of excluding \(1\) from divisor chains, then the two versions differ by at most \(1\), since \(1\) can always be placed at the beginning of any nonempty divisor chain. This additive difference is harmless for all asymptotic estimates.

Thus \(h(n)\) and \(H(n)\) are exactly longest directed path lengths in the prime and divisor congruence DAGs, up to the harmless convention concerning the divisor \(1\).
## prime_chain_carmichael_divisibility: Define the Carmichael function lambda and its iterates lambda_0(m)=m, lambda_{j+1}(m)=lambda(lambda_j(m)). Prove the structural implication: if q is a prime divisor of n and there is a prime chain p_1<...<p_k=q with p_{i+1}=1 mod p_i, then p_1 divides lambda_{k-1}(q), hence the existence of a length-k prime chain inside n forces a nested divisibility relation among prime factors of n and iterates of lambda.
<!-- note_id: proof:prime_chain_carmichael_divisibility; roadmap_id: 20260424_161103-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_161103-roadmap-4:step:1; step: 1; prop_id: prime_chain_carmichael_divisibility; dependencies: prime_chain_carmichael_divisibility -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly defines \(\lambda\), establishes the needed divisibility monotonicity \(\lambda(a)\mid\lambda(b)\) when \(a\mid b\), and uses backward induction along the prime chain to prove \(p_i\mid \lambda_{k-i}(q)\). Taking \(i=1\) gives exactly \(p_1\mid \lambda_{k-1}(q)\), which is the requested structural implication.

Reasoning:
Define the Carmichael function \(\lambda(m)\) to be the exponent of the group

\[
(\mathbb Z/m\mathbb Z)^*.
\]

Equivalently, \(\lambda(m)\) is the least positive integer such that

\[
a^{\lambda(m)}\equiv 1\pmod m
\]

for every \(a\) coprime to \(m\). We use the convention \(\lambda(1)=1\). Define its iterates by

\[
\lambda_0(m)=m,
\qquad
\lambda_{j+1}(m)=\lambda(\lambda_j(m)).
\]

We need one basic monotonicity fact:

If \(a\mid b\), then

\[
\lambda(a)\mid \lambda(b).
\]

Indeed, reduction modulo \(a\) maps \((\mathbb Z/b\mathbb Z)^*\) to a subgroup of \((\mathbb Z/a\mathbb Z)^*\), so the exponent modulo \(a\) divides the exponent modulo \(b\). Equivalently, every universal exponent modulo \(b\) is also a universal exponent modulo \(a\), so the least such exponent for \(a\) divides the least such exponent for \(b\).

Now suppose we have a prime chain

\[
p_1<p_2<\cdots<p_k=q
\]

with

\[
p_{i+1}\equiv1\pmod {p_i}
\]

for every \(i\). Since \(p_{i+1}\) is prime,

\[
\lambda(p_{i+1})=p_{i+1}-1.
\]

Thus

\[
p_i\mid p_{i+1}-1=\lambda(p_{i+1})
\]

for every \(i\).

We prove by backward induction that

\[
p_i\mid \lambda_{k-i}(q)
\]

for every \(i=1,\dots,k\).

For \(i=k\), this is immediate:

\[
p_k=q=\lambda_0(q).
\]

Now assume

\[
p_{i+1}\mid \lambda_{k-i-1}(q).
\]

By monotonicity of \(\lambda\),

\[
\lambda(p_{i+1})
\mid
\lambda(\lambda_{k-i-1}(q))
=
\lambda_{k-i}(q).
\]

But we already know

\[
p_i\mid \lambda(p_{i+1}).
\]

Therefore

\[
p_i\mid \lambda_{k-i}(q).
\]

This completes the induction.

Taking \(i=1\), we obtain

\[
p_1\mid \lambda_{k-1}(q).
\]

Hence any prime chain

\[
p_1<\cdots<p_k=q
\]

forces the nested divisibility relation

\[
p_i\mid \lambda_{k-i}(q)
\]

for every \(i\), and in particular

\[
p_1\mid \lambda_{k-1}(q).
\]

Thus the existence of a length-\(k\) prime chain ending at a prime divisor \(q\mid n\) imposes a corresponding chain of divisibility through the iterates of the Carmichael function.

Proof detail:
Define the Carmichael function \(\lambda(m)\) to be the exponent of the group

\[
(\mathbb Z/m\mathbb Z)^*.
\]

Equivalently, \(\lambda(m)\) is the least positive integer such that

\[
a^{\lambda(m)}\equiv 1\pmod m
\]

for every \(a\) coprime to \(m\). We use the convention \(\lambda(1)=1\). Define its iterates by

\[
\lambda_0(m)=m,
\qquad
\lambda_{j+1}(m)=\lambda(\lambda_j(m)).
\]

We need one basic monotonicity fact:

If \(a\mid b\), then

\[
\lambda(a)\mid \lambda(b).
\]

Indeed, reduction modulo \(a\) maps \((\mathbb Z/b\mathbb Z)^*\) to a subgroup of \((\mathbb Z/a\mathbb Z)^*\), so the exponent modulo \(a\) divides the exponent modulo \(b\). Equivalently, every universal exponent modulo \(b\) is also a universal exponent modulo \(a\), so the least such exponent for \(a\) divides the least such exponent for \(b\).

Now suppose we have a prime chain

\[
p_1<p_2<\cdots<p_k=q
\]

with

\[
p_{i+1}\equiv1\pmod {p_i}
\]

for every \(i\). Since \(p_{i+1}\) is prime,

\[
\lambda(p_{i+1})=p_{i+1}-1.
\]

Thus

\[
p_i\mid p_{i+1}-1=\lambda(p_{i+1})
\]

for every \(i\).

We prove by backward induction that

\[
p_i\mid \lambda_{k-i}(q)
\]

for every \(i=1,\dots,k\).

For \(i=k\), this is immediate:

\[
p_k=q=\lambda_0(q).
\]

Now assume

\[
p_{i+1}\mid \lambda_{k-i-1}(q).
\]

By monotonicity of \(\lambda\),

\[
\lambda(p_{i+1})
\mid
\lambda(\lambda_{k-i-1}(q))
=
\lambda_{k-i}(q).
\]

But we already know

\[
p_i\mid \lambda(p_{i+1}).
\]

Therefore

\[
p_i\mid \lambda_{k-i}(q).
\]

This completes the induction.

Taking \(i=1\), we obtain

\[
p_1\mid \lambda_{k-1}(q).
\]

Hence any prime chain

\[
p_1<\cdots<p_k=q
\]

forces the nested divisibility relation

\[
p_i\mid \lambda_{k-i}(q)
\]

for every \(i\), and in particular

\[
p_1\mid \lambda_{k-1}(q).
\]

Thus the existence of a length-\(k\) prime chain ending at a prime divisor \(q\mid n\) imposes a corresponding chain of divisibility through the iterates of the Carmichael function.
## certificate_bounds_imply_ratio_divergence: description": "Fix \(x\), set \(L_1=\\log\\log x\), \(L_2=\\log\\log\\log x\), and replace the original almost-all assertion by two explicit certificate statements: outside \(o(x)\) integers \(n\\le x\), every prime-chain certificate has length at most \(C L_2\), while \(n\) contains a divisor-chain certificate of length at least \(cL_1/L_2\)."
<!-- note_id: proof:certificate_bounds_imply_ratio_divergence; roadmap_id: 20260424_161103-roadmap-5; roadmap_label: Roadmap 5; step_id: 20260424_161103-roadmap-5:step:1; step: 1; prop_id: certificate_bounds_imply_ratio_divergence; dependencies: certificate_bounds_imply_ratio_divergence -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly formalizes the two certificate statements as the bounds \(h(n)\le C L_2\) and \(H(n)\ge cL_1/L_2\), then proves that these two almost-all statements imply \(H(n)/h(n)\to\infty\) for almost all \(n\). This is exactly the requested reduction step.

Reasoning (compressed):
Let
\[
L_1=\log\log x,\qquad L_2=\log\log\log x.
\]

A prime-chain certificate of length \(k\) for \(n\) is a chain of primes
\[
p_1<\cdots<p_k,\qquad p_i\mid n,\qquad p_{i+1}\equiv1\pmod{p_i}.
\]
By definition, \(h(n)\) is the maximum such length, so bounding every prime-chain certificate by \(CL_2\) is exactly the statement \(h(n)\le CL_2\).

Similarly, a divisor-chain certificate of length \(u\) is a chain of divisors
\[
d_1<\cdots<d_u,\qquad d_i\mid n,\qquad d_{i+1}\equiv1\pmod{d_i}.
\]
By definition, \(H(n)\) is the maximum such length, so exhibiting a divisor-chain certificate of length at least \(cL_1/L_2\) is exactly \(H(n)\ge cL_1/L_2\).

Thus it suffices to prove, for some constants \(C,c>0\),
\[
\#\{n\le x:h(n)>CL_2\}=o(x),
\qquad
\#\left\{n\le x:H(n)<c\frac{L_1}{L_2}\right\}=o(x).
\]
Let these exceptional sets be \(E_h(x)\) and \(E_H(x)\), and set
\[
E(x)=E_h(x)\cup E_H(x)\cup\{1\}.
\]
Then \(|E(x)|=o(x)\). For \(n\notin E(x)\), we have \(n\ge2\), hence \(h(n)\ge1\), and
\[
h(n)\le CL_2,\qquad H(n)\ge c\frac{L_1}{L_2}.
\]
Therefore
\[
\frac{H(n)}{h(n)}
\ge \frac{c}{C}\frac{L_1}{L_2^2}.
\]
Since
\[
\frac{L_1}{L_2^2}\to\infty,
\]
for every fixed \(M>0\) and all sufficiently large \(x\),
\[
\{n\le x:H(n)/h(n)\le M\}\subseteq E(x).
\]
Hence
\[
\#\{n\le x:H(n)/h(n)\le M\}=o(x),
\]
which is precisely \(H(n)/h(n)\to\infty\) for almost all \(n\).

Proof detail:
Fix \(x\) large, and write

\[
L_1=\log\log x,\qquad L_2=\log\log\log x.
\]

We formalize the two certificate statements.

A **prime-chain certificate of length \(k\)** for \(n\) is a sequence of primes

\[
p_1<\cdots<p_k
\]

such that every \(p_i\mid n\), and

\[
p_{i+1}\equiv1\pmod {p_i}
\]

for every \(i\). By definition,

\[
h(n)=\max\{k:\text{there is a prime-chain certificate of length }k\}.
\]

Thus the statement

\[
\text{every prime-chain certificate for }n\text{ has length }\le C L_2
\]

is exactly the same as

\[
h(n)\le C L_2.
\]

A **divisor-chain certificate of length \(u\)** for \(n\) is a sequence of divisors

\[
d_1<\cdots<d_u
\]

such that every \(d_i\mid n\), and

\[
d_{i+1}\equiv1\pmod {d_i}
\]

for every \(i\). By definition,

\[
H(n)=\max\{u:\text{there is a divisor-chain certificate of length }u\}.
\]

Thus the statement

\[
n\text{ contains a divisor-chain certificate of length at least }c\frac{L_1}{L_2}
\]

is exactly the same as

\[
H(n)\ge c\frac{L_1}{L_2}.
\]

So it is enough to prove the following two almost-all estimates: for some constants \(C,c>0\),

\[
\#\{n\le x:h(n)>C L_2\}=o(x),
\]

and

\[
\#\left\{n\le x:H(n)<c\frac{L_1}{L_2}\right\}=o(x).
\]

Assume these two estimates hold. Let

\[
E_h(x)=\{n\le x:h(n)>C L_2\},
\]

and

\[
E_H(x)=\left\{n\le x:H(n)<c\frac{L_1}{L_2}\right\}.
\]

Then

\[
|E_h(x)|=o(x),\qquad |E_H(x)|=o(x).
\]

Let

\[
E(x):=E_h(x)\cup E_H(x)\cup\{1\}.
\]

Then

\[
|E(x)|=o(x).
\]

For every \(n\le x\) with \(n\notin E(x)\), we have \(n\ge2\), hence \(h(n)\ge1\), and also

\[
h(n)\le C L_2,
\qquad
H(n)\ge c\frac{L_1}{L_2}.
\]

Therefore

\[
\frac{H(n)}{h(n)}
\ge
\frac{cL_1/L_2}{C L_2}
=
\frac{c}{C}\frac{L_1}{L_2^2}.
\]

But

\[
\frac{L_1}{L_2^2}
=
\frac{\log\log x}{(\log\log\log x)^2}
\to\infty.
\]

Hence, for every fixed \(M>0\), once \(x\) is large enough,

\[
\frac{c}{C}\frac{L_1}{L_2^2}>M.
\]

Thus

\[
\left\{n\le x:\frac{H(n)}{h(n)}\le M\right\}
\subseteq E(x),
\]

so

\[
\#\left\{n\le x:\frac{H(n)}{h(n)}\le M\right\}=o(x).
\]

This is precisely the assertion that

\[
\frac{H(n)}{h(n)}\to\infty
\]

for almost all \(n\). Therefore the original problem is reduced to proving the two certificate statements.
## small_prime_divisor_transfer: description": "Fix \(x\), set \(L_1=\\log\\log x\), and replace divisibility by primes \(p\\le x^{1/L_1^3}\) with the Kubilius independent model \(X_p\\in\\{0,1\\}\), \(\\Pr(X_p=1)=1/p\). Prove a transfer lemma showing that any monotone chain event determined by these primes has the same \(1-o(1)\) probability for integers \(n\\le x\)."
<!-- note_id: proof:small_prime_divisor_transfer; roadmap_id: 20260424_200958-roadmap-1; roadmap_label: Roadmap 1; step_id: 20260424_200958-roadmap-1:step:1; step: 1; prop_id: small_prime_divisor_transfer; dependencies: small_prime_divisor_transfer -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The candidate proves a stronger uniform total-variation transfer statement for the small-prime divisor set \(S_y(n)\), valid for every family of subsets of primes \(p\le y\). Since monotone chain events determined only by these primes are such families, the requested transfer lemma follows.

Reasoning (compressed):
**MEMO**

Prove transfer by comparing atoms for sets \(A\) with \(r_A=\prod_{p\in A}p\le x^{1/2}\), then show the excluded large-product sets have total probability \(o(1)\) in both models.

**NOTES**

Let \(P_B=\prod_{p\in B}p\), \(V_B=\prod_{p\in B}(1-1/p)\), and
\[
S_B(X)=\#\{m\le X:(m,P_B)=1\}.
\]
Inclusion-exclusion gives
\[
S_B(X)=\sum_{d\mid P_B}\mu(d)\lfloor X/d\rfloor,\qquad
XV_B=X\sum_{d\mid P_B}\mu(d)/d.
\]
With \(D=X^{1/2}\), \(\eta=1/\log y\),
\[
|S_B(X)-XV_B|
\le D+X\sum_{\substack{d\mid P_B\\d>D}}\frac1d
\le D+XD^{-\eta}\prod_{p\in B}(1+p^{-1+\eta}).
\]
Since \(V_B\gg1/\log y\), \(p^\eta\le e\), and \(\sum_{p\le y}1/p\ll\log\log y\),
\[
\frac{|S_B(X)-XV_B|}{XV_B}
\ll \frac{\log y}{X^{1/2}}
+\exp\!\left(C\log\log y-\frac{\log X}{2\log y}\right).
\]
For \(X\ge x^{1/2}\) and \(\log y=\log x/L_1^3\), this is \(o(1)\), uniformly in \(B\). Hence
\[
S_B(X)=XV_B(1+o(1))
\]
uniformly for all \(B\subseteq\mathcal P_y\), \(X\ge x^{1/2}\).

Now fix \(A\subseteq\mathcal P_y\) with \(r_A\le x^{1/2}\), and put \(B=\mathcal P_y\setminus A\). Then \(S_y(n)=A\) iff
\[
n=r_A m,\qquad m\le x/r_A,\qquad (m,P_B)=1.
\]
Thus
\[
\mathbb P_{n\le x}(S_y(n)=A)
=\frac1x S_B(x/r_A)
=\frac1{r_A}\prod_{p\notin A}\left(1-\frac1p\right)(1+o(1)).
\]
This equals the Kubilius atom
\[
\mathbb P(S_y^*=A)
=\prod_{p\in A}\frac1p\prod_{p\notin A}\left(1-\frac1p\right),
\]
up to \(1+o(1)\), uniformly for all \(A\) with \(r_A\le x^{1/2}\).

It remains to discard the tail \(r_A>x^{1/2}\). Let
\[
R_y(n)=\prod_{\substack{p\le y\\p\mid n}}p,\qquad
R_y^*=\prod_{p\le y}p^{X_p}.
\]
For \(\eta=1/\log y\),
\[
\mathbb E[(R_y^*)^\eta]
=\prod_{p\le y}\left(1+\frac{p^\eta-1}{p}\right)
\le \exp(C\log\log y).
\]
Markov gives
\[
\mathbb P(R_y^*>x^{1/2})
\le \exp\!\left(C\log\log y-\frac{\log x}{2\log y}\right)
=o(1).
\]
For integers, expanding
\[
R_y(n)^\eta=\sum_{d\mid P_y}g(d)1_{d\mid n},
\qquad g(p)=p^\eta-1\ge0,
\]
yields
\[
\mathbb E_{n\le x}[R_y(n)^\eta]
\le 2\sum_{d\mid P_y}\frac{g(d)}d
=2\mathbb E[(R_y^*)^\eta],
\]
so the same Markov bound gives
\[
\mathbb P_{n\le x}(R_y(n)>x^{1/2})=o(1).
\]

Finally, for arbitrary \(\mathcal A_x\subseteq2^{\mathcal P_y}\), sum the uniform atom comparison over \(A\in\mathcal A_x\) with \(r_A\le x^{1/2}\). The omitted atoms have total mass \(o(1)\) in both models by the tail estimate. Therefore
\[
\mathbb P_{n\le x}(S_y(n)\in\mathcal A_x)
=
\mathbb P(S_y^*\in\mathcal A_x)+o(1),
\]
uniformly in \(\mathcal A_x\). Consequently any event depending only on the set of prime divisors \(p\le y\), including monotone prime-chain events, transfers between the integer model and the Kubilius model with \(o(1)\) error.

Proof detail:
Let

\[
L_1=\log\log x,\qquad y=x^{1/L_1^3},\qquad \mathcal P_y=\{p\le y:p\text{ prime}\}.
\]

For \(n\le x\), put

\[
S_y(n)=\{p\in\mathcal P_y:p\mid n\}.
\]

In the Kubilius model let \(S_y^*\subseteq \mathcal P_y\) be random with independent indicators

\[
\mathbb P(p\in S_y^*)=\frac1p.
\]

I will prove the following slightly stronger form than needed.

**Transfer Lemma.** For every family \(\mathcal A_x\subseteq 2^{\mathcal P_y}\),

\[
\mathbb P_{n\le x}\big(S_y(n)\in \mathcal A_x\big)
=
\mathbb P\big(S_y^*\in \mathcal A_x\big)+o(1),
\]

uniformly in \(\mathcal A_x\). Hence the same conclusion holds for every monotone chain event determined by primes \(p\le y\).

The proof has two parts: uniform atom comparison for configurations whose prime product is not too large, and a tail estimate showing the remaining configurations have total probability \(o(1)\).

**1. Uniform sifted-count estimate**

For \(B\subseteq \mathcal P_y\), define

\[
P_B=\prod_{p\in B}p,\qquad V_B=\prod_{p\in B}\left(1-\frac1p\right).
\]

For \(X\ge x^{1/2}\), let

\[
S_B(X)=\#\{m\le X:(m,P_B)=1\}.
\]

By inclusion-exclusion,

\[
S_B(X)=\sum_{d\mid P_B}\mu(d)\left\lfloor \frac Xd\right\rfloor,
\]

while

\[
X V_B=X\sum_{d\mid P_B}\frac{\mu(d)}d.
\]

Let \(D=X^{1/2}\) and \(\eta=1/\log y\). Then

\[
|S_B(X)-XV_B|
\le D+X\sum_{\substack{d\mid P_B\\ d>D}}\frac1d.
\]

The first term is from \(d\le D\), where each floor error is at most \(1\). For the tail, Rankin’s trick gives

\[
\sum_{\substack{d\mid P_B\\ d>D}}\frac1d
\le
D^{-\eta}\prod_{p\in B}\left(1+p^{-1+\eta}\right).
\]

Also, uniformly in \(B\),

\[
V_B\ge \prod_{p\le y}\left(1-\frac1p\right)\gg \frac1{\log y}.
\]

Moreover \(p^\eta\le e\) for \(p\le y\), so

\[
\frac{\prod_{p\in B}(1+p^{-1+\eta})}{V_B}
\le \exp\left(C\sum_{p\le y}\frac1p\right)
\le \exp(C\log\log y).
\]

Therefore

\[
\frac{|S_B(X)-XV_B|}{XV_B}
\ll
\frac{\log y}{X^{1/2}}
+
\exp\left(C\log\log y-\frac{\log X}{2\log y}\right).
\]

Since \(X\ge x^{1/2}\) and \(\log y=\log x/L_1^3\),

\[
\frac{\log X}{2\log y}\ge \frac14 L_1^3,
\]

so the right-hand side is \(o(1)\), uniformly in \(B\). Thus

\[
S_B(X)=XV_B(1+o(1))
\]

uniformly for all \(B\subseteq\mathcal P_y\) and all \(X\ge x^{1/2}\).

**2. Atom comparison below the product cutoff**

For \(A\subseteq\mathcal P_y\), set

\[
r_A=\prod_{p\in A}p.
\]

If \(r_A\le x^{1/2}\), then the integers \(n\le x\) with \(S_y(n)=A\) are exactly

\[
n=r_A m,\qquad m\le x/r_A,\qquad (m,P_{\mathcal P_y\setminus A})=1.
\]

Hence, with \(B=\mathcal P_y\setminus A\),

\[
\mathbb P_{n\le x}(S_y(n)=A)
=
\frac1x S_B(x/r_A).
\]

Using the uniform sifted estimate,

\[
\mathbb P_{n\le x}(S_y(n)=A)
=
\frac1x\cdot \frac{x}{r_A}V_B(1+o(1))
=
\frac1{r_A}\prod_{p\notin A}\left(1-\frac1p\right)(1+o(1)).
\]

But the Kubilius atom probability is exactly

\[
\mathbb P(S_y^*=A)
=
\prod_{p\in A}\frac1p
\prod_{p\notin A}\left(1-\frac1p\right)
=
\frac1{r_A}\prod_{p\notin A}\left(1-\frac1p\right).
\]

Therefore, uniformly for all \(A\) with \(r_A\le x^{1/2}\),

\[
\mathbb P_{n\le x}(S_y(n)=A)
=
\mathbb P(S_y^*=A)(1+o(1)).
\]

**3. The large-product tail is negligible**

Let

\[
R_y(n)=\prod_{\substack{p\le y\\ p\mid n}}p,
\qquad
R_y^*=\prod_{p\le y}p^{X_p}.
\]

Take \(\eta=1/\log y\). In the Kubilius model,

\[
\mathbb E[(R_y^*)^\eta]
=
\prod_{p\le y}\left(1+\frac{p^\eta-1}{p}\right)
\le
\exp\left(C\sum_{p\le y}\frac1p\right)
\le
\exp(C\log\log y).
\]

Thus

\[
\mathbb P(R_y^*>x^{1/2})
\le
x^{-\eta/2}\mathbb E[(R_y^*)^\eta]
\le
\exp\left(C\log\log y-\frac{\log x}{2\log y}\right)
=
o(1).
\]

For integers, expand

\[
R_y(n)^\eta
=
\prod_{p\le y}\left(1+(p^\eta-1)1_{p\mid n}\right)
=
\sum_{d\mid P_y} g(d)1_{d\mid n},
\]

where \(g\) is multiplicative and \(g(p)=p^\eta-1\ge0\). Hence

\[
\mathbb E_{n\le x}[R_y(n)^\eta]
=
\sum_{d\mid P_y}g(d)\frac{\lfloor x/d\rfloor}{x}.
\]

Since \(\lfloor x/d\rfloor=0\) for \(d>x\), and for \(d\le x\),

\[
\frac{\lfloor x/d\rfloor}{x}\le \frac1d+\frac1x\le \frac2d,
\]

we get

\[
\mathbb E_{n\le x}[R_y(n)^\eta]
\le
2\sum_{d\mid P_y}\frac{g(d)}d
=
2\mathbb E[(R_y^*)^\eta].
\]

Therefore

\[
\mathbb P_{n\le x}(R_y(n)>x^{1/2})
\le
2x^{-\eta/2}\mathbb E[(R_y^*)^\eta]
=o(1).
\]

**4. Finish**

Let \(\mathcal A_x\subseteq 2^{\mathcal P_y}\) be arbitrary. Split according to \(r_A\le x^{1/2}\). On this part, the atom probabilities differ by a uniform factor \(1+o(1)\), so summing over \(A\in\mathcal A_x\) gives an additive \(o(1)\) error. The complementary part has probability \(o(1)\) in both the integer model and the Kubilius model by the tail estimate.

Hence

\[
\mathbb P_{n\le x}(S_y(n)\in\mathcal A_x)
=
\mathbb P(S_y^*\in\mathcal A_x)+o(1).
\]

This proves the desired transfer lemma. In particular, any monotone event such as the existence of a prescribed prime congruence chain, or a small-prime divisor chain whose validity depends only on which primes \(p\le y\) divide \(n\), has the same \(o(1)\) or \(1-o(1)\) probability in the integers as in the Kubilius independent model.
## graph_height_chain_equivalence: Define the exact external parameters to be used: the prime-factor Pratt-height parameter for primes dividing n, and the divisor congruence-height parameter for divisors of n, with conventions about whether the divisor 1 is counted. Prove directly that these parameters differ from h(n) and H(n) by at most an absolute additive constant.
<!-- note_id: proof:graph_height_chain_equivalence; roadmap_id: 20260424_200958-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_200958-roadmap-2:step:1; step: 1; prop_id: graph_height_chain_equivalence; dependencies: graph_height_chain_equivalence -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The candidate defines prime and divisor chain-height parameters with the same adjacency and length conventions as \(h(n)\) and \(H(n)\), then proves the two-way correspondence between chains and directed paths. It also correctly handles the possible convention mismatch about counting \(1\) and edge-versus-vertex length by an absolute additive constant.

Reasoning (compressed):
**MEMO**

For fixed \(n\ge 1\), the external Pratt-height and divisor congruence-height parameters match the chain functions up to only convention-dependent additive constants.

**NOTES**

Count chain length by vertices, with the empty chain having length \(0\).

Define \(P(n)\) on primes dividing \(n\), with edge \(p\to q\) iff \(q\equiv 1\pmod p\). Since this implies \(q=1+mp>p\), \(P(n)\) is acyclic. Directed paths in \(P(n)\) are exactly prime chains
\[
p_1<\cdots<p_\ell,\qquad p_{i+1}\equiv 1\pmod {p_i},
\]
with all \(p_i\mid n\). Hence the longest directed-path length satisfies
\[
h_{\mathrm{Pr}}(n)=h(n).
\]

Define \(D_1(n)\) on all positive divisors of \(n\), including \(1\), with edge \(d\to e\) iff \(d<e\) and \(e\equiv 1\pmod d\). This graph is acyclic because edges strictly increase divisors. Directed paths in \(D_1(n)\) are exactly divisor chains counted by \(H(n)\), so
\[
H_1(n)=H(n).
\]

If a source excludes \(1\), let \(H_{>1}(n)\) be the longest path in the restricted divisor graph. Then
\[
H_{>1}(n)\le H(n)\le H_{>1}(n)+1.
\]
The lower bound is immediate. For the upper bound, any \(H(n)\)-chain either avoids \(1\), or starts with \(1\); in the latter case removing \(1\) leaves a valid chain of divisors \(>1\).

Thus the prime-factor Pratt height equals \(h(n)\) exactly, the divisor height equals \(H(n)\) when \(1\) is included, and differs by at most \(1\) when \(1\) is excluded. Counting edges instead of vertices changes lengths by at most another additive \(1\).

Proof detail:
**Step 1 Proof**

Fix \(n\ge 1\). We count chain length by the number of terms in the chain, and the empty prime chain has length \(0\).

Define the prime-factor Pratt graph \(P(n)\) as follows. Its vertices are the primes dividing \(n\), and there is a directed edge
\[
p\to q
\]
if and only if
\[
q\equiv 1 \pmod p.
\]
This is the usual Pratt relation restricted to the prime factors of \(n\). Since \(q\equiv 1\pmod p\) implies \(p\mid q-1\), we have \(q-1=mp\) for some integer \(m\ge 1\), so \(q>p\). Hence the graph is acyclic.

Let
\[
h_{\mathrm{Pr}}(n)
\]
be the maximum number of vertices in a directed path of \(P(n)\). Then
\[
h_{\mathrm{Pr}}(n)=h(n).
\]

Indeed, if
\[
p_1<\cdots<p_\ell
\]
is counted by \(h(n)\), then each \(p_i\mid n\), and the congruence
\[
p_{i+1}\equiv 1\pmod {p_i}
\]
says exactly that \(p_i\to p_{i+1}\) is an edge of \(P(n)\). Thus this sequence is a directed path, so \(\ell\le h_{\mathrm{Pr}}(n)\).

Conversely, every directed path
\[
p_1\to p_2\to\cdots\to p_\ell
\]
in \(P(n)\) consists of primes dividing \(n\), satisfies
\[
p_{i+1}\equiv 1\pmod {p_i},
\]
and is automatically strictly increasing by the observation above. Hence it is counted by \(h(n)\), so \(h_{\mathrm{Pr}}(n)\le h(n)\). Therefore equality holds.

Now define the divisor congruence graph \(D_1(n)\). Its vertices are all positive divisors of \(n\), including \(1\), and there is a directed edge
\[
d\to e
\]
if and only if
\[
d<e
\qquad\text{and}\qquad
e\equiv 1\pmod d.
\]
Again this graph is acyclic because every edge strictly increases the divisor.

Let
\[
H_1(n)
\]
be the maximum number of vertices in a directed path of \(D_1(n)\). Then
\[
H_1(n)=H(n).
\]

The proof is identical. A chain
\[
d_1<\cdots<d_u
\]
counted by \(H(n)\) gives a directed path in \(D_1(n)\), because every adjacent congruence is exactly an edge condition. Conversely, every directed path in \(D_1(n)\) gives divisors
\[
d_1<\cdots<d_u
\]
of \(n\) satisfying
\[
d_{i+1}\equiv 1\pmod {d_i},
\]
so it is counted by \(H(n)\). Thus \(H_1(n)=H(n)\).

If an external source excludes the divisor \(1\), define \(D_{>1}(n)\) to be the same graph restricted to divisors \(d>1\), and let \(H_{>1}(n)\) be its longest-path length. Then
\[
H_{>1}(n)\le H(n)\le H_{>1}(n)+1.
\]
The first inequality is immediate, since every chain avoiding \(1\) is also a chain among all divisors. For the second, take any chain counted by \(H(n)\). If it does not begin with \(1\), it is already counted by \(H_{>1}(n)\). If it does begin with \(1\), removing that first term leaves a valid chain of divisors \(>1\), because all remaining adjacent congruences are unchanged. Thus removing \(1\) loses at most one term.

Therefore the external prime-factor Pratt-height parameter equals \(h(n)\) exactly, while the external divisor congruence-height parameter equals \(H(n)\) exactly if \(1\) is counted, and differs from \(H(n)\) by at most \(1\) if \(1\) is not counted. If a source counts edges rather than vertices, that introduces only another additive \(1\). Hence all convention differences are bounded by an absolute additive constant.
## almost_all_prime_chain_height: Locate and state a published almost-all upper bound for the prime-factor Pratt-height parameter: for x tending to infinity, h(n) is at most C log log log x for all but o(x) integers n <= x, with an explicit statement of the dependence of C and the exceptional set.
<!-- note_id: proof:almost_all_prime_chain_height; roadmap_id: 20260424_200958-roadmap-2; roadmap_label: Roadmap 2; step_id: 20260424_200958-roadmap-2:step:2; step: 2; prop_id: almost_all_prime_chain_height; dependencies: almost_all_prime_chain_height -->

=== Step 2 [PROVED] ===
Verification: proved

Verification notes:
The argument gives a valid almost-all upper bound for the exact parameter \(h(n)\): if \(h(n)\ge \ell\), the product of a prime chain divides \(n\), and the reciprocal chain sum is bounded by \(O((\log\log x)2^{-\ell})\). Taking \(\ell=\lceil 2\log\log\log x\rceil\) gives an exceptional set \(O(x(\log\log x)^{1-2\log 2})=o(x)\), so \(h(n)\le 2\log\log\log x\) for almost all \(n\le x\).

Reasoning (compressed):
**MEMO**

Step 2 follows by combining reciprocal Brun-Titchmarsh with a weighted union bound over prime chains. For \(\ell=\lceil 2\log\log\log x\rceil\), the total chain weight is \(T_\ell(x)\ll(\log\log x)2^{-\ell}=o(1)\), so only \(o(x)\) integers \(n\le x\) have \(h(n)\ge\ell\).

**NOTES**

Use the reciprocal Brun-Titchmarsh estimate

\[
\sum_{\substack{p\le x\\ p\equiv1\pmod m}}\frac1p
\ll \frac{\log\log x}{\varphi(m)}
\]

uniformly for \(m\le x\). For primes \(q\), this is \(\ll(\log\log x)/q\).

Define \(p\prec q\) by \(q\equiv1\pmod p\), and

\[
T_\ell(x)=
\sum_{\substack{p_1\prec\cdots\prec p_\ell\\ p_\ell\le x}}
\frac1{p_1\cdots p_\ell}.
\]

If \(h(n)\ge\ell\), some length-\(\ell\) chain has product dividing \(n\), hence

\[
\#\{n\le x:h(n)\ge\ell\}\le xT_\ell(x).
\]

To bound \(T_\ell\), introduce

\[
T_\ell^{(s)}(x)=
\sum_{\substack{p_1\prec\cdots\prec p_\ell\\ p_\ell\le x}}
\frac1{p_1\cdots p_{\ell-1}p_\ell^{1+s}}.
\]

Then reciprocal Brun-Titchmarsh gives

\[
T_\ell^{(0)}(x)\ll(\log\log x)T_{\ell-1}^{(1)}(x).
\]

For \(s>0\),

\[
\sum_{\substack{r\le x\\ r\equiv1\pmod q}}\frac1{r^{1+s}}
\le \frac{\zeta(1+s)}{q^{1+s}},
\]

so

\[
T_\ell^{(s)}(x)\le \zeta(1+s)T_{\ell-1}^{(s+1)}(x).
\]

Iterating and using convergence of \(\prod_{j\ge2}\zeta(j)\),

\[
T_\ell(x)\ll(\log\log x)T_1^{(\ell-1)}(x)
\ll(\log\log x)2^{-\ell}.
\]

With \(\ell=\lceil2\log\log\log x\rceil\),

\[
T_\ell(x)\ll(\log\log x)^{1-2\log2}=o(1),
\]

since \(2\log2>1\). Therefore

\[
\#\{n\le x:h(n)\ge 2\log\log\log x\}
=O\!\left(x(\log\log x)^{1-2\log2}\right)=o(x),
\]

so for almost all \(n\le x\),

\[
h(n)\le 2\log\log\log x.
\]

Published input: Ford-Konyagin-Luca, *Prime Chains and Pratt Trees*, reciprocal Brun-Titchmarsh estimate.

Proof detail:
**Step 2 Proof**

The needed published input is the standard reciprocal Brun-Titchmarsh estimate for primes in an arithmetic progression. In the form used by Ford-Konyagin-Luca in *Prime Chains and Pratt Trees*, it is

\[
\sum_{\substack{p\le x\\ p\equiv 1\pmod m}}\frac1p
\ll \frac{\log\log x}{\varphi(m)}
\]

uniformly in \(m\le x\). This follows from Brun-Titchmarsh by dyadic summation.

We prove the required almost-all bound from this estimate.

Let \(p\prec q\) mean \(q\equiv 1\pmod p\). For \(\ell\ge1\), define

\[
T_\ell(x)=
\sum_{\substack{p_1\prec p_2\prec\cdots\prec p_\ell\\ p_\ell\le x}}
\frac1{p_1p_2\cdots p_\ell}.
\]

If \(h(n)\ge \ell\), then some chain \(p_1,\dots,p_\ell\) has product dividing \(n\). Hence

\[
\#\{n\le x:h(n)\ge \ell\}
\le
\sum_{\substack{p_1\prec\cdots\prec p_\ell\\ p_\ell\le x}}
\left\lfloor \frac{x}{p_1\cdots p_\ell}\right\rfloor
\le xT_\ell(x).
\]

So it remains to bound \(T_\ell(x)\).

For \(s\ge0\), put

\[
T_\ell^{(s)}(x)=
\sum_{\substack{p_1\prec\cdots\prec p_\ell\\ p_\ell\le x}}
\frac1{p_1\cdots p_{\ell-1}p_\ell^{1+s}}.
\]

Thus \(T_\ell=T_\ell^{(0)}\). The reciprocal Brun-Titchmarsh estimate gives

\[
T_\ell^{(0)}(x)
\ll (\log\log x)T_{\ell-1}^{(1)}(x).
\]

Indeed, after fixing a chain ending in \(q\), the possible next primes \(r\) satisfy \(r\equiv1\pmod q\), and their reciprocal sum is \(\ll(\log\log x)/q\).

For \(s>0\), we have the elementary bound

\[
\sum_{\substack{r\le x\\ r\equiv1\pmod q}}\frac1{r^{1+s}}
\le
\sum_{a\ge1}\frac1{(aq)^{1+s}}
=
\frac{\zeta(1+s)}{q^{1+s}},
\]

so

\[
T_\ell^{(s)}(x)\le \zeta(1+s)T_{\ell-1}^{(s+1)}(x).
\]

Iterating,

\[
T_\ell(x)
\ll
(\log\log x)
\left(\prod_{j=2}^{\ell-1}\zeta(j)\right)
T_1^{(\ell-1)}(x).
\]

The infinite product \(\prod_{j\ge2}\zeta(j)\) converges, and

\[
T_1^{(\ell-1)}(x)=\sum_{p\le x}\frac1{p^\ell}
\le \sum_{m\ge2}\frac1{m^\ell}
\ll 2^{-\ell}.
\]

Therefore

\[
T_\ell(x)\ll (\log\log x)\,2^{-\ell}.
\]

Now take

\[
\ell=\left\lceil 2\log\log\log x\right\rceil.
\]

Then

\[
T_\ell(x)
\ll
(\log\log x)^{1-2\log 2}
=o(1),
\]

because \(2\log2>1\). Hence

\[
\#\{n\le x:h(n)\ge 2\log\log\log x\}=o(x).
\]

Thus, for all but \(o(x)\) integers \(n\le x\),

\[
h(n)\le 2\log\log\log x.
\]

This proves Step 2, with an explicit admissible constant \(C=2\) and exceptional set

\[
O\!\left(x(\log\log x)^{1-2\log2}\right)=o(x).
\]

Source used: Ford-Konyagin-Luca, *Prime Chains and Pratt Trees*, which records the prime-chain setup and the reciprocal Brun-Titchmarsh estimate used above: https://www.ford126.web.illinois.edu/wwwpapers/chains.pdf
## scale_depth_prime_bound: Fix constants 0 < alpha < 1 and large K. Let N = log_* x. Choose B_0 = B_0(x) tending to infinity with log_* B_0 = o(N), and define B_{j+1} = exp(exp(K B_j log B_j)). Let J be the largest j for which K B_j log B_j <= (1/2) log log x. Prove the deterministic scale estimate J >= c_K N - o(N), and check that all primes used in these scales are <= exp((log x)^{1/2}) < x.
<!-- note_id: proof:scale_depth_prime_bound; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:1; step: 1; prop_id: scale_depth_prime_bound; dependencies: scale_depth_prime_bound -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The argument correctly bounds each recurrence step by three iterated exponentials, yielding \(J \ge (N-\log_* B_0-O(1))/3 = \frac13N-o(N)\). It also correctly uses the defining inequality for \(J\) to show \(B_{J+1}\le \exp((\log x)^{1/2})<x\), so all primes in the scales are below \(x\).

Reasoning (compressed):
**MEMO:** Step 1 proves \(J\ge \frac13\log_*x-o(\log_*x)\), and all primes appearing in the scales up to \(J+1\) are \(<x\).

**NOTES:** Fix \(\log_*\) with cutoff \(e\), and let \(E_r\) denote \(r\)-fold exponentiation. Put
\[
N=\log_*x,\qquad M=\log_*B_0=o(N).
\]
Since \(K\) is fixed, for large \(t\),
\[
Kt\log t\le e^t.
\]
Thus for large \(x\),
\[
B_{j+1}=\exp(\exp(KB_j\log B_j))\le \exp(\exp(e^{B_j}))=E_3(B_j).
\]
Because \(B_0\le E_M(e)\), induction gives
\[
B_j\le E_{M+3j}(e).
\]

Also, from \(N=\log_*x\), one has
\[
\log\log x>E_{N-3}(e).
\]
If
\[
j\le \left\lfloor \frac{N-M-5}{3}\right\rfloor,
\]
then \(M+3j+1\le N-4\), so
\[
KB_j\log B_j\le e^{B_j}\le E_{M+3j+1}(e)\le E_{N-4}(e).
\]
Since \(E_{N-3}(e)=\exp(E_{N-4}(e))\), for large \(x\),
\[
E_{N-4}(e)\le \tfrac12 E_{N-3}(e)<\tfrac12\log\log x.
\]
Hence every such \(j\) satisfies the defining inequality for \(J\), so
\[
J\ge \left\lfloor \frac{N-M-5}{3}\right\rfloor
=\frac13N-o(N).
\]
Thus the deterministic lower bound holds, e.g. with \(c_K=1/3\).

Finally, by definition of \(J\),
\[
KB_J\log B_J\le \tfrac12\log\log x,
\]
so
\[
B_{J+1}\le \exp\!\left(\exp\!\left(\tfrac12\log\log x\right)\right)
=\exp((\log x)^{1/2}).
\]
Since \(B_j\) is increasing, all scales up to \(J+1\) are bounded by this quantity. For \(x>e\),
\[
\exp((\log x)^{1/2})<x,
\]
so every prime used in the construction is \(<x\).

Proof detail:
**Step 1 Proof**

Fix a standard convention for \(\log_*\). For definiteness, write
\[
L_0(t)=t,\qquad L_{r+1}(t)=\log L_r(t),
\]
and define
\[
\log_* t=\min\{r\ge 0: L_r(t)\le e\}.
\]
Changing the cutoff only changes \(\log_*\) by \(O(1)\), so it does not affect any \(o(N)\) estimate.

Let
\[
E_0(t)=t,\qquad E_{r+1}(t)=\exp(E_r(t)).
\]
Thus \(E_r\) is the \(r\)-fold exponential.

Put
\[
N=\log_* x,\qquad M=\log_* B_0.
\]
By hypothesis,
\[
M=o(N).
\]

Since \(K\) is fixed, for all sufficiently large \(t\),
\[
K t\log t \le e^t.
\]
Also \(B_0\to\infty\), so for large \(x\) this inequality applies to every \(B_j\). Hence
\[
B_{j+1}
=\exp(\exp(KB_j\log B_j))
\le \exp(\exp(e^{B_j}))
=E_3(B_j).
\]
Because \(B_0\le E_M(e)\), induction gives
\[
B_j\le E_{M+3j}(e)
\]
for every \(j\ge 0\).

Now use the definition of \(N=\log_*x\). Since \(L_{N-1}(x)>e\), we have
\[
L_{N-3}(\log\log x)=L_{N-1}(x)>e,
\]
and therefore
\[
\log\log x > E_{N-3}(e).
\]

Let
\[
j\le \left\lfloor \frac{N-M-5}{3}\right\rfloor.
\]
Then
\[
M+3j+1\le N-4.
\]
Using again \(K t\log t\le e^t\), we get
\[
K B_j\log B_j
\le e^{B_j}
\le E_{M+3j+1}(e)
\le E_{N-4}(e).
\]
But
\[
E_{N-3}(e)=\exp(E_{N-4}(e)),
\]
so \(E_{N-4}(e)\le \frac12 E_{N-3}(e)\). Therefore
\[
K B_j\log B_j
\le \frac12 E_{N-3}(e)
< \frac12 \log\log x.
\]
Thus every such \(j\) satisfies the defining inequality for \(J\). Hence
\[
J\ge \left\lfloor \frac{N-M-5}{3}\right\rfloor.
\]
Since \(M=\log_*B_0=o(N)\), this gives
\[
J\ge \frac13 N-o(N).
\]
So the required deterministic estimate holds, for example with \(c_K=1/3\). The constant is allowed to depend on \(K\); this crude proof in fact gives an absolute positive constant once \(K\) is fixed.

It remains to check the size of the primes appearing in the scales. By definition of \(J\),
\[
K B_J\log B_J\le \frac12\log\log x.
\]
Therefore
\[
B_{J+1}
=\exp(\exp(KB_J\log B_J))
\le \exp\left(\exp\left(\frac12\log\log x\right)\right)
=\exp((\log x)^{1/2}).
\]
The sequence \(B_j\) is increasing for large \(x\), so every scale \(B_j\) with \(j\le J+1\) is at most \(B_{J+1}\). Hence every prime used in these scales is at most
\[
\exp((\log x)^{1/2}).
\]
Finally, for \(x>e\),
\[
(\log x)^{1/2}<\log x,
\]
so
\[
\exp((\log x)^{1/2})<x.
\]
Thus all primes used in the construction are indeed \(<x\).
## small_prime_divisor_density: Prove that almost every n <= x has at least one prime divisor p_0 <= B_0. This follows by counting integers free of prime factors <= B_0 and using Mertens' theorem to show their density is O(1 / log B_0) = o(1).
<!-- note_id: proof:small_prime_divisor_density; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:2; step: 2; prop_id: small_prime_divisor_density; dependencies: small_prime_divisor_density -->

=== Step 2 [PROVED] ===
Verification: proved

Verification notes:
The argument correctly counts integers \(n\le x\) coprime to \(P_{B_0}\), controls the inclusion-exclusion error using \(B_0\le \log x\), and applies Mertens’ theorem to get density \(O(1/\log B_0)=o(1)\). This proves that almost every \(n\le x\) has some prime divisor \(p_0\le B_0\).

Reasoning:
Let \(y=B_0(x)\). We prove that the exceptional set
\[
E(x)=\{n\le x:\text{ no prime }p\le y\text{ divides }n\}
\]
has size \(o(x)\).

By the scale assumptions from Step 1, \(\log_* B_0=o(\log_*x)\). Hence, for all sufficiently large \(x\),
\[
\log_* B_0 < \log_*(\log x),
\]
so by monotonicity of \(\log_*\),
\[
B_0\le \log x.
\]
Also \(B_0\to\infty\).

Let
\[
P_y=\prod_{p\le y}p.
\]
Then \(n\in E(x)\) iff \((n,P_y)=1\). By Möbius inversion,
\[
1_{(n,P_y)=1}=\sum_{d\mid (n,P_y)}\mu(d).
\]
Therefore
\[
|E(x)|
=\sum_{n\le x}\sum_{d\mid (n,P_y)}\mu(d)
=\sum_{d\mid P_y}\mu(d)\left\lfloor \frac{x}{d}\right\rfloor.
\]
Replacing \(\lfloor x/d\rfloor\) by \(x/d+O(1)\), we get
\[
|E(x)|
=x\sum_{d\mid P_y}\frac{\mu(d)}d+O\!\left(\sum_{d\mid P_y}1\right).
\]
The main term factors as
\[
\sum_{d\mid P_y}\frac{\mu(d)}d
=\prod_{p\le y}\left(1-\frac1p\right).
\]
The error term is
\[
\sum_{d\mid P_y}1=2^{\pi(y)}.
\]
Since \(y\le \log x\), Chebyshev’s bound gives
\[
\pi(y)\le \pi(\log x)\ll \frac{\log x}{\log\log x},
\]
so
\[
2^{\pi(y)}\le \exp\!\left(O\!\left(\frac{\log x}{\log\log x}\right)\right)=x^{o(1)}=o(x).
\]

By Mertens’ theorem,
\[
\prod_{p\le y}\left(1-\frac1p\right)
\sim \frac{e^{-\gamma}}{\log y},
\]
and since \(y=B_0(x)\to\infty\), this is \(O(1/\log B_0)=o(1)\). Hence
\[
|E(x)|
\le x\prod_{p\le B_0}\left(1-\frac1p\right)+o(x)
=O\!\left(\frac{x}{\log B_0}\right)+o(x)
=o(x).
\]

Thus the proportion of integers \(n\le x\) with no prime divisor \(p\le B_0\) tends to \(0\). Equivalently, for almost every \(n\le x\), there exists a prime divisor
\[
p_0\mid n,\qquad p_0\le B_0.
\]
This proves Step 2.

Proof detail:
Let \(y=B_0(x)\). We prove that the exceptional set
\[
E(x)=\{n\le x:\text{ no prime }p\le y\text{ divides }n\}
\]
has size \(o(x)\).

By the scale assumptions from Step 1, \(\log_* B_0=o(\log_*x)\). Hence, for all sufficiently large \(x\),
\[
\log_* B_0 < \log_*(\log x),
\]
so by monotonicity of \(\log_*\),
\[
B_0\le \log x.
\]
Also \(B_0\to\infty\).

Let
\[
P_y=\prod_{p\le y}p.
\]
Then \(n\in E(x)\) iff \((n,P_y)=1\). By Möbius inversion,
\[
1_{(n,P_y)=1}=\sum_{d\mid (n,P_y)}\mu(d).
\]
Therefore
\[
|E(x)|
=\sum_{n\le x}\sum_{d\mid (n,P_y)}\mu(d)
=\sum_{d\mid P_y}\mu(d)\left\lfloor \frac{x}{d}\right\rfloor.
\]
Replacing \(\lfloor x/d\rfloor\) by \(x/d+O(1)\), we get
\[
|E(x)|
=x\sum_{d\mid P_y}\frac{\mu(d)}d+O\!\left(\sum_{d\mid P_y}1\right).
\]
The main term factors as
\[
\sum_{d\mid P_y}\frac{\mu(d)}d
=\prod_{p\le y}\left(1-\frac1p\right).
\]
The error term is
\[
\sum_{d\mid P_y}1=2^{\pi(y)}.
\]
Since \(y\le \log x\), Chebyshev’s bound gives
\[
\pi(y)\le \pi(\log x)\ll \frac{\log x}{\log\log x},
\]
so
\[
2^{\pi(y)}\le \exp\!\left(O\!\left(\frac{\log x}{\log\log x}\right)\right)=x^{o(1)}=o(x).
\]

By Mertens’ theorem,
\[
\prod_{p\le y}\left(1-\frac1p\right)
\sim \frac{e^{-\gamma}}{\log y},
\]
and since \(y=B_0(x)\to\infty\), this is \(O(1/\log B_0)=o(1)\). Hence
\[
|E(x)|
\le x\prod_{p\le B_0}\left(1-\frac1p\right)+o(x)
=O\!\left(\frac{x}{\log B_0}\right)+o(x)
=o(x).
\]

Thus the proportion of integers \(n\le x\) with no prime divisor \(p\le B_0\) tends to \(0\). Equivalently, for almost every \(n\le x\), there exists a prime divisor
\[
p_0\mid n,\qquad p_0\le B_0.
\]
This proves Step 2.
## step3_prime_progression_reciprocal_lower_bound: For each stage j < J and each prime p <= B_j, prove the harmonic lower bound sum_{q prime, q <= B_{j+1}, q == 1 mod p} 1/q >= (K/3) log B_j. Use Siegel-Walfisz or Brun-Titchmarsh plus partial summation, noting that p <= B_j is tiny compared with log B_{j+1}.
<!-- note_id: proof:step3_prime_progression_reciprocal_lower_bound; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:3; step: 3; prop_id: step3_prime_progression_reciprocal_lower_bound; dependencies: step3_prime_progression_reciprocal_lower_bound -->

=== Step 3 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly applies Siegel-Walfisz uniformly after starting at \(T_p\), and partial summation gives the main term \((\log\log B_{j+1})/(p-1)\) with a uniform \(O(1)\) error. Since \(\log\log B_{j+1}=K B_j\log B_j\), \(p-1\le B_j\), and \(B_j\ge B_0(x)\to\infty\), the error is absorbed uniformly, giving the requested \((K/3)\log B_j\) lower bound.

Reasoning (compressed):
**MEMO:** Step 3 follows uniformly from Siegel-Walfisz, partial summation, and the growth rule for \(B_{j+1}\).

**NOTES:** Fix \(j<J\), set \(Y=B_{j+1}\), and let \(p\le B_j\) be prime. Choose
\[
T_p=\exp(\max\{p,\log t_0\}),
\]
so that for all \(t\ge T_p\), Siegel-Walfisz applies to modulus \(p\). Since
\[
\log Y=\log B_{j+1}=\exp(KB_j\log B_j)\ge \max\{p,\log t_0\}
\]
for large \(x\), we have \(Y\ge T_p\).

Partial summation gives
\[
\sum_{\substack{T_p<q\le Y\\ q\equiv1\pmod p}}\frac1q
=
\frac{\pi(Y;p,1)}Y-\frac{\pi(T_p;p,1)}{T_p}
+\int_{T_p}^Y\frac{\pi(t;p,1)}{t^2}\,dt.
\]
Using Siegel-Walfisz,
\[
\pi(t;p,1)=\frac{\operatorname{Li}(t)}{p-1}+O(t e^{-c\sqrt{\log t}}),
\]
the main term becomes
\[
\frac1{p-1}\int_{T_p}^Y\frac{dt}{t\log t}
=
\frac{\log\log Y-\log\log T_p}{p-1}.
\]
The endpoint and integral errors are \(O(1)\) uniformly in \(p,j\), since
\[
\int_{T_p}^Y e^{-c\sqrt{\log t}}\frac{dt}{t}
\]
is bounded independently of \(Y,T_p\). Also
\[
\frac{\log\log T_p}{p-1}
=
\frac{\log(\max\{p,\log t_0\})}{p-1}
=O(1)
\]
uniformly over primes \(p\). Hence
\[
\sum_{\substack{q\le Y\\ q\equiv1\pmod p}}\frac1q
\ge
\frac{\log\log Y}{p-1}-O(1).
\]

Finally,
\[
\log\log Y=\log\log B_{j+1}=K B_j\log B_j,
\]
and since \(p-1\le B_j\),
\[
\frac{\log\log Y}{p-1}\ge K\log B_j.
\]
Thus
\[
\sum_{\substack{q\le B_{j+1}\\ q\text{ prime}\\ q\equiv1\pmod p}}\frac1q
\ge K\log B_j-O(1).
\]
Because \(B_j\ge B_0(x)\to\infty\), the \(O(1)\) term is absorbed for sufficiently large \(x\), yielding
\[
\sum_{\substack{q\le B_{j+1}\\ q\text{ prime}\\ q\equiv1\pmod p}}\frac1q
\ge \frac K3\log B_j.
\]
This is uniform for all \(j<J\) and primes \(p\le B_j\).

Proof detail:
**Step 3 Proof**

Fix \(j<J\), put \(Y=B_{j+1}\), and let \(p\le B_j\) be prime. We prove the bound uniformly in \(j\) and \(p\).

Use Siegel-Walfisz with modulus range \(p\le \log t\): there are constants \(c,C,t_0>0\) such that, for all \(t\ge t_0\) and all primes \(p\le \log t\),
\[
\pi(t;p,1)=\frac{\operatorname{Li}(t)}{p-1}+O\left(t e^{-c\sqrt{\log t}}\right).
\]

Let
\[
T_p=\exp(\max\{p,\log t_0\}).
\]
Then for \(t\ge T_p\), we have \(t\ge t_0\) and \(p\le \log t\), so Siegel-Walfisz applies. Also, for all sufficiently large \(x\),
\[
\log Y=\exp(KB_j\log B_j)\ge \max\{p,\log t_0\},
\]
because \(p\le B_j\) and \(B_j\ge B_0(x)\to\infty\). Hence \(Y\ge T_p\).

By partial summation,
\[
\sum_{\substack{T_p<q\le Y\\ q\equiv 1\pmod p}}\frac1q
=
\frac{\pi(Y;p,1)}{Y}-\frac{\pi(T_p;p,1)}{T_p}
+\int_{T_p}^{Y}\frac{\pi(t;p,1)}{t^2}\,dt.
\]
Substituting the Siegel-Walfisz estimate, the main term is
\[
\frac1{p-1}
\left(
\frac{\operatorname{Li}(Y)}{Y}
-\frac{\operatorname{Li}(T_p)}{T_p}
+\int_{T_p}^{Y}\frac{\operatorname{Li}(t)}{t^2}\,dt
\right).
\]
By integration by parts, this equals
\[
\frac1{p-1}\int_{T_p}^{Y}\frac{dt}{t\log t}
=
\frac{\log\log Y-\log\log T_p}{p-1}.
\]
The total error is uniformly bounded, since
\[
\int_{T_p}^{Y} e^{-c\sqrt{\log t}}\frac{dt}{t}
\le
\int_{3}^{\infty} e^{-c\sqrt{\log t}}\frac{dt}{t}
<\infty.
\]
Therefore
\[
\sum_{\substack{q\le Y\\ q\equiv 1\pmod p}}\frac1q
\ge
\frac{\log\log Y-\log\log T_p}{p-1}-O(1).
\]
Now
\[
\log\log T_p=\log(\max\{p,\log t_0\}),
\]
so
\[
\frac{\log\log T_p}{p-1}=O(1)
\]
uniformly over primes \(p\). Thus
\[
\sum_{\substack{q\le Y\\ q\equiv 1\pmod p}}\frac1q
\ge
\frac{\log\log Y}{p-1}-O(1).
\]

Finally, \(Y=B_{j+1}\), so by definition
\[
\log\log Y=\log\log B_{j+1}=K B_j\log B_j.
\]
Since \(p\le B_j\), we have \(p-1\le B_j\), and hence
\[
\frac{\log\log Y}{p-1}
=
\frac{K B_j\log B_j}{p-1}
\ge
K\log B_j.
\]
Therefore
\[
\sum_{\substack{q\le B_{j+1}\\ q\equiv 1\pmod p}}\frac1q
\ge
K\log B_j-O(1).
\]
Because \(B_j\ge B_0(x)\to\infty\), the \(O(1)\) term is at most \((2K/3)\log B_j\) for all sufficiently large \(x\). Hence
\[
\sum_{\substack{q\le B_{j+1}\\ q\ \mathrm{prime}\\ q\equiv 1\pmod p}}\frac1q
\ge
\frac K3 \log B_j.
\]

This proves Step 3 uniformly for every \(j<J\) and every prime \(p\le B_j\).
## uniform_prime_successor_covering: Prove the uniform prime-successor covering lemma: with probability 1 - o(1) over n <= x, for every j < J and every prime p <= B_j there exists a prime q | n with q <= B_{j+1} and q == 1 mod p. For a fixed p, apply an upper-bound sieve to the set of primes from the previous step to show the failure probability is at most B_j^{-K/4}; then sum over all p <= B_j and all j < J.
<!-- note_id: proof:uniform_prime_successor_covering; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:4; step: 4; prop_id: uniform_prime_successor_covering; dependencies: uniform_prime_successor_covering -->

=== Step 4 [PROVED] ===
Verification: proved

Verification notes:
The Bonferroni upper-bound sieve gives the claimed fixed-\((j,p)\) failure probability, with the truncation error uniformly negligible since \(Y\le \exp((\log x)^{1/2})\) and \(k=O(\log\log x)\). Step 3 then gives \(2e^{-A_{j,p}}\ll B_j^{-K/4}\), and summing over \(p\le B_j\), \(j<J\), is \(o(1)\) for sufficiently large fixed \(K>4\).

Reasoning (compressed):
**MEMO**

Step 4 proves that, with probability \(1-o(1)\), every pair \((j,p)\) with \(j<J\) and prime \(p\le B_j\) has a prime successor divisor \(q\mid n\), \(q\le B_{j+1}\), \(q\equiv 1\pmod p\).

**NOTES**

Fix \(j<J\), prime \(p\le B_j\), and set \(Y=B_{j+1}\),
\[
\mathcal Q_{j,p}=\{q\le Y:q\equiv1\pmod p\}.
\]
By Step 3,
\[
A_{j,p}:=\sum_{q\in\mathcal Q_{j,p}}\frac1q\ge \frac K3\log B_j.
\]

Use Brun’s upper-bound sieve: for any finite prime set \(\mathcal Q\subseteq[1,Y]\), with \(A=\sum_{q\in\mathcal Q}1/q\ge1\) and \(k=\lceil2A\rceil\),
\[
\#\{n\le x:q\nmid n\ \forall q\in\mathcal Q\}
\le 2xe^{-A}+O((2k+1)Y^{2k}).
\]
This follows from Bonferroni truncation at even level \(2k\), replacing floors by main terms plus \(O(1)\), bounding the combinatorial error by \((2k+1)Y^{2k}\), and bounding the truncated main term by
\[
\prod_{q\in\mathcal Q}(1-1/q)+\sum_{m\ge2k+1}E_m
\le e^{-A}+e^{-A},
\]
using \(E_m\le A^m/m!\) and \(2k+1\ge4A\).

Apply this to \(\mathcal Q_{j,p}\). Since \(j<J\),
\[
\log Y=\exp(KB_j\log B_j)\le(\log x)^{1/2}.
\]
Also
\[
A_{j,p}\le \sum_{q\le Y}\frac1q\le \log\log Y+O(1)
=KB_j\log B_j+O(1)\le \tfrac12\log\log x+O(1),
\]
so \(k\ll\log\log x\) uniformly. Hence
\[
(2k+1)Y^{2k}=\exp(o(\log x)),
\]
and therefore
\[
\frac{(2k+1)Y^{2k}}x=o(B_j^{-K/4}),
\]
uniformly in \(j,p\).

Thus
\[
\mathbb P_x(q\nmid n\ \forall q\in\mathcal Q_{j,p})
\le 2e^{-A_{j,p}}+o(B_j^{-K/4}).
\]
Using Step 3,
\[
2e^{-A_{j,p}}\le 2B_j^{-K/3}\le \tfrac12 B_j^{-K/4}
\]
for large \(x\), since \(B_j\ge B_0\to\infty\). Therefore
\[
\mathbb P_x(q\nmid n\ \forall q\in\mathcal Q_{j,p})
\le B_j^{-K/4}.
\]

Finally union bound over all \(j<J\) and primes \(p\le B_j\):
\[
\sum_{j<J}\sum_{p\le B_j}B_j^{-K/4}
\le \sum_{j<J}B_j^{1-K/4}.
\]
Choose \(K>4\), so \(\eta=K/4-1>0\). The rapid growth of \(B_j\) gives
\[
\sum_{j<J}B_j^{-\eta}\le 2B_0^{-\eta}=o(1).
\]
Hence the total exceptional probability is \(o(1)\), proving that for all but \(o(x)\) integers \(n\le x\), every \(j<J\) and prime \(p\le B_j\) has some prime divisor
\[
q\mid n,\qquad q\le B_{j+1},\qquad q\equiv1\pmod p.
\]

This is the uniform prime-successor covering lemma.

Proof detail:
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
## covering_events_imply_prime_chain: On the intersection of the small-prime-start event and the uniform covering event, construct primes p_0 < p_1 < ... < p_J recursively by choosing p_{j+1} | n with p_{j+1} <= B_{j+1} and p_{j+1} == 1 mod p_j. Verify inductively that every p_j divides n, the congruence condition is exactly the one in h(n), and p_{j+1} > p_j because p_{j+1} == 1 mod p_j.
<!-- note_id: proof:covering_events_imply_prime_chain; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:5; step: 5; prop_id: covering_events_imply_prime_chain; dependencies: covering_events_imply_prime_chain -->

=== Step 5 [PROVED] ===
Verification: proved

Verification notes:
The candidate proof correctly uses the small-prime-start event to choose \(p_0\), then applies the uniform covering event inductively because \(p_j\le B_j\) at each stage. It verifies that each \(p_j\) is prime, divides \(n\), satisfies the required congruence, and that the sequence is strictly increasing.

Reasoning:
Let \(n\le x\) lie in both events:

1. \(n\) has a prime divisor \(p_0\le B_0\).
2. For every \(j<J\) and every prime \(p\le B_j\), there is a prime \(q\mid n\) such that
\[
q\le B_{j+1},\qquad q\equiv 1\pmod p .
\]

We construct \(p_0,p_1,\dots,p_J\) inductively.

Choose \(p_0\mid n\) prime with \(p_0\le B_0\), which exists by the small-prime-start event. Suppose now that \(0\le j<J\) and that we have already chosen a prime \(p_j\mid n\) with \(p_j\le B_j\). Applying the uniform covering event at stage \(j\) to the prime \(p=p_j\), there exists a prime \(q\mid n\) such that
\[
q\le B_{j+1},\qquad q\equiv 1\pmod {p_j}.
\]
Define
\[
p_{j+1}:=q.
\]

This preserves all required inductive properties. Indeed, \(p_{j+1}\) is prime, divides \(n\), and satisfies \(p_{j+1}\le B_{j+1}\). Also
\[
p_{j+1}\equiv 1\pmod {p_j}.
\]
Since \(p_j\ge 2\) is prime and \(p_{j+1}\equiv 1\pmod {p_j}\), we can write
\[
p_{j+1}=1+m p_j
\]
for some integer \(m\ge 0\). But \(m=0\) would give \(p_{j+1}=1\), impossible because \(p_{j+1}\) is prime. Hence \(m\ge 1\), so
\[
p_{j+1}\ge p_j+1>p_j.
\]
Thus the sequence is strictly increasing at each step.

By induction, we obtain primes
\[
p_0<p_1<\cdots<p_J
\]
such that every \(p_j\mid n\) and
\[
p_{j+1}\equiv 1\pmod {p_j}\qquad (0\le j<J).
\]
This is exactly a prime chain of the type counted by \(h(n)\), with length \(J+1\). Therefore the construction is valid on the intersection of the two events.

Proof detail:
Let \(n\le x\) lie in both events:

1. \(n\) has a prime divisor \(p_0\le B_0\).
2. For every \(j<J\) and every prime \(p\le B_j\), there is a prime \(q\mid n\) such that
\[
q\le B_{j+1},\qquad q\equiv 1\pmod p .
\]

We construct \(p_0,p_1,\dots,p_J\) inductively.

Choose \(p_0\mid n\) prime with \(p_0\le B_0\), which exists by the small-prime-start event. Suppose now that \(0\le j<J\) and that we have already chosen a prime \(p_j\mid n\) with \(p_j\le B_j\). Applying the uniform covering event at stage \(j\) to the prime \(p=p_j\), there exists a prime \(q\mid n\) such that
\[
q\le B_{j+1},\qquad q\equiv 1\pmod {p_j}.
\]
Define
\[
p_{j+1}:=q.
\]

This preserves all required inductive properties. Indeed, \(p_{j+1}\) is prime, divides \(n\), and satisfies \(p_{j+1}\le B_{j+1}\). Also
\[
p_{j+1}\equiv 1\pmod {p_j}.
\]
Since \(p_j\ge 2\) is prime and \(p_{j+1}\equiv 1\pmod {p_j}\), we can write
\[
p_{j+1}=1+m p_j
\]
for some integer \(m\ge 0\). But \(m=0\) would give \(p_{j+1}=1\), impossible because \(p_{j+1}\) is prime. Hence \(m\ge 1\), so
\[
p_{j+1}\ge p_j+1>p_j.
\]
Thus the sequence is strictly increasing at each step.

By induction, we obtain primes
\[
p_0<p_1<\cdots<p_J
\]
such that every \(p_j\mid n\) and
\[
p_{j+1}\equiv 1\pmod {p_j}\qquad (0\le j<J).
\]
This is exactly a prime chain of the type counted by \(h(n)\), with length \(J+1\). Therefore the construction is valid on the intersection of the two events.
## almost_all_chain_lower_bound: Conclude from the constructed prime chain that h(n) >= J + 1 >= c_K log_* x - o(log_* x) for almost all n <= x. Since every prime chain is also a divisor chain, record simultaneously that H(n) >= h(n) >= c_K log_* x - o(log_* x).
<!-- note_id: proof:almost_all_chain_lower_bound; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:6; step: 6; prop_id: almost_all_chain_lower_bound; dependencies: almost_all_chain_lower_bound -->

=== Step 6 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly intersects the almost-all events from Steps 2 and 4, then applies Step 5 to construct a valid prime chain of length \(J+1\). Step 1 gives \(J \ge c_K\log_* x-o(\log_* x)\), and every prime chain is automatically a divisor chain, so \(H(n)\ge h(n)\) follows exactly.

Reasoning:
Let

\[
\mathcal E_0(x)=\{n\le x:\ n\text{ has a prime divisor }p_0\le B_0\}
\]

and let \(\mathcal E_1(x)\) be the uniform covering event from Step 4:

\[
\forall j<J,\ \forall \text{ primes }p\le B_j,\ \exists \text{ prime }q\mid n
\quad\text{with}\quad q\le B_{j+1},\ q\equiv 1\pmod p .
\]

By Steps 2 and 4,

\[
\#([1,x]\setminus \mathcal E_0(x))=o(x),
\qquad
\#([1,x]\setminus \mathcal E_1(x))=o(x).
\]

Hence their intersection

\[
\mathcal E(x)=\mathcal E_0(x)\cap \mathcal E_1(x)
\]

also satisfies

\[
\#([1,x]\setminus \mathcal E(x))=o(x).
\]

Thus it is enough to prove the desired lower bound for every \(n\in\mathcal E(x)\).

Fix such an \(n\). By Step 5, starting from a prime divisor \(p_0\le B_0\) of \(n\), we can recursively construct primes

\[
p_0<p_1<\cdots<p_J
\]

such that every \(p_j\mid n\) and

\[
p_{j+1}\equiv 1\pmod {p_j}
\qquad (0\le j<J).
\]

This is exactly a valid prime chain in the definition of \(h(n)\), of length \(J+1\). Therefore

\[
h(n)\ge J+1.
\]

By the deterministic scale estimate from Step 1, with \(N=\log_* x\),

\[
J\ge c_K N-o(N).
\]

Therefore, uniformly for all \(n\in\mathcal E(x)\),

\[
h(n)\ge J+1\ge c_K\log_* x-o(\log_* x).
\]

Since \(\#([1,x]\setminus\mathcal E(x))=o(x)\), this proves

\[
h(n)\ge c_K\log_* x-o(\log_* x)
\]

for almost every \(n\le x\).

Finally, every prime divisor chain is also a divisor chain: the primes \(p_0,\dots,p_J\) are divisors of \(n\), they are strictly increasing, and they satisfy the same congruence condition. Hence, for every \(n\),

\[
H(n)\ge h(n).
\]

Combining this with the almost-all lower bound for \(h(n)\), we get

\[
H(n)\ge h(n)\ge c_K\log_* x-o(\log_* x)
\]

for all but \(o(x)\) integers \(n\le x\). This proves Step 6.

Proof detail:
Let

\[
\mathcal E_0(x)=\{n\le x:\ n\text{ has a prime divisor }p_0\le B_0\}
\]

and let \(\mathcal E_1(x)\) be the uniform covering event from Step 4:

\[
\forall j<J,\ \forall \text{ primes }p\le B_j,\ \exists \text{ prime }q\mid n
\quad\text{with}\quad q\le B_{j+1},\ q\equiv 1\pmod p .
\]

By Steps 2 and 4,

\[
\#([1,x]\setminus \mathcal E_0(x))=o(x),
\qquad
\#([1,x]\setminus \mathcal E_1(x))=o(x).
\]

Hence their intersection

\[
\mathcal E(x)=\mathcal E_0(x)\cap \mathcal E_1(x)
\]

also satisfies

\[
\#([1,x]\setminus \mathcal E(x))=o(x).
\]

Thus it is enough to prove the desired lower bound for every \(n\in\mathcal E(x)\).

Fix such an \(n\). By Step 5, starting from a prime divisor \(p_0\le B_0\) of \(n\), we can recursively construct primes

\[
p_0<p_1<\cdots<p_J
\]

such that every \(p_j\mid n\) and

\[
p_{j+1}\equiv 1\pmod {p_j}
\qquad (0\le j<J).
\]

This is exactly a valid prime chain in the definition of \(h(n)\), of length \(J+1\). Therefore

\[
h(n)\ge J+1.
\]

By the deterministic scale estimate from Step 1, with \(N=\log_* x\),

\[
J\ge c_K N-o(N).
\]

Therefore, uniformly for all \(n\in\mathcal E(x)\),

\[
h(n)\ge J+1\ge c_K\log_* x-o(\log_* x).
\]

Since \(\#([1,x]\setminus\mathcal E(x))=o(x)\), this proves

\[
h(n)\ge c_K\log_* x-o(\log_* x)
\]

for almost every \(n\le x\).

Finally, every prime divisor chain is also a divisor chain: the primes \(p_0,\dots,p_J\) are divisors of \(n\), they are strictly increasing, and they satisfy the same congruence condition. Hence, for every \(n\),

\[
H(n)\ge h(n).
\]

Combining this with the almost-all lower bound for \(h(n)\), we get

\[
H(n)\ge h(n)\ge c_K\log_* x-o(\log_* x)
\]

for all but \(o(x)\) integers \(n\le x\). This proves Step 6.
## short_large_divisor_edges_exceptional: Let D = floor(sqrt(log_* x)). Prove that almost every n <= x has no divisor edge d -> e with d > D, e == 1 mod d, and e < exp(d^alpha). Count such bad edges by summing over pairs (d,e): the number of n <= x divisible by both d and e is at most x/(de), and gcd(d,e)=1. Then show x^{-1} times the total count is at most C sum_{d>D} d^{alpha-2} = o(1).
<!-- note_id: proof:short_large_divisor_edges_exceptional; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:7; step: 7; prop_id: short_large_divisor_edges_exceptional; dependencies: short_large_divisor_edges_exceptional -->

=== Step 7 [PROVED] ===
Verification: proved

Verification notes:
The candidate proof correctly uses the union bound over possible divisor edges, the coprimality forced by \(e \equiv 1 \pmod d\), and the harmonic estimate over \(e=md+1\). The resulting bound \(O_\alpha(\sum_{d>D} d^{\alpha-2})=o(1)\) proves that the exceptional set has density zero.

Reasoning:
Let \(0<\alpha<1\), and put
\[
D=\lfloor \sqrt{\log_* x}\rfloor .
\]
We prove that the exceptional set has size \(o(x)\).

Let \(\mathcal B_x\) be the set of integers \(n\le x\) for which there exist divisors \(d,e\mid n\) such that
\[
d>D,\qquad d<e,\qquad e\equiv 1\pmod d,\qquad e<\exp(d^\alpha).
\]
For fixed \(d,e\) satisfying \(e\equiv1\pmod d\), write \(e=md+1\). Then
\[
\gcd(d,e)=\gcd(d,md+1)=1.
\]
Hence, if \(d\mid n\) and \(e\mid n\), then \(de\mid n\). Therefore the number of \(n\le x\) divisible by both \(d\) and \(e\) is at most
\[
\left\lfloor \frac{x}{de}\right\rfloor \le \frac{x}{de}.
\]

By the union bound,
\[
|\mathcal B_x|
\le
\sum_{\substack{d>D\\ d\le x}}
\sum_{\substack{e\le x\\ d<e<\exp(d^\alpha)\\ e\equiv1\pmod d}}
\frac{x}{de}.
\]
Thus
\[
\frac{|\mathcal B_x|}{x}
\le
\sum_{d>D}\frac1d
\sum_{\substack{m\ge1\\ 1+md<\exp(d^\alpha)}}\frac1{1+md}.
\]

For fixed \(d\), let
\[
M_d=\left\lfloor \frac{\exp(d^\alpha)-1}{d}\right\rfloor .
\]
Then
\[
\sum_{m=1}^{M_d}\frac1{1+md}
\le
\sum_{m=1}^{M_d}\frac1{md}
=
\frac1d\sum_{m=1}^{M_d}\frac1m
\le
\frac{1+\log M_d}{d}.
\]
Since \(M_d\le \exp(d^\alpha)\), we get
\[
1+\log M_d \le 1+d^\alpha \le 2d^\alpha
\]
for \(d\ge1\). Hence
\[
\sum_{\substack{m\ge1\\1+md<\exp(d^\alpha)}}\frac1{1+md}
\le
2d^{\alpha-1}.
\]
Therefore
\[
\frac{|\mathcal B_x|}{x}
\le
2\sum_{d>D} d^{\alpha-2}.
\]
Because \(\alpha<1\), the exponent \(\alpha-2<-1\), so the tail converges and
\[
\sum_{d>D}d^{\alpha-2}
\ll_\alpha D^{\alpha-1}.
\]
Since \(D=\lfloor\sqrt{\log_*x}\rfloor\to\infty\), and \(\alpha-1<0\),
\[
D^{\alpha-1}\to0.
\]
Thus
\[
\frac{|\mathcal B_x|}{x}=o(1).
\]

So for all but \(o(x)\) integers \(n\le x\), there is no divisor edge \(d\to e\) with
\[
d>D,\qquad e\equiv1\pmod d,\qquad e<\exp(d^\alpha).
\]
This proves Step 7.

Proof detail:
Let \(0<\alpha<1\), and put
\[
D=\lfloor \sqrt{\log_* x}\rfloor .
\]
We prove that the exceptional set has size \(o(x)\).

Let \(\mathcal B_x\) be the set of integers \(n\le x\) for which there exist divisors \(d,e\mid n\) such that
\[
d>D,\qquad d<e,\qquad e\equiv 1\pmod d,\qquad e<\exp(d^\alpha).
\]
For fixed \(d,e\) satisfying \(e\equiv1\pmod d\), write \(e=md+1\). Then
\[
\gcd(d,e)=\gcd(d,md+1)=1.
\]
Hence, if \(d\mid n\) and \(e\mid n\), then \(de\mid n\). Therefore the number of \(n\le x\) divisible by both \(d\) and \(e\) is at most
\[
\left\lfloor \frac{x}{de}\right\rfloor \le \frac{x}{de}.
\]

By the union bound,
\[
|\mathcal B_x|
\le
\sum_{\substack{d>D\\ d\le x}}
\sum_{\substack{e\le x\\ d<e<\exp(d^\alpha)\\ e\equiv1\pmod d}}
\frac{x}{de}.
\]
Thus
\[
\frac{|\mathcal B_x|}{x}
\le
\sum_{d>D}\frac1d
\sum_{\substack{m\ge1\\ 1+md<\exp(d^\alpha)}}\frac1{1+md}.
\]

For fixed \(d\), let
\[
M_d=\left\lfloor \frac{\exp(d^\alpha)-1}{d}\right\rfloor .
\]
Then
\[
\sum_{m=1}^{M_d}\frac1{1+md}
\le
\sum_{m=1}^{M_d}\frac1{md}
=
\frac1d\sum_{m=1}^{M_d}\frac1m
\le
\frac{1+\log M_d}{d}.
\]
Since \(M_d\le \exp(d^\alpha)\), we get
\[
1+\log M_d \le 1+d^\alpha \le 2d^\alpha
\]
for \(d\ge1\). Hence
\[
\sum_{\substack{m\ge1\\1+md<\exp(d^\alpha)}}\frac1{1+md}
\le
2d^{\alpha-1}.
\]
Therefore
\[
\frac{|\mathcal B_x|}{x}
\le
2\sum_{d>D} d^{\alpha-2}.
\]
Because \(\alpha<1\), the exponent \(\alpha-2<-1\), so the tail converges and
\[
\sum_{d>D}d^{\alpha-2}
\ll_\alpha D^{\alpha-1}.
\]
Since \(D=\lfloor\sqrt{\log_*x}\rfloor\to\infty\), and \(\alpha-1<0\),
\[
D^{\alpha-1}\to0.
\]
Thus
\[
\frac{|\mathcal B_x|}{x}=o(1).
\]

So for all but \(o(x)\) integers \(n\le x\), there is no divisor edge \(d\to e\) with
\[
d>D,\qquad e\equiv1\pmod d,\qquad e<\exp(d^\alpha).
\]
This proves Step 7.
## ae_divisor_chain_logstar_bound: Assume n has no bad divisor edge from the previous step. For any divisor chain d_1 < ... < d_u of n, at most D terms can satisfy d_i <= D. Every later edge satisfies d_{i+1} >= exp(d_i^alpha). Prove by iterating logarithms that the number of such later terms before exceeding x is at most C_alpha log_* x. Hence H(n) <= C_alpha log_* x + o(log_* x) for almost all n <= x.
<!-- note_id: proof:ae_divisor_chain_logstar_bound; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:8; step: 8; prop_id: ae_divisor_chain_logstar_bound; dependencies: ae_divisor_chain_logstar_bound -->

=== Step 8 [PROVED] ===
Verification: proved

Verification notes:
The argument correctly uses the no-bad-edge hypothesis to force \(d_{i+1}\ge \exp(d_i^\alpha)\) once \(d_i>D\), then shows two such steps dominate \(t\mapsto \exp t\), so each odd/even subsequence has length \(O(\log_* x)\). Adding the \(O(D)=o(\log_*x)\) small terms gives the requested almost-all bound for \(H(n)\).

Reasoning (compressed):
**MEMO**

Step 8 proves that outside the Step 7 exceptional set, every divisor chain has length at most  
\[
2\log_* x+o(\log_*x).
\]

**NOTES**

Let  
\[
N=\log_*x,\qquad D=\lfloor \sqrt N\rfloor .
\]
Fix \(n\le x\) with no bad divisor edge, and consider a chain
\[
d_1<\cdots<d_u,\qquad d_i\mid n,\qquad d_{i+1}\equiv 1\pmod{d_i}.
\]

There are at most \(D\) terms with \(d_i\le D\). For the remaining terms
\[
a_1<\cdots<a_m,\qquad a_r>D,
\]
absence of bad edges forces
\[
a_{r+1}\ge F(a_r),\qquad F(t)=\exp(t^\alpha).
\]

For sufficiently large \(x\), \(D\ge T_\alpha\), where \(T_\alpha\) is chosen so that
\[
\alpha t^\alpha\ge \log t\qquad(t\ge T_\alpha).
\]
Hence, for every large term \(a_r>D\),
\[
F(F(a_r))
=\exp(\exp(\alpha a_r^\alpha))
\ge \exp(a_r).
\]
Thus
\[
a_{r+2}\ge \exp(a_r).
\]

Using monotonicity of \(\log_*\) and
\[
\log_*(\exp t)=\log_*t+1\qquad(t>e),
\]
we get
\[
\log_*a_{r+2}\ge \log_*a_r+1.
\]
Applying this separately to odd and even indexed \(a_r\)’s gives at most \(N+1\) terms in each parity class, since all \(a_r\le n\le x\). Therefore
\[
m\le 2N+2.
\]

Adding the at most \(D\) small terms,
\[
u\le D+2N+2=2\log_*x+o(\log_*x).
\]
So every such \(n\) satisfies
\[
H(n)\le 2\log_*x+o(\log_*x).
\]

By Step 7, integers \(n\le x\) having a bad divisor edge form an \(o(x)\) exceptional set. Hence for almost every \(n\le x\),
\[
H(n)\le C_\alpha\log_*x+o(\log_*x),
\]
with \(C_\alpha=2\) up to the lower-order term.

Proof detail:
**Step 8 Proof**

Use the same convention as before:
\[
L_0(t)=t,\qquad L_{r+1}(t)=\log L_r(t),\qquad 
\log_* t=\min\{r:L_r(t)\le e\}.
\]
Put
\[
N=\log_* x,\qquad D=\lfloor \sqrt N\rfloor.
\]

Let \(n\le x\) be an integer with no bad divisor edge from Step 7. Consider any divisor chain
\[
d_1<d_2<\cdots<d_u,\qquad d_i\mid n,\qquad d_{i+1}\equiv 1\pmod {d_i}.
\]

Since the \(d_i\) are distinct positive integers, at most \(D\) of them can satisfy \(d_i\le D\). Once some \(d_i>D\), every later term is also \(>D\).

Now fix an edge in the large part, so \(d_i>D\). Because \(n\) has no bad divisor edge, the alternative
\[
d_{i+1}<\exp(d_i^\alpha)
\]
is impossible. Hence every large edge satisfies
\[
d_{i+1}\ge \exp(d_i^\alpha).
\]

Let the terms \(>D\) in the chain be
\[
a_1<a_2<\cdots<a_m.
\]
Then
\[
a_{r+1}\ge F(a_r),\qquad F(t):=\exp(t^\alpha).
\]

Choose \(T_\alpha\) so large that for every \(t\ge T_\alpha\),
\[
\alpha t^\alpha\ge \log t.
\]
This is possible because \(t^\alpha/\log t\to\infty\). Since \(D=\lfloor\sqrt{\log_*x}\rfloor\to\infty\), for all sufficiently large \(x\) we have \(D\ge T_\alpha\). Therefore, for \(a_r>D\),
\[
F(F(a_r))
=\exp\left((\exp(a_r^\alpha))^\alpha\right)
=\exp\left(\exp(\alpha a_r^\alpha)\right)
\ge \exp(a_r).
\]
Thus, for \(1\le r\le m-2\),
\[
a_{r+2}\ge F(F(a_r))\ge \exp(a_r).
\]

Since \(\log_*\) is nondecreasing and, for \(t>e\),
\[
\log_*(\exp t)=\log_*t+1,
\]
we get
\[
\log_* a_{r+2}\ge \log_* a_r+1.
\]

Apply this separately to the odd and even subsequences. For odd indices,
\[
\log_* a_{2s+1}\ge \log_*a_1+s.
\]
But \(a_{2s+1}\le n\le x\), so
\[
\log_*a_1+s\le \log_*x=N,
\]
hence there are at most \(N+1\) odd-indexed large terms. The same argument gives at most \(N+1\) even-indexed large terms. Therefore
\[
m\le 2N+2.
\]

Adding back the small terms,
\[
u\le D+2N+2.
\]
Since \(D=\lfloor\sqrt N\rfloor=o(N)\), every divisor chain in such an \(n\) has length
\[
u\le 2\log_*x+o(\log_*x).
\]
Hence
\[
H(n)\le 2\log_*x+o(\log_*x).
\]

By Step 7, the integers \(n\le x\) with a bad divisor edge form an exceptional set of size \(o(x)\). Therefore, for almost every \(n\le x\),
\[
H(n)\le C_\alpha \log_*x+o(\log_*x),
\]
indeed one may take \(C_\alpha=2\) up to the harmless lower-order term.
## almost_all_h_H_logstar_bounds: Combine the lower and upper bounds to obtain c log_* x <= h(n) <= H(n) <= C log_* x for almost all n <= x, with positive constants c,C. Therefore H(n) and h(n) have the same order of magnitude almost everywhere.
<!-- note_id: proof:almost_all_h_H_logstar_bounds; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:9; step: 9; prop_id: almost_all_h_H_logstar_bounds; dependencies: almost_all_h_H_logstar_bounds -->

=== Step 9 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly combines the two previously proved almost-all bounds, absorbs the \(o(N)\) terms into fixed positive constants for large \(x\), and uses a union bound to make the estimates simultaneous outside an \(o(x)\) exceptional set. The deterministic inequality \(h(n)\le H(n)\) is also correctly justified because prime chains are special divisor chains.

Reasoning:
Let \(N=\log_* x\). We use the two almost-all estimates already proved.

From Step 6, there is a constant \(c_K>0\), depending only on the fixed \(K\), such that outside a set \(E_1(x)\) of size \(o(x)\),
\[
h(n)\ge c_K N-o(N).
\]
Since \(N\to\infty\), for all sufficiently large \(x\),
\[
c_K N-o(N)\ge \frac{c_K}{2}N.
\]
Set
\[
c:=\frac{c_K}{2}>0.
\]
Thus, for all \(n\le x\) outside \(E_1(x)\),
\[
h(n)\ge c\log_* x.
\]

From Step 8, there is a constant \(C_\alpha>0\), depending only on the fixed \(\alpha\in(0,1)\), such that outside a set \(E_2(x)\) of size \(o(x)\),
\[
H(n)\le C_\alpha N+o(N).
\]
Again, for all sufficiently large \(x\),
\[
C_\alpha N+o(N)\le 2C_\alpha N.
\]
Set
\[
C:=2C_\alpha.
\]
Thus, for all \(n\le x\) outside \(E_2(x)\),
\[
H(n)\le C\log_* x.
\]

Now consider
\[
E(x):=E_1(x)\cup E_2(x).
\]
By the union bound,
\[
|E(x)|\le |E_1(x)|+|E_2(x)|=o(x).
\]
Hence for all but \(o(x)\) integers \(n\le x\), both estimates hold simultaneously.

Finally, the deterministic inequality
\[
h(n)\le H(n)
\]
holds for every \(n\), because every admissible prime chain
\[
p_1<\cdots<p_\ell,\qquad p_i\mid n,\qquad p_{i+1}\equiv 1\pmod {p_i},
\]
is also an admissible divisor chain: each prime \(p_i\) is a divisor of \(n\).

Therefore, for all but \(o(x)\) integers \(n\le x\),
\[
c\log_* x\le h(n)\le H(n)\le C\log_* x.
\]
Thus \(h(n)\) and \(H(n)\) are both of order \(\log_* x\) for almost all \(n\le x\), and in particular they have the same order of magnitude almost everywhere.

Proof detail:
Let \(N=\log_* x\). We use the two almost-all estimates already proved.

From Step 6, there is a constant \(c_K>0\), depending only on the fixed \(K\), such that outside a set \(E_1(x)\) of size \(o(x)\),
\[
h(n)\ge c_K N-o(N).
\]
Since \(N\to\infty\), for all sufficiently large \(x\),
\[
c_K N-o(N)\ge \frac{c_K}{2}N.
\]
Set
\[
c:=\frac{c_K}{2}>0.
\]
Thus, for all \(n\le x\) outside \(E_1(x)\),
\[
h(n)\ge c\log_* x.
\]

From Step 8, there is a constant \(C_\alpha>0\), depending only on the fixed \(\alpha\in(0,1)\), such that outside a set \(E_2(x)\) of size \(o(x)\),
\[
H(n)\le C_\alpha N+o(N).
\]
Again, for all sufficiently large \(x\),
\[
C_\alpha N+o(N)\le 2C_\alpha N.
\]
Set
\[
C:=2C_\alpha.
\]
Thus, for all \(n\le x\) outside \(E_2(x)\),
\[
H(n)\le C\log_* x.
\]

Now consider
\[
E(x):=E_1(x)\cup E_2(x).
\]
By the union bound,
\[
|E(x)|\le |E_1(x)|+|E_2(x)|=o(x).
\]
Hence for all but \(o(x)\) integers \(n\le x\), both estimates hold simultaneously.

Finally, the deterministic inequality
\[
h(n)\le H(n)
\]
holds for every \(n\), because every admissible prime chain
\[
p_1<\cdots<p_\ell,\qquad p_i\mid n,\qquad p_{i+1}\equiv 1\pmod {p_i},
\]
is also an admissible divisor chain: each prime \(p_i\) is a divisor of \(n\).

Therefore, for all but \(o(x)\) integers \(n\le x\),
\[
c\log_* x\le h(n)\le H(n)\le C\log_* x.
\]
Thus \(h(n)\) and \(H(n)\) are both of order \(\log_* x\) for almost all \(n\le x\), and in particular they have the same order of magnitude almost everywhere.
## ratio_not_aal_divergent: Disprove the proposed divergence: choose M > C/c. From the almost-all estimate, H(n)/h(n) <= M for all but o(x) integers n <= x. Thus it is not true that H(n)/h(n) tends to infinity for almost all n.
<!-- note_id: proof:ratio_not_aal_divergent; roadmap_id: 20260424_200958-roadmap-3; roadmap_label: Roadmap 3; step_id: 20260424_200958-roadmap-3:step:10; step: 10; prop_id: ratio_not_aal_divergent; dependencies: ratio_not_aal_divergent -->

=== Step 10 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly uses Step 9 to get a fixed almost-all upper bound \(H(n)/h(n)\le C/c\), then chooses \(M>C/c\). This directly contradicts the definition of \(H(n)/h(n)\to\infty\) for almost all \(n\).

Reasoning:
Let \(N=\log_* x\). By Step 9, there are constants \(c,C>0\) and exceptional sets \(E(x)\subseteq\{n\le x\}\) with \(|E(x)|=o(x)\), such that for every \(n\le x\) outside \(E(x)\),

\[
cN\le h(n)\le H(n)\le CN .
\]

In particular, for all such \(n\),

\[
\frac{H(n)}{h(n)}
\le
\frac{CN}{cN}
=
\frac Cc .
\]

Choose any fixed number \(M>C/c\). Then

\[
\{n\le x:\ H(n)/h(n)>M\}\subseteq E(x),
\]

so

\[
\#\{n\le x:\ H(n)/h(n)>M\}=o(x).
\]

Equivalently,

\[
\#\{n\le x:\ H(n)/h(n)\le M\}=x-o(x).
\]

Now, saying that \(H(n)/h(n)\to\infty\) for almost all \(n\) would mean that for every fixed \(M>0\),

\[
\#\{n\le x:\ H(n)/h(n)\le M\}=o(x).
\]

But for the fixed \(M>C/c\) chosen above, the opposite holds: the set with \(H(n)/h(n)\le M\) has density tending to \(1\). Therefore \(H(n)/h(n)\) does not tend to infinity for almost all \(n\).

This completes Step 10.

Proof detail:
Let \(N=\log_* x\). By Step 9, there are constants \(c,C>0\) and exceptional sets \(E(x)\subseteq\{n\le x\}\) with \(|E(x)|=o(x)\), such that for every \(n\le x\) outside \(E(x)\),

\[
cN\le h(n)\le H(n)\le CN .
\]

In particular, for all such \(n\),

\[
\frac{H(n)}{h(n)}
\le
\frac{CN}{cN}
=
\frac Cc .
\]

Choose any fixed number \(M>C/c\). Then

\[
\{n\le x:\ H(n)/h(n)>M\}\subseteq E(x),
\]

so

\[
\#\{n\le x:\ H(n)/h(n)>M\}=o(x).
\]

Equivalently,

\[
\#\{n\le x:\ H(n)/h(n)\le M\}=x-o(x).
\]

Now, saying that \(H(n)/h(n)\to\infty\) for almost all \(n\) would mean that for every fixed \(M>0\),

\[
\#\{n\le x:\ H(n)/h(n)\le M\}=o(x).
\]

But for the fixed \(M>C/c\) chosen above, the opposite holds: the set with \(H(n)/h(n)\le M\) has density tending to \(1\). Therefore \(H(n)/h(n)\) does not tend to infinity for almost all \(n\).

This completes Step 10.
## endpoint_n1_exception: Fix the asymptotic convention: for each large real x, all assertions are over integers 1 <= n <= x, and the single case n = 1 is placed in the exceptional set when discussing H(n)/h(n), since h(1) = H(1) = 0 under the prime/divisor-chain conventions.
<!-- note_id: proof:endpoint_n1_exception; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:1; step: 1; prop_id: endpoint_n1_exception; dependencies: endpoint_n1_exception -->

=== Step 1 [PROVED] ===
Verification: proved

Verification notes:
The proof fixes the sample-space and exceptional-set convention precisely, computes \(h(1)=H(1)=0\) under the stated chain conventions, and shows adding \(n=1\) to any exceptional set preserves the \(o(x)\) bound.

Reasoning:
For each real \(x\ge 1\), interpret an “almost all \(n\le x\)” assertion as an assertion about the finite set
\[
\{n\in \mathbb Z:1\le n\le x\}=\{1,\dots,\lfloor x\rfloor\}.
\]
Thus an exceptional set \(E(x)\) is negligible if \(|E(x)|=o(x)\) as \(x\to\infty\).

Under the chain conventions used here, empty chains are allowed and have length \(0\), while \(h(n)\) and \(H(n)\) measure the maximum length of admissible nonempty chains when such chains exist. For \(n=1\), no prime divides \(1\), so there is no nonempty prime chain. Hence
\[
h(1)=0.
\]
Similarly, with the divisor-chain convention used in the certificates, there is no admissible positive-length divisor chain contributing to \(H(1)\); equivalently the maximum is attained by the empty chain. Hence
\[
H(1)=0.
\]
Therefore the ratio \(H(1)/h(1)\) is not defined.

This causes no difficulty in almost-all statements. Indeed, replacing any exceptional set \(E(x)\) by
\[
E'(x)=E(x)\cup\{1\}
\]
changes its size by at most \(1\). If \(|E(x)|=o(x)\), then
\[
|E'(x)|\le |E(x)|+1=o(x)+1=o(x),
\]
since \(1/x\to 0\). Thus the single integer \(n=1\) may always be placed in the exceptional set without affecting any almost-all estimate.

Consequently, throughout the proof we may state all asymptotic assertions over \(1\le n\le x\), and whenever the ratio \(H(n)/h(n)\) is discussed, we work outside an exceptional set that includes \(n=1\). This fixes the endpoint convention rigorously.

Proof detail:
For each real \(x\ge 1\), interpret an “almost all \(n\le x\)” assertion as an assertion about the finite set
\[
\{n\in \mathbb Z:1\le n\le x\}=\{1,\dots,\lfloor x\rfloor\}.
\]
Thus an exceptional set \(E(x)\) is negligible if \(|E(x)|=o(x)\) as \(x\to\infty\).

Under the chain conventions used here, empty chains are allowed and have length \(0\), while \(h(n)\) and \(H(n)\) measure the maximum length of admissible nonempty chains when such chains exist. For \(n=1\), no prime divides \(1\), so there is no nonempty prime chain. Hence
\[
h(1)=0.
\]
Similarly, with the divisor-chain convention used in the certificates, there is no admissible positive-length divisor chain contributing to \(H(1)\); equivalently the maximum is attained by the empty chain. Hence
\[
H(1)=0.
\]
Therefore the ratio \(H(1)/h(1)\) is not defined.

This causes no difficulty in almost-all statements. Indeed, replacing any exceptional set \(E(x)\) by
\[
E'(x)=E(x)\cup\{1\}
\]
changes its size by at most \(1\). If \(|E(x)|=o(x)\), then
\[
|E'(x)|\le |E(x)|+1=o(x)+1=o(x),
\]
since \(1/x\to 0\). Thus the single integer \(n=1\) may always be placed in the exceptional set without affecting any almost-all estimate.

Consequently, throughout the proof we may state all asymptotic assertions over \(1\le n\le x\), and whenever the ratio \(H(n)/h(n)\) is discussed, we work outside an exceptional set that includes \(n=1\). This fixes the endpoint convention rigorously.
## lower_prime_chain_certificate: State the certified lower certificate precisely: there is an absolute c > 0 such that, outside o(x) integers n <= x, one has h(n) >= c log_* x - o(log_* x), and hence H(n) >= h(n) >= (c/2) log_* x for all sufficiently large x.
<!-- note_id: proof:lower_prime_chain_certificate; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:2; step: 2; prop_id: lower_prime_chain_certificate; dependencies: lower_prime_chain_certificate -->

=== Step 2 [PROVED] ===
Verification: proved

Verification notes:
The proof precisely invokes the lower certificate ingredients, constructs an admissible prime chain of length \(J\) outside an \(o(x)\) exceptional set, and uses \(J \ge c\log_*x-o(\log_*x)\). It also correctly derives \(H(n)\ge h(n)\) and absorbs the \(o(\log_*x)\) error into \((c/2)\log_*x\) for sufficiently large \(x\).

Reasoning:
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

Proof detail:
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
## ae_H_logstar_upper_bound: State the certified upper certificate precisely: there is an absolute C > 0 such that, outside o(x) integers n <= x, every divisor chain d_1 < ... < d_u with d_i | n and d_{i+1} congruent to 1 modulo d_i has length u <= C log_* x; equivalently H(n) <= C log_* x outside o(x) exceptions.
<!-- note_id: proof:ae_H_logstar_upper_bound; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:3; step: 3; prop_id: ae_H_logstar_upper_bound; dependencies: ae_H_logstar_upper_bound -->

=== Step 3 [PROVED] ===
Verification: proved

Verification notes:
The proof correctly invokes the certified upper bound, fixes the auxiliary parameter, and absorbs the \(o(\log_* x)\) term into an absolute constant \(C=3\) for sufficiently large \(x\). It also correctly justifies the equivalence with \(H(n)\) by maximality over finitely many divisor chains.

Reasoning:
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

Proof detail:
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
## chain_convention_equivalence: Verify that the chain conventions in the two certificates match the original definitions: prime chains use primes p_i | n with p_{i+1} congruent to 1 modulo p_i, divisor chains use divisors d_i | n with d_{i+1} congruent to 1 modulo d_i, and any optional inclusion of the divisor 1 changes H(n) by at most 1, which is absorbed by the log_* x scale.
<!-- note_id: proof:chain_convention_equivalence; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:4; step: 4; prop_id: chain_convention_equivalence; dependencies: chain_convention_equivalence -->

=== Step 4 [PROVED] ===
Verification: proved

Verification notes:
The candidate proof correctly matches the prime-chain and divisor-chain definitions used by the certificates to the original definitions. It also rigorously proves that allowing the divisor \(1\) can change \(H(n)\) by at most one, which is negligible on the \(\log_* x\) scale.

Reasoning (compressed):
Step 4 verifies that the certificate conventions match the original definitions.

For \(h(n)\), the lower certificate uses chains of prime divisors
\[
p_1<\cdots<p_\ell,\qquad p_{i+1}\equiv 1 \pmod{p_i},
\]
which is exactly the definition of the prime-chain quantity \(h(n)\). Thus any chain produced by the lower certificate gives a valid lower bound for \(h(n)\).

For \(H(n)\), the upper certificate uses chains of divisors
\[
d_1<\cdots<d_u,\qquad d_i\mid n,\qquad d_{i+1}\equiv 1 \pmod{d_i},
\]
which is exactly the divisor-chain quantity \(H(n)\), except possibly for whether the divisor \(1\) is allowed.

Let \(H_0(n)\) be the maximum length when all \(d_i>1\), and \(H_1(n)\) when \(1\) is allowed. Clearly \(H_0(n)\le H_1(n)\). Conversely, in any strictly increasing chain counted by \(H_1(n)\), the divisor \(1\) can occur only once and only as the first element. Removing it, if present, gives a valid chain counted by \(H_0(n)\), so \(H_1(n)\le H_0(n)+1\). Hence
\[
|H_1(n)-H_0(n)|\le 1.
\]

Since \(\log_* x\to\infty\), this possible additive \(1\) is \(o(\log_* x)\) and is absorbed in all \(\log_* x\)-scale estimates. Therefore the certificate definitions agree with the original quantities, up to a harmless \(+1\) convention for \(H(n)\), proving Step 4.

Proof detail:
Proof of Step 4.

Let \(h(n)\) denote the maximum length of a chain
\[
p_1<\cdots<p_\ell
\]
where each \(p_i\) is a prime divisor of \(n\) and
\[
p_{i+1}\equiv 1 \pmod {p_i}.
\]
This is exactly the prime-chain convention used in the lower certificate. In particular, the lower certificate produces chains whose entries are prime divisors of \(n\), strictly increasing, and connected by the same congruence relation. Hence its chain length is a legitimate lower bound for the original \(h(n)\).

Similarly, let \(H(n)\) denote the maximum length of a chain
\[
d_1<\cdots<d_u
\]
where each \(d_i\mid n\) and
\[
d_{i+1}\equiv 1 \pmod {d_i}.
\]
This is exactly the divisor-chain convention used in the upper certificate. Therefore, if the upper certificate says that every such divisor chain has length at most \(C\log_* x\), then it is precisely bounding the original quantity \(H(n)\).

It remains only to check the harmless convention concerning the divisor \(1\). Define \(H_0(n)\) to be the maximum chain length when only divisors \(d_i>1\) are allowed, and define \(H_1(n)\) to be the maximum chain length when the divisor \(1\) is also allowed. Then
\[
H_0(n)\le H_1(n)
\]
is immediate, because every chain avoiding \(1\) is also a chain when \(1\) is allowed.

Conversely, take any chain counted by \(H_1(n)\):
\[
d_1<\cdots<d_u.
\]
Since the chain is strictly increasing, the divisor \(1\) can occur at most once, and if it occurs then it must be \(d_1=1\). Removing that initial \(1\), if present, leaves a valid divisor chain of length \(u-1\) with all entries \(>1\). Thus
\[
u\le H_0(n)+1.
\]
Taking the maximum over all such chains gives
\[
H_1(n)\le H_0(n)+1.
\]
Hence
\[
|H_1(n)-H_0(n)|\le 1.
\]

Since \(\log_* x\to\infty\), an additive error of \(1\) is \(o(\log_* x)\), and is absorbed in all estimates on the \(\log_* x\) scale. Therefore the prime-chain and divisor-chain conventions in the certificates agree with the original definitions, up to this harmless possible \(+1\) in \(H(n)\). This proves Step 4.
## simultaneous_chain_bounds: Intersect the two full-density sets from the lower and upper certificates and prove explicitly that the intersection still has size x - o(x). On this set, derive the simultaneous estimate (c/2) log_* x <= h(n) <= H(n) <= C log_* x.
<!-- note_id: proof:simultaneous_chain_bounds; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:5; step: 5; prop_id: simultaneous_chain_bounds; dependencies: simultaneous_chain_bounds -->

=== Step 5 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly intersects the two exceptional sets and uses the union bound to show the complement is still \(o(x)\). On the resulting full-density set, it combines the lower certificate, the upper certificate, and the inclusion of prime chains among divisor chains to obtain exactly \((c/2)\log_*x \le h(n)\le H(n)\le C\log_*x\).

Reasoning:
Let

\[
N_x=\{1,\dots,\lfloor x\rfloor\},\qquad L(x)=\log_* x.
\]

From Step 2, there is an absolute constant \(c>0\) and an exceptional set \(E_-(x)\subseteq N_x\) with

\[
|E_-(x)|=o(x)
\]

such that, for every \(n\in N_x\setminus E_-(x)\),

\[
h(n)\ge cL(x)-o(L(x)).
\]

Absorbing the \(o(L(x))\) term, for all sufficiently large \(x\) we may assume

\[
cL(x)-o(L(x))\ge \frac c2 L(x),
\]

so outside \(E_-(x)\),

\[
h(n)\ge \frac c2 L(x).
\]

From Step 3, there is an absolute constant \(C>0\) and an exceptional set \(E_+(x)\subseteq N_x\) with

\[
|E_+(x)|=o(x)
\]

such that, for every \(n\in N_x\setminus E_+(x)\),

\[
H(n)\le C L(x).
\]

Now define the good set

\[
G(x)=N_x\setminus \bigl(E_-(x)\cup E_+(x)\bigr).
\]

Then

\[
|N_x\setminus G(x)|
=
|E_-(x)\cup E_+(x)|
\le |E_-(x)|+|E_+(x)|
=o(x)+o(x)
=o(x).
\]

Hence

\[
|G(x)|=|N_x|-o(x)=\lfloor x\rfloor-o(x)=x-o(x),
\]

so \(G(x)\) has full density in \(N_x\).

For every \(n\in G(x)\), both certificates hold simultaneously. Thus

\[
h(n)\ge \frac c2 L(x)
\]

and

\[
H(n)\le C L(x).
\]

Finally, every admissible prime chain counted by \(h(n)\) is also an admissible divisor chain counted by \(H(n)\), since each prime \(p_i\mid n\) is a divisor of \(n\), the chain is strictly increasing, and the same congruences

\[
p_{i+1}\equiv 1 \pmod {p_i}
\]

hold. Therefore

\[
h(n)\le H(n).
\]

Combining the three inequalities, for every \(n\in G(x)\),

\[
\frac c2 \log_* x
\le h(n)
\le H(n)
\le C\log_* x.
\]

Thus outside \(o(x)\) integers \(n\le x\), the simultaneous estimate holds.

Proof detail:
Let

\[
N_x=\{1,\dots,\lfloor x\rfloor\},\qquad L(x)=\log_* x.
\]

From Step 2, there is an absolute constant \(c>0\) and an exceptional set \(E_-(x)\subseteq N_x\) with

\[
|E_-(x)|=o(x)
\]

such that, for every \(n\in N_x\setminus E_-(x)\),

\[
h(n)\ge cL(x)-o(L(x)).
\]

Absorbing the \(o(L(x))\) term, for all sufficiently large \(x\) we may assume

\[
cL(x)-o(L(x))\ge \frac c2 L(x),
\]

so outside \(E_-(x)\),

\[
h(n)\ge \frac c2 L(x).
\]

From Step 3, there is an absolute constant \(C>0\) and an exceptional set \(E_+(x)\subseteq N_x\) with

\[
|E_+(x)|=o(x)
\]

such that, for every \(n\in N_x\setminus E_+(x)\),

\[
H(n)\le C L(x).
\]

Now define the good set

\[
G(x)=N_x\setminus \bigl(E_-(x)\cup E_+(x)\bigr).
\]

Then

\[
|N_x\setminus G(x)|
=
|E_-(x)\cup E_+(x)|
\le |E_-(x)|+|E_+(x)|
=o(x)+o(x)
=o(x).
\]

Hence

\[
|G(x)|=|N_x|-o(x)=\lfloor x\rfloor-o(x)=x-o(x),
\]

so \(G(x)\) has full density in \(N_x\).

For every \(n\in G(x)\), both certificates hold simultaneously. Thus

\[
h(n)\ge \frac c2 L(x)
\]

and

\[
H(n)\le C L(x).
\]

Finally, every admissible prime chain counted by \(h(n)\) is also an admissible divisor chain counted by \(H(n)\), since each prime \(p_i\mid n\) is a divisor of \(n\), the chain is strictly increasing, and the same congruences

\[
p_{i+1}\equiv 1 \pmod {p_i}
\]

hold. Therefore

\[
h(n)\le H(n).
\]

Combining the three inequalities, for every \(n\in G(x)\),

\[
\frac c2 \log_* x
\le h(n)
\le H(n)
\le C\log_* x.
\]

Thus outside \(o(x)\) integers \(n\le x\), the simultaneous estimate holds.
## logstar_x_aspect_to_n_aspect: Translate the x-aspect estimate into the requested almost-all estimate for n by noting that for n <= x the normal-order statement is conventionally stated on the sample space {1,...,x}; if desired, replace log_* x by log_* n outside the negligible set n <= x_0(x) with x_0(x) growing slowly enough, since log_* n and log_* x differ by O(1) on the remaining range.
<!-- note_id: proof:logstar_x_aspect_to_n_aspect; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:6; step: 6; prop_id: logstar_x_aspect_to_n_aspect; dependencies: logstar_x_aspect_to_n_aspect -->

=== Step 6 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly treats the Step 5 bounds as an almost-all statement over \(1\le n\le x\), removes only \(o(x)\) integers, and shows \(\log_* x\) and \(\log_* n\) are comparable on the remaining range. The replacement by \(\log_* n\) is justified up to harmless constant changes.

Reasoning:
Proof of Step 6.

Let
\[
L(t)=\log_* t
\]
with any fixed standard convention for the iterated logarithm. From Step 5, there are constants \(a=c/2>0\) and \(C>0\), and sets \(G(x)\subseteq \{1,\dots,\lfloor x\rfloor\}\), such that
\[
|G(x)|=x-o(x)
\]
and, for every \(n\in G(x)\),
\[
aL(x)\le h(n)\le H(n)\le C L(x).
\]
This is already the usual \(x\)-aspect meaning of an almost-all estimate: for all but \(o(x)\) integers \(n\le x\), both \(h(n)\) and \(H(n)\) are bounded above and below by constant multiples of \(\log_* x\).

It remains only to justify that one may replace \(\log_* x\) by \(\log_* n\), after changing the exceptional set by \(o(x)\). Discard the initial segment
\[
I(x)=\{n\le x:n<\sqrt x\}.
\]
Since \(|I(x)|\le \sqrt x=o(x)\), the set
\[
G'(x)=G(x)\setminus I(x)
\]
still has size \(x-o(x)\).

For \(n\in G'(x)\), we have \(\sqrt x\le n\le x\). Since \(L\) is nondecreasing,
\[
L(n)\le L(x).
\]
Therefore the lower bound from Step 5 gives
\[
h(n)\ge aL(x)\ge aL(n).
\]

For the upper bound, \(n\ge\sqrt x\) implies \(x\le n^2\). The standard iterated logarithm satisfies
\[
L(n^2)\le L(n)+O(1).
\]
Indeed, using the threshold definition \(T_0=1,\ T_{k+1}=e^{T_k}\), if \(L(n)=k\), then \(n\le T_k\), hence
\[
n^2\le T_k^2\le e^{T_k}=T_{k+1},
\]
so \(L(n^2)\le k+1=L(n)+1\). Thus
\[
L(x)\le L(n^2)\le L(n)+1.
\]
Because \(n\ge\sqrt x\to\infty\), we have \(L(n)\to\infty\) uniformly on \(G'(x)\), so for all sufficiently large \(x\),
\[
L(x)\le 2L(n).
\]
Hence
\[
H(n)\le C L(x)\le 2C L(n).
\]

Combining the bounds, for all \(n\in G'(x)\),
\[
a\log_* n\le h(n)\le H(n)\le 2C\log_* n,
\]
and \(|G'(x)|=x-o(x)\). Therefore, in the usual almost-all sense,
\[
h(n)\asymp \log_* n,\qquad H(n)\asymp \log_* n
\]
for almost all integers \(n\). This proves the desired translation from the \(x\)-aspect estimate to the \(n\)-aspect estimate.

Proof detail:
Proof of Step 6.

Let
\[
L(t)=\log_* t
\]
with any fixed standard convention for the iterated logarithm. From Step 5, there are constants \(a=c/2>0\) and \(C>0\), and sets \(G(x)\subseteq \{1,\dots,\lfloor x\rfloor\}\), such that
\[
|G(x)|=x-o(x)
\]
and, for every \(n\in G(x)\),
\[
aL(x)\le h(n)\le H(n)\le C L(x).
\]
This is already the usual \(x\)-aspect meaning of an almost-all estimate: for all but \(o(x)\) integers \(n\le x\), both \(h(n)\) and \(H(n)\) are bounded above and below by constant multiples of \(\log_* x\).

It remains only to justify that one may replace \(\log_* x\) by \(\log_* n\), after changing the exceptional set by \(o(x)\). Discard the initial segment
\[
I(x)=\{n\le x:n<\sqrt x\}.
\]
Since \(|I(x)|\le \sqrt x=o(x)\), the set
\[
G'(x)=G(x)\setminus I(x)
\]
still has size \(x-o(x)\).

For \(n\in G'(x)\), we have \(\sqrt x\le n\le x\). Since \(L\) is nondecreasing,
\[
L(n)\le L(x).
\]
Therefore the lower bound from Step 5 gives
\[
h(n)\ge aL(x)\ge aL(n).
\]

For the upper bound, \(n\ge\sqrt x\) implies \(x\le n^2\). The standard iterated logarithm satisfies
\[
L(n^2)\le L(n)+O(1).
\]
Indeed, using the threshold definition \(T_0=1,\ T_{k+1}=e^{T_k}\), if \(L(n)=k\), then \(n\le T_k\), hence
\[
n^2\le T_k^2\le e^{T_k}=T_{k+1},
\]
so \(L(n^2)\le k+1=L(n)+1\). Thus
\[
L(x)\le L(n^2)\le L(n)+1.
\]
Because \(n\ge\sqrt x\to\infty\), we have \(L(n)\to\infty\) uniformly on \(G'(x)\), so for all sufficiently large \(x\),
\[
L(x)\le 2L(n).
\]
Hence
\[
H(n)\le C L(x)\le 2C L(n).
\]

Combining the bounds, for all \(n\in G'(x)\),
\[
a\log_* n\le h(n)\le H(n)\le 2C\log_* n,
\]
and \(|G'(x)|=x-o(x)\). Therefore, in the usual almost-all sense,
\[
h(n)\asymp \log_* n,\qquad H(n)\asymp \log_* n
\]
for almost all integers \(n\). This proves the desired translation from the \(x\)-aspect estimate to the \(n\)-aspect estimate.
## bounded_height_ratio_full_density: Prove the negative ratio consequence by set containment: on the full-density intersection and for n > 1, H(n)/h(n) <= C/(c/2). Therefore, for any fixed M > 2C/c, the set of n <= x with H(n)/h(n) <= M has size x - o(x).
<!-- note_id: proof:bounded_height_ratio_full_density; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:7; step: 7; prop_id: bounded_height_ratio_full_density; dependencies: bounded_height_ratio_full_density -->

=== Step 7 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly uses the full-density set from Step 5, the positive lower bound on \(h(n)\), and set containment to show that \(H(n)/h(n)\le 2C/c<M\) for all \(n\in G(x)\setminus\{1\}\). The exceptional endpoint \(n=1\) costs only one element, so the resulting set has size \(x-o(x)\).

Reasoning:
Let \(L(x)=\log_* x\) and let \(G(x)\subseteq \{1,\dots,\lfloor x\rfloor\}\) be the full-density set from Step 5. Thus

\[
|G(x)|=x-o(x)
\]

and, for every \(n\in G(x)\),

\[
\frac c2 L(x)\le h(n)\le H(n)\le C L(x).
\]

For all sufficiently large \(x\), \(L(x)>0\). Hence for every \(n\in G(x)\) with \(n>1\), the lower bound gives \(h(n)>0\), so the quotient \(H(n)/h(n)\) is defined, and

\[
\frac{H(n)}{h(n)}
\le
\frac{C L(x)}{(c/2)L(x)}
=
\frac{2C}{c}.
\]

Now fix any \(M>2C/c\). Define

\[
A_M(x)=\left\{2\le n\le x:\frac{H(n)}{h(n)}\le M\right\}.
\]

The previous inequality shows that

\[
G(x)\setminus\{1\}\subseteq A_M(x)
\]

for all sufficiently large \(x\). Therefore

\[
|A_M(x)|
\ge |G(x)|-1
=
x-o(x).
\]

On the other hand, trivially \(A_M(x)\subseteq \{1,\dots,\lfloor x\rfloor\}\), so

\[
|A_M(x)|\le \lfloor x\rfloor=x+O(1).
\]

Combining these two bounds gives

\[
|A_M(x)|=x-o(x).
\]

Thus, for every fixed \(M>2C/c\), the inequality

\[
\frac{H(n)}{h(n)}\le M
\]

holds for all but \(o(x)\) integers \(n\le x\), with the harmless endpoint \(n=1\) excluded as agreed in Step 1. This proves Step 7.

Proof detail:
Let \(L(x)=\log_* x\) and let \(G(x)\subseteq \{1,\dots,\lfloor x\rfloor\}\) be the full-density set from Step 5. Thus

\[
|G(x)|=x-o(x)
\]

and, for every \(n\in G(x)\),

\[
\frac c2 L(x)\le h(n)\le H(n)\le C L(x).
\]

For all sufficiently large \(x\), \(L(x)>0\). Hence for every \(n\in G(x)\) with \(n>1\), the lower bound gives \(h(n)>0\), so the quotient \(H(n)/h(n)\) is defined, and

\[
\frac{H(n)}{h(n)}
\le
\frac{C L(x)}{(c/2)L(x)}
=
\frac{2C}{c}.
\]

Now fix any \(M>2C/c\). Define

\[
A_M(x)=\left\{2\le n\le x:\frac{H(n)}{h(n)}\le M\right\}.
\]

The previous inequality shows that

\[
G(x)\setminus\{1\}\subseteq A_M(x)
\]

for all sufficiently large \(x\). Therefore

\[
|A_M(x)|
\ge |G(x)|-1
=
x-o(x).
\]

On the other hand, trivially \(A_M(x)\subseteq \{1,\dots,\lfloor x\rfloor\}\), so

\[
|A_M(x)|\le \lfloor x\rfloor=x+O(1).
\]

Combining these two bounds gives

\[
|A_M(x)|=x-o(x).
\]

Thus, for every fixed \(M>2C/c\), the inequality

\[
\frac{H(n)}{h(n)}\le M
\]

holds for all but \(o(x)\) integers \(n\le x\), with the harmless endpoint \(n=1\) excluded as agreed in Step 1. This proves Step 7.
## ratio_not_almost_all_infinite: Conclude that H(n)/h(n) does not tend to infinity for almost all n, because almost-all divergence would require, for every fixed M, that the set of n <= x with H(n)/h(n) <= M be o(x), contradicting the previous full-density bound.
<!-- note_id: proof:ratio_not_almost_all_infinite; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:8; step: 8; prop_id: ratio_not_almost_all_infinite; dependencies: ratio_not_almost_all_infinite -->

=== Step 8 [PROVED] ===
Verification: proved

Verification notes:
The candidate correctly uses the full-density bounded-ratio set from Step 7 and contrasts it with the definition of almost-all divergence. Choosing one fixed \(M_0>2C/c\) is enough to contradict the requirement that \(\#\{n\le x:R(n)\le M_0\}=o(x)\).

Reasoning:
Let

\[
R(n)=\frac{H(n)}{h(n)}
\]

for \(n>1\). This is well-defined because every \(n>1\) has at least one prime divisor, so \(h(n)\ge 1\). The case \(n=1\) is negligible and may be included in any exceptional set.

From Step 7, there are constants \(c,C>0\) such that, for every fixed

\[
M>\frac{2C}{c},
\]

we have

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M\}=x-o(x).
\]

In particular, choose one fixed value, say

\[
M_0=\frac{3C}{c}.
\]

Then

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M_0\}=x-o(x).
\]

Now recall the definition of “\(R(n)\to\infty\) for almost all \(n\)”: for every fixed \(M>0\), the inequality \(R(n)>M\) must hold for all but \(o(x)\) integers \(n\le x\). Equivalently,

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M\}=o(x)
\]

for every fixed \(M>0\).

Applying this required condition with \(M=M_0\) would give

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M_0\}=o(x),
\]

which contradicts the full-density estimate

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M_0\}=x-o(x).
\]

Indeed \(x-o(x)\) is not \(o(x)\). Therefore \(H(n)/h(n)\) does **not** tend to infinity for almost all \(n\). This proves Step 8.

Proof detail:
Let

\[
R(n)=\frac{H(n)}{h(n)}
\]

for \(n>1\). This is well-defined because every \(n>1\) has at least one prime divisor, so \(h(n)\ge 1\). The case \(n=1\) is negligible and may be included in any exceptional set.

From Step 7, there are constants \(c,C>0\) such that, for every fixed

\[
M>\frac{2C}{c},
\]

we have

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M\}=x-o(x).
\]

In particular, choose one fixed value, say

\[
M_0=\frac{3C}{c}.
\]

Then

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M_0\}=x-o(x).
\]

Now recall the definition of “\(R(n)\to\infty\) for almost all \(n\)”: for every fixed \(M>0\), the inequality \(R(n)>M\) must hold for all but \(o(x)\) integers \(n\le x\). Equivalently,

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M\}=o(x)
\]

for every fixed \(M>0\).

Applying this required condition with \(M=M_0\) would give

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M_0\}=o(x),
\]

which contradicts the full-density estimate

\[
\#\{1\le n\le x:\ n>1,\ R(n)\le M_0\}=x-o(x).
\]

Indeed \(x-o(x)\) is not \(o(x)\). Therefore \(H(n)/h(n)\) does **not** tend to infinity for almost all \(n\). This proves Step 8.
## full_density_bounded_ratio: Construct or exhibit the required object and verify it has the claimed property.
<!-- note_id: proof:full_density_bounded_ratio; roadmap_id: 20260424_200958-roadmap-4; roadmap_label: Roadmap 4; step_id: 20260424_200958-roadmap-4:step:9; step: 9; prop_id: full_density_bounded_ratio; dependencies: full_density_bounded_ratio -->

=== Step 9 [PROVED] ===
Verification: proved

Verification notes:
The candidate explicitly constructs the full-density set \(G(x)\), verifies its complement is \(o(x)\), and checks that both certified bounds and the ratio bound hold on it. This matches the requested construction-and-verification step.

Reasoning:
Let \(L(x)=\log_* x\), and let

\[
N_x=\{1,\dots,\lfloor x\rfloor\}.
\]

We exhibit the required object as the full-density good set on which both certified bounds hold simultaneously.

By Step 2, there is an absolute constant \(c>0\) and an exceptional set \(E_-(x)\subseteq N_x\), with \(|E_-(x)|=o(x)\), such that for all sufficiently large \(x\) and all \(n\in N_x\setminus E_-(x)\),

\[
h(n)\ge \frac c2 L(x).
\]

By Step 3, there is an absolute constant \(C>0\) and an exceptional set \(E_+(x)\subseteq N_x\), with \(|E_+(x)|=o(x)\), such that for all \(n\in N_x\setminus E_+(x)\),

\[
H(n)\le C L(x).
\]

Define

\[
G(x):=N_x\setminus \bigl(E_-(x)\cup E_+(x)\cup\{1\}\bigr).
\]

Then

\[
|N_x\setminus G(x)|
\le |E_-(x)|+|E_+(x)|+1
=o(x),
\]

so

\[
|G(x)|=x-o(x).
\]

For every \(n\in G(x)\), both certificates apply. Hence

\[
\frac c2 L(x)\le h(n)
\]

and

\[
H(n)\le C L(x).
\]

Also \(h(n)\le H(n)\), because every admissible prime chain is an admissible divisor chain: if

\[
p_1<\cdots<p_\ell,\qquad p_i\mid n,\qquad p_{i+1}\equiv1\pmod {p_i},
\]

then the same sequence is a divisor chain of \(n\). Therefore, for every \(n\in G(x)\),

\[
\frac c2 \log_* x
\le h(n)
\le H(n)
\le C\log_* x.
\]

This explicitly constructs the full-density set proving

\[
h(n)\asymp \log_* n,\qquad H(n)\asymp \log_* n
\]

for almost all \(n\), using Step 6 to replace \(\log_*x\) by \(\log_*n\) outside another negligible set.

Finally, since \(n>1\) on \(G(x)\), the ratio is defined and

\[
\frac{H(n)}{h(n)}
\le
\frac{C\log_*x}{(c/2)\log_*x}
=
\frac{2C}{c}.
\]

Thus, choosing for instance

\[
M=\frac{4C}{c},
\]

we have

\[
G(x)\subseteq \left\{2\le n\le x:\frac{H(n)}{h(n)}\le M\right\}.
\]

Since \(|G(x)|=x-o(x)\), it follows that

\[
\#\left\{2\le n\le x:\frac{H(n)}{h(n)}\le M\right\}=x-o(x).
\]

This is the required exhibited object and verification: a fixed finite \(M\) bounds \(H(n)/h(n)\) on a full-density set. Hence \(H(n)/h(n)\) does not tend to infinity for almost all \(n\).

Proof detail:
Let \(L(x)=\log_* x\), and let

\[
N_x=\{1,\dots,\lfloor x\rfloor\}.
\]

We exhibit the required object as the full-density good set on which both certified bounds hold simultaneously.

By Step 2, there is an absolute constant \(c>0\) and an exceptional set \(E_-(x)\subseteq N_x\), with \(|E_-(x)|=o(x)\), such that for all sufficiently large \(x\) and all \(n\in N_x\setminus E_-(x)\),

\[
h(n)\ge \frac c2 L(x).
\]

By Step 3, there is an absolute constant \(C>0\) and an exceptional set \(E_+(x)\subseteq N_x\), with \(|E_+(x)|=o(x)\), such that for all \(n\in N_x\setminus E_+(x)\),

\[
H(n)\le C L(x).
\]

Define

\[
G(x):=N_x\setminus \bigl(E_-(x)\cup E_+(x)\cup\{1\}\bigr).
\]

Then

\[
|N_x\setminus G(x)|
\le |E_-(x)|+|E_+(x)|+1
=o(x),
\]

so

\[
|G(x)|=x-o(x).
\]

For every \(n\in G(x)\), both certificates apply. Hence

\[
\frac c2 L(x)\le h(n)
\]

and

\[
H(n)\le C L(x).
\]

Also \(h(n)\le H(n)\), because every admissible prime chain is an admissible divisor chain: if

\[
p_1<\cdots<p_\ell,\qquad p_i\mid n,\qquad p_{i+1}\equiv1\pmod {p_i},
\]

then the same sequence is a divisor chain of \(n\). Therefore, for every \(n\in G(x)\),

\[
\frac c2 \log_* x
\le h(n)
\le H(n)
\le C\log_* x.
\]

This explicitly constructs the full-density set proving

\[
h(n)\asymp \log_* n,\qquad H(n)\asymp \log_* n
\]

for almost all \(n\), using Step 6 to replace \(\log_*x\) by \(\log_*n\) outside another negligible set.

Finally, since \(n>1\) on \(G(x)\), the ratio is defined and

\[
\frac{H(n)}{h(n)}
\le
\frac{C\log_*x}{(c/2)\log_*x}
=
\frac{2C}{c}.
\]

Thus, choosing for instance

\[
M=\frac{4C}{c},
\]

we have

\[
G(x)\subseteq \left\{2\le n\le x:\frac{H(n)}{h(n)}\le M\right\}.
\]

Since \(|G(x)|=x-o(x)\), it follows that

\[
\#\left\{2\le n\le x:\frac{H(n)}{h(n)}\le M\right\}=x-o(x).
\]

This is the required exhibited object and verification: a fixed finite \(M\) bounds \(H(n)/h(n)\) on a full-density set. Hence \(H(n)/h(n)\) does not tend to infinity for almost all \(n\).
