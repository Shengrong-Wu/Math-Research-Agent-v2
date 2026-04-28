# Role
step_reviewer

# System Prompt
You are a Step Review Agent in a mathematical proof system. You are intentionally blind to the proof-development transcript. Your job is to independently check whether one proposed step proof rigorously proves the exact requested step from the explicit context provided in the prompt. Be precise, skeptical, and concise.

# Current User Prompt
Independently review this proposed proof step.

Problem:
Let h(n) be the largest ell such that there is a sequence of primes p_1 < ... < p_ell, all dividing n, with p_{i+1} congruent to 1 modulo p_i for every i. Let H(n) be the largest u such that there is a sequence of divisors d_1 < ... < d_u of n with d_{i+1} congruent to 1 modulo d_i for every i. Estimate h(n) and H(n). Is it true that H(n) / h(n) tends to infinity for almost all n?

Roadmap summary:
Literature-reduction and theorem-comparison paradigm: identify h(n) and H(n) with two established chain-height parameters from known results on prime-factor posets and practical congruence divisors, then reduce the requested almost-all ratio statement to importing sharp published normal-order bounds rather than rebuilding the estimates from first principles.
Step 1: Define the exact external parameters to be used: the prime-factor Pratt-height parameter for primes dividing n, and the divisor congruence-height parameter for divisors of n, with conventions about whether the divisor 1 is counted. Prove directly that these parameters differ from h(n) and H(n) by at most an absolute additive constant. [PROVED]
Step 2: Locate and state a published almost-all upper bound for the prime-factor Pratt-height parameter: for x tending to infinity, h(n) is at most C log log log x for all but o(x) integers n <= x, with an explicit statement of the dependence of C and the exceptional set. [PROVED]
Step 3: Verify that the hypotheses and notation of the published prime-height theorem exactly cover the present parameter: primes must be required to divide n itself, congruences must be p_{i+1} ≡ 1 mod p_i, and the theorem must be uniform over all n <= x rather than only over primes or special integers. [UNPROVED]
Step 4: Locate and state a published almost-all lower bound for the divisor congruence-height parameter: for some c > 0, H(n) is at least c log log x / log log log x for all but o(x) integers n <= x. [UNPROVED]
Step 5: Verify that the published divisor-height theorem constructs actual divisors d_1 < ... < d_u of the same integer n and not merely residues, abstract products, or divisors of related auxiliary integers. Check explicitly that every constructed d_i divides n and every congruence d_{i+1} ≡ 1 mod d_i is part of the theorem's conclusion. [UNPROVED]
Step 6: Handle all convention mismatches: if the external H-parameter counts d_1 = 1 or allows non-strict inequalities, prove that removing or adjusting finitely many terms changes H(n) by O(1), which is negligible compared with log log x / log log log x. [UNPROVED]
Step 7: Combine the two imported almost-all estimates by intersecting their full-density sets: outside o(x) integers n <= x, both h(n) <= C log log log x and H(n) >= c log log x / log log log x hold simultaneously. [UNPROVED]
Step 8: Derive the ratio conclusion explicitly: on the common full-density set, H(n) / h(n) >= (c/C) log log x / (log log log x)^2, which tends to infinity. Conclude that H(n)/h(n) tends to infinity for almost all n. [UNPROVED]
Step 9: State the resulting estimates in the original variables n rather than x: for almost all n, h(n) = O(log log log n) and H(n) >= c log log n / log log log n, with any additive convention errors absorbed. [UNPROVED]
Step 10: Combine the proved ingredients to derive the exact original theorem statement. [UNPROVED]

Explicit context from previously accepted steps:
Established premises from verified checkpoint steps:
- Step 1: Define the exact external parameters to be used: the prime-factor Pratt-height parameter for primes dividing n, and the divisor congruence-height parameter for divisors of n, with conventions about whether the divisor 1 is counted. Prove directly that these parameters differ from h(n) and H(n) by at most an absolute additive constant.
  Proof summary: **Step 1 Proof**

Fix \(n\ge 1\). We count chain length by the number of terms in the chain, and the empty prime chain has length \(0\).

Define the prime-factor Pratt graph \(P(n)\) as follows. Its vertices are the primes dividing \(n\), a
- Step 2: Locate and state a published almost-all upper bound for the prime-factor Pratt-height parameter: for x tending to infinity, h(n) is at most C log log log x for all but o(x) integers n <= x, with an explicit statement of the dependence of C and the exceptional set.
  Proof summary: **Step 2 Proof**

