# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
Problem:
Let h(n) be the largest ell such that there is a sequence of primes p_1 < ... < p_ell, all dividing n, with p_{i+1} congruent to 1 modulo p_i for every i. Let H(n) be the largest u such that there is a sequence of divisors d_1 < ... < d_u of n with d_{i+1} congruent to 1 modulo d_i for every i. Estimate h(n) and H(n). Is it true that H(n) / h(n) tends to infinity for almost all n?

Proof notes from all steps:
## reduction_ratio_divergence: Fix x and work with n <= x outside an exceptional set; introduce L1 = log log x, L2 = log log log x, and define the target estimates h(n) = O(L2) and H(n) >= c L1 / L2 for almost all n, which are sufficient to imply H(n) / h(n) -> infinity.
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]
## chain_count_first_moment_bound: For each k, express the expected number of prime chains p_1 < ... < p_k dividing n as a weighted chain sum over primes, with weight approximately 1/(p_1 ... p_k).
[compacted older proof note]
=== Step 2 [PROVED] === Verification: proved [...]
## weighted_chain_extension_bound: Prove an upper bound for the weighted chain sum using Mertens estimates in arithmetic progressions: extending a chain ending at q costs essentially a factor comparable to sum_{r <= x, r ≡ 1 mod q} 1/r.
[compacted older proof note]
=== Step 3 [PROVED] === Verification: proved [...]
## long_prime_chain_upper_tail: Choose k = A L2 with A large and show the expected number of length-k prime chains in n is o(1); conclude by Markov's inequality that h(n) < k for almost all n.
[compacted older proof note]
=== Step 4 [PROVED] === Verification: proved [...]
## many_dense_prime_factor_blocks: Construct many blocks of prime factors of n lying in controlled size ranges, and prove that almost all n have enough primes in each block by the Turan-Kubilius theorem.
[compacted older proof note]
=== Step 5 [PROVED] === Verification: proved [...]
## unit_subset_product_mod_one: For a given divisor d built from earlier blocks, prove a subset-product lemma in the group (Z/dZ)^*: if a later block contains sufficiently many primes coprime to d, then some nonempty subproduct is congruent to 1 modulo d.
[compacted older proof note]
=== Step 6 [PROVED] === Verification: proved [...]
## inductive_divisor_chain_from_blocks: Iteratively choose disjoint prime blocks B_i and define d_{i+1} as a subproduct of primes in B_{i+1} with d_{i+1} ≡ 1 mod d_i, starting from d_1 = 2 when 2 divides n or from the least available prime otherwise.
[compacted older proof note]
=== Step 7 [PROVED] === Verification: proved [...]
## constructed_divisors_form_chain: Verify at each iteration that d_i divides n, the divisors are strictly increasing, and the congruence d_{i+1} ≡ 1 mod d_i holds exactly.
[compacted older proof note]
=== Step 8 [PROVED] === Verification: proved [...]
## boundary_exceptions_for_block_construction: Check the exceptional boundary cases where n lacks the initial small prime or has too few prime factors in early blocks, and show these cases have asymptotic density zero.
[compacted older proof note]
=== Step 9 [PROVED] === Verification: proved [...]
## final_almost_all_ratio_divergence: Combine the upper estimate h(n) = O(L2) and the lower estimate H(n) >= c L1 / L2 to conclude H(n) / h(n) >= c' L1 / L2^2 -> infinity for almost all n.
[compacted older proof note]
=== Step 10 [PROVED] === Verification: proved [...]
## congruence_chains_as_dag_heights: Fix x, put L1 = log log x and L2 = log log log x, and define the prime DAG P(n) with vertices p | n and edge p -> q when p < q and q congruent to 1 mod p, and the divisor DAG D(n) with vertices d | n and edge d -> e when d < e and e congruent to 1 mod d. Verify that h(n) and H(n) are exactly the longest directed path lengths in P(n) and D(n), up to the harmless convention of whether the divisor 1 is counted.
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]
## prime_chain_carmichael_divisibility: Define the Carmichael function lambda and its iterates lambda_0(m)=m, lambda_{j+1}(m)=lambda(lambda_j(m)). Prove the structural implication: if q is a prime divisor of n and there is a prime chain p_1<...<p_k=q with p_{i+1}=1 mod p_i, then p_1 divides lambda_{k-1}(q), hence the existence of a length-k prime chain inside n forces a nested divisibility relation among prime factors of n and iterates of lambda.
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]
## certificate_bounds_imply_ratio_divergence: description": "Fix \(x\), set \(L_1=\\log\\log x\), \(L_2=\\log\\log\\log x\), and replace the original almost-all assertion by two explicit certificate statements: outside \(o(x)\) integers \(n\\le x\), every prime-chain certificate has length at most \(C L_2\), while \(n\) contains a divisor-chain certificate of length at least \(cL_1/L_2\)."
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]
## small_prime_divisor_transfer: description": "Fix \(x\), set \(L_1=\\log\\log x\), and replace divisibility by primes \(p\\le x^{1/L_1^3}\) with the Kubilius independent model \(X_p\\in\\{0,1\\}\), \(\\Pr(X_p=1)=1/p\). Prove a transfer lemma showing that any monotone chain event determined by these primes has the same \(1-o(1)\) probability for integers \(n\\le x\)."
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]
## graph_height_chain_equivalence: Define the exact external parameters to be used: the prime-factor Pratt-height parameter for primes dividing n, and the divisor congruence-height parameter for divisors of n, with conventions about whether the divisor 1 is counted. Prove directly that these parameters differ from h(n) and H(n) by at most an absolute additive constant.
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]
## almost_all_prime_chain_height: Locate and state a published almost-all upper bound for the prime-factor Pratt-height parameter: for x tending to infinity, h(n) is at most C log log log x for all but o(x) integers n <= x, with an explicit statement of the dependence of C and the exceptional set.
[compacted older proof note]
=== Step 2 [PROVED] === Verification: proved [...]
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

Compile a clean, complete, and self-contained proof from these notes. The proof should:
  1. State the theorem clearly
  2. Present all steps in logical order
  3. Ensure no gaps between steps
  4. Use precise mathematical language
  5. Make every cited claim and transition explicit

Write only the proof, no commentary.
