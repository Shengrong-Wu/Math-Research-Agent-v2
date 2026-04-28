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
[compacted older proof note]
=== Step 1 [PROVED] === Verification: proved [...]
## small_prime_divisor_density: Prove that almost every n <= x has at least one prime divisor p_0 <= B_0. This follows by counting integers free of prime factors <= B_0 and using Mertens' theorem to show their density is O(1 / log B_0) = o(1).
[compacted older proof note]
=== Step 2 [PROVED] === Verification: proved [...]
## step3_prime_progression_reciprocal_lower_bound: For each stage j < J and each prime p <= B_j, prove the harmonic lower bound sum_{q prime, q <= B_{j+1}, q == 1 mod p} 1/q >= (K/3) log B_j. Use Siegel-Walfisz or Brun-Titchmarsh plus partial summation, noting that p <= B_j is tiny compared with log B_{j+1}.
[compacted older proof note]
=== Step 3 [PROVED] === Verification: proved [...]
## uniform_prime_successor_covering: Prove the uniform prime-successor covering lemma: with probability 1 - o(1) over n <= x, for every j < J and every prime p <= B_j there exists a prime q | n with q <= B_{j+1} and q == 1 mod p. For a fixed p, apply an upper-bound sieve to the set of primes from the previous step to show the failure probability is at most B_j^{-K/4}; then sum over all p <= B_j and all j < J.
[compacted older proof note]
=== Step 4 [PROVED] === Verification: proved [...]
## covering_events_imply_prime_chain: On the intersection of the small-prime-start event and the uniform covering event, construct primes p_0 < p_1 < ... < p_J recursively by choosing p_{j+1} | n with p_{j+1} <= B_{j+1} and p_{j+1} == 1 mod p_j. Verify inductively that every p_j divides n, the congruence condition is exactly the one in h(n), and p_{j+1} > p_j because p_{j+1} == 1 mod p_j.
[compacted older proof note]
=== Step 5 [PROVED] === Verification: proved [...]
## almost_all_chain_lower_bound: Conclude from the constructed prime chain that h(n) >= J + 1 >= c_K log_* x - o(log_* x) for almost all n <= x. Since every prime chain is also a divisor chain, record simultaneously that H(n) >= h(n) >= c_K log_* x - o(log_* x).
[compacted older proof note]
=== Step 6 [PROVED] === Verification: proved [...]
## short_large_divisor_edges_exceptional: Let D = floor(sqrt(log_* x)). Prove that almost every n <= x has no divisor edge d -> e with d > D, e == 1 mod d, and e < exp(d^alpha). Count such bad edges by summing over pairs (d,e): the number of n <= x divisible by both d and e is at most x/(de), and gcd(d,e)=1. Then show x^{-1} times the total count is at most C sum_{d>D} d^{alpha-2} = o(1).
[compacted older proof note]
=== Step 7 [PROVED] === Verification: proved [...]
## ae_divisor_chain_logstar_bound: Assume n has no bad divisor edge from the previous step. For any divisor chain d_1 < ... < d_u of n, at most D terms can satisfy d_i <= D. Every later edge satisfies d_{i+1} >= exp(d_i^alpha). Prove by iterating logarithms that the number of such later terms before exceeding x is at most C_alpha log_* x. Hence H(n) <= C_alpha log_* x + o(log_* x) for almost all n <= x.
[compacted older proof note]
=== Step 8 [PROVED] === Verification: proved [...]
## almost_all_h_H_logstar_bounds: Combine the lower and upper bounds to obtain c log_* x <= h(n) <= H(n) <= C log_* x for almost all n <= x, with positive constants c,C. Therefore H(n) and h(n) have the same order of magnitude almost everywhere.
[compacted older proof note]
=== Step 9 [PROVED] === Verification: proved [...]
## ratio_not_aal_divergent: Disprove the proposed divergence: choose M > C/c. From the almost-all estimate, H(n)/h(n) <= M for all but o(x) integers n <= x. Thus it is not true that H(n)/h(n) tends to infinity for almost all n.
[compacted older proof note]
=== Step 10 [PROVED] === Verification: proved [...]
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

Compile a clean, complete, and self-contained proof from these notes. The proof should:
  1. State the theorem clearly
  2. Present all steps in logical order
  3. Ensure no gaps between steps
  4. Use precise mathematical language
  5. Make every cited claim and transition explicit

Write only the proof, no commentary.