The needed published input is the standard reciprocal Brun-Titchmarsh estimate for primes in an arithmetic progression. In the form used by Ford-Konyagin-Luca in *Prime Chains and Pratt Trees*, it is

\[
\sum_{\substack{p\

Relevant prior memory:
## Frontier
- active step: Step 3: Verify that the hypotheses and notation of the published prime-height theorem exactly cover the present parameter: primes must be required to divide n itself, congruences must be p_{i+1} ≡ 1 mod p_i, and the theorem must be uniform over all n <= x rather than only over primes or special integers.
- next steps: 3, 4, 5
- open obligations: final_target_link
- needed proof keys: almost_all_prime_chain_height, congruence_chains_as_dag_heights, graph_height_chain_equivalence, certificate_bounds_imply_ratio_divergence
- blockers:
  - [STAGNATION] Roadmap 3
  - [LOGICAL_GAP] obligations": [
  - [LOGICAL_GAP] Prove the converse structural lemma for prime chains up to harmless endpoint losses: if p divides lambda_j(q) through a chain of prime factors selected at each lambda-preimage level, then one obtains
  - [LOGICAL_GAP] Prove the typical arithmetic input outside o(x) integers n <= x: Omega(n) = (1 + o(1))L1, tau(n) <= exp((log 2 + o(1))L1), prime powers affect neither prime paths nor the planned squarefree divisor-pa

## Theorem Obligations
- boundary_or_small_cases [covered] :: Handle the boundary, degenerate, or small cases explicitly. steps=1 claims=reduction_ratio_divergence,weighted_chain_extension_bound,unit_subset_product_mod_one,congruence_chains_as_dag_heights
- existence_or_construction [covered] :: Construct or exhibit the required object and verify it works. steps=1 claims=reduction_ratio_divergence,long_prime_chain_upper_tail,many_dense_prime_factor_blocks,congruence_chains_as_dag_heights
- final_target_link [open] :: Combine intermediate claims into the exact original theorem. claims=inductive_divisor_chain_from_blocks,constructed_divisors_form_chain,boundary_exceptions_for_block_construction,final_almost_all_ratio_divergence
- necessary_direction [covered] :: Derive the necessary direction / constraints from the hypothesis. steps=1,2 claims=reduction_ratio_divergence,chain_count_first_moment_bound,weighted_chain_extension_bound,congruence_chains_as_dag_heights
- sufficiency_direction [covered] :: Prove the sufficiency or converse direction. steps=1 claims=reduction_ratio_divergence,many_dense_prime_factor_blocks,unit_subset_product_mod_one,congruence_chains_as_dag_heights

## Proof Index
- almost_all_prime_chain_height [trusted] note=almost_all_prime_chain_height
  If \(h(n)\) is the maximum length of a prime chain \(p_1\prec\cdots\prec p_\ell\) with \(p_i\prec p_{i+1}\iff p_{i+1}\equiv1\pmod{p_i}\) and \(p_1\cdots p_\ell\mid n\), then \(\...
- certificate_bounds_imply_ratio_divergence [trusted] note=certificate_bounds_imply_ratio_divergence
  Prime-chain and divisor-chain certificates have maximal lengths \(h(n)\) and \(H(n)\), respectively; if for some \(C,c>0\), \(\#\{n\le x:h(n)>CL_2\}=o(x)\) and \(\#\{n\le x:H(n)...
- congruence_chains_as_dag_heights [trusted] note=congruence_chains_as_dag_heights
  For \(P(n)\) the DAG on primes \(p\mid n\) with edge \(p\to q\) iff \(p<q\) and \(q\equiv1\pmod p\), and \(D(n)\) the DAG on divisors \(d\mid n\) with edge \(d\to e\) iff \(d<e\...
- graph_height_chain_equivalence [trusted] note=graph_height_chain_equivalence
  For every \(n\ge1\), the longest directed vertex-path length in the prime-factor Pratt graph \(P(n)\) equals \(h(n)\), and the longest directed vertex-path length in the divisor...

## Worker Retrieval
- strategy: Literature-reduction and theorem-comparison paradigm: identify h(n) and H(n) with two established chain-height parameters from known results on prime-factor posets and practical congruence divisors, then reduce the requested almost-all ratio statement to importing sharp published normal-order bounds rather than rebuilding the estimates from first principles. [proposed, attempt 2]
  note: Define the exact external parameters to be used: the prime-factor Pratt-height parameter for primes dividing n, and the divisor congruence-height parameter for divisors of n, with conventions about whether the divisor 1 is counted. Prove directly that these parameters differ from h(n) and H(n) by at most an absolute ad
- obstruction: Prove the typical arithmetic input outside o(x) integers n <= x: Omega(n) = (1 + o(1))L1, tau(n) <= exp((log 2 + o(1))L1), prime powers affect neither prime paths nor the planned squarefree divisor-path construction by more than O(1), and the required prime-divisor counts in residue classes hold uniformly for all moduli appearing later. [suspect, attempt 3]
  note: The candidate proves the standard normal-order bounds for \(\Omega(n)\) and \(\tau(n)\), and explains that prime powers are irrelevant for prime paths and squarefree lower-bound constructions. It does not prove the requested uniform residue-class estimates for later moduli, so it does not establish the exact Step 2.
- obstruction: Prove the converse structural lemma for prime chains up to harmless endpoint losses: if p divides lambda_j(q) through a chain of prime factors selected at each lambda-preimage level, then one obtains primes p=p_0<p_1<...<p_j=q with p_{i+1}=1 mod p_i, except for repeated-prime and prime-power exceptional configurations that can be bounded separately. [suspect, attempt 4]
  note: The argument proves that a *selected* Carmichael preimage branch yields a shorter genuine prime chain after deleting repeated-prime steps. It does not prove the exact requested length-\(j\) chain \(p=p_0<\cdots<p_j=q\), nor does it actually bound the repeated-prime/prime-power exceptional configurations separately.
- obstruction: Fix x, work outside an exceptional set of o(x) integers n<=x, and reduce both h(n) and H(n) to chains using only squarefree divisors with all prime factors <=x^{o(1)}; prove that discarded large prime powers and very large prime factors cannot change either chain length by more than o(log_* x). [suspect, attempt 2]
  note: The candidate does not prove the requested two-sided reduction for both \(h(n)\) and \(H(n)\). It only justifies the truncation for \(h(n)\) and notes that squarefree \(Y\)-smooth divisors suffice for lower bounds on \(H(n)\); the example shows deletion can break a chain, but does not prove the almost-all reduction for
- claim: If \(d\ge1\) and \(B\) is a set of at least \(\varphi(d)\) primes all coprime to \(d\), then some nonempty \(S\subseteq B\) satisfies \(\prod_{r\in S}r\equiv1\pmod d\); in particular, if \(d\) uses only primes from earlier disjoint blocks and a later block \(B\mid n\) has \(|B|\ge\varphi(d)\), then \(n\) has a divisor \(e=\prod_{r\in S}r\equiv1\pmod d\). [suspect, attempt 1]
  proof key: unit_subset_product_mod_one
  note: unit_subset_product_mod_one recorded from Roadmap 1, step 6
- claim: Given \(n\), an initial divisor \(d_1\mid n\), and disjoint later prime-divisor blocks \(B_2,\dots,B_u\) whose primes are outside the prime factors already used, if \(|B_{i+1}|\ge\varphi(d_i)\) at each stage, then one can choose nonempty \(S_{i+1}\subseteq B_{i+1}\) and set \(d_{i+1}=\prod_{p\in S_{i+1}}p\mid n\) so that \(d_{i+1}\equiv1\pmod{d_i}\) for all \(i\); monotonicity \(d_i<d_{i+1}\) is not included. [suspect, attempt 1]
  proof key: inductive_divisor_chain_from_blocks
  note: inductive_divisor_chain_from_blocks recorded from Roadmap 1, step 7
- claim: If \(h(n)\) is the maximum length of a prime chain \(p_1\prec\cdots\prec p_\ell\) with \(p_i\prec p_{i+1}\iff p_{i+1}\equiv1\pmod{p_i}\) and \(p_1\cdots p_\ell\mid n\), then \(\#\{n\le x:h(n)\ge 2\log\log\log x\}=O(x(\log\log x)^{1-2\log2})=o(x)\); hence \(h(n)\le 2\log\log\log x\) for all but \(o(x)\) integers \(n\le x\). [argued, attempt 2]
  proof key: almost_all_prime_chain_height
  note: almost_all_prime_chain_height recorded from Roadmap 2, step 2
- strategy: description": "Fix \(x\), set \(L_1=\\log\\log x\), and replace divisibility by primes \(p\\le x^{1/L_1^3}\) with the Kubilius independent model \(X_p\\in\\{0,1\\}\), \(\\Pr(X_p=1)=1/p\). Prove a transfer lemma showing that any monotone chain event determined by these primes has the same \(1-o(1)\) probability for integers \(n\\le x\)." [proposed, attempt 1]
  note: description": "Fix \(x\), set \(L_1=\\log\\log x\), and replace divisibility by primes \(p\\le x^{1/L_1^3}\) with the Kubilius independent model \(X_p\\in\\{0,1\\}\), \(\\Pr(X_p=1)=1/p\). Prove a transfer lemma showing that any monotone chain event determined by these primes has the same \(1-o(1)\) probability for inte

## Nearby Dependencies
- obstruction_2_1_2 --refutes--> strategy_20260424_161103-roadmap-2
- obstruction_3_2_3 --refutes--> strategy_20260424_161103-roadmap-3
- obstruction_4_2_4 --refutes--> strategy_20260424_161103-roadmap-4
- obstruction_1_2_6 --refutes--> strategy_20260424_200958-roadmap-1

Step 3 to prove:
Verify that the hypotheses and notation of the published prime-height theorem exactly cover the present parameter: primes must be required to divide n itself, congruences must be p_{i+1} ≡ 1 mod p_i, and the theorem must be uniform over all n <= x rather than only over primes or special integers.

Proposed proof:
**Step 3 Proof**

Let the external prime-chain parameter be

\[
h_{\rm ext}(n)=\max\{\ell:\exists\text{ primes }p_1,\dots,p_\ell
\text{ with }p_1\prec\cdots\prec p_\ell,\ p_1\cdots p_\ell\mid n\},
\]

where the published prime-chain notation is

\[
a\prec b \iff b\equiv 1\pmod a.
\]

This is exactly the convention used by Ford-Konyagin-Luca in *Prime Chains and Pratt Trees*: prime chains are sequences \(p_1\prec\cdots\prec p_k\), meaning \(p_{j+1}\equiv1\pmod {p_j}\). Source: https://www.ford126.web.illinois.edu/wwwpapers/chains.pdf

We prove that

\[
h_{\rm ext}(n)=h(n)
\]

for every \(n\).

First suppose \(h_{\rm ext}(n)\ge \ell\). Then there are primes \(p_1,\dots,p_\ell\) such that

\[
p_{i+1}\equiv1\pmod {p_i}
\]

and

\[
p_1\cdots p_\ell\mid n.
\]

Since each \(p_i\) is prime, the divisibility of the product implies every \(p_i\mid n\). Also, if \(p_{i+1}\equiv1\pmod {p_i}\), then

\[
p_{i+1}=1+m p_i
\]

for some integer \(m\ge1\), so \(p_{i+1}>p_i\). Thus

\[
p_1<\cdots<p_\ell
\]

is a sequence of primes dividing \(n\) satisfying exactly the congruence condition in the definition of \(h(n)\). Hence \(h(n)\ge\ell\), so \(h_{\rm ext}(n)\le h(n)\).

Conversely, suppose \(h(n)\ge\ell\). Then by definition there are primes

\[
p_1<\cdots<p_\ell
\]

all dividing \(n\), with

\[
p_{i+1}\equiv1\pmod {p_i}.
\]

Because the primes are distinct, their product divides \(n\):

\[
p_1\cdots p_\ell\mid n.
\]

Therefore this same sequence is counted by \(h_{\rm ext}(n)\), so \(h_{\rm ext}(n)\ge\ell\). Hence \(h_{\rm ext}(n)=h(n)\).

Now take the published/Step 2 upper-tail statement in the form

\[
\#\{n\le x:h_{\rm ext}(n)\ge C\log\log\log x\}=o(x)
\]

or, with the explicit bound from Step 2,

\[
\#\{n\le x:h_{\rm ext}(n)\ge 2\log\log\log x\}
=O\!\left(x(\log\log x)^{1-2\log2}\right)=o(x).
\]

Since \(h_{\rm ext}(n)=h(n)\) pointwise for every \(n\), this is exactly

\[
\#\{n\le x:h(n)\ge 2\log\log\log x\}=o(x).
\]

The statement is uniform over all integers \(n\le x\): the exceptional set is a subset of the full interval \([1,x]\), not merely of primes or any special class. Also, if \(p_i\mid n\le x\), then automatically \(p_i\le x\), so any endpoint restriction such as \(p_\ell\le x\) is already satisfied.

Thus the prime-height theorem used in Step 2 applies exactly to the present \(h(n)\).

Check only whether the proposed proof proves the exact step from the explicit context. Do not rely on any hidden transcript.

Respond in this exact labeled format:
VERDICT: PASS | REJECT | UNKNOWN
GAPS: (list each gap or issue on its own line, or NONE if no gaps)
CONFIDENCE: (a number from 0.0 to 1.0)
REASONING: (brief assessment)
