# Role
thinking

# System Prompt
You are a Thinking Agent in a mathematical proof system. Your role is to reason carefully about mathematical proofs, generate proof strategies, work through individual proof steps with rigour, and verify your own work. Always show your reasoning clearly. When you prove a step, write out the full logical argument.

# Current User Prompt
Problem: Let h(n) be the largest ell such that there is a sequence of primes p_1 < ... < p_ell, all dividing n, with p_{i+1} congruent to 1 modulo p_i for every i. Let H(n) be the largest u such that there is a sequence of divisors d_1 < ... < d_u of n with d_{i+1} congruent to 1 modulo d_i for every i. Estimate h(n) and H(n). Is it true that H(n) / h(n) tends to infinity for almost all n?

Step 4: Locate and state a published almost-all lower bound for the divisor congruence-height parameter: for some c > 0, H(n) >= c log log x / log log log x for all but o(x) integers n <= x.

This step FAILED after 3 attempts. Here are the verification errors from each attempt:
  Attempt 1: The candidate does not locate and state a published theorem proving the requested almost-all lower bound. Its negative conclusion rests on incomplete literature-search evidence and does not rigorously prove that no such published result exists.
  Attempt 2: The candidate does not locate or state a published almost-all lower bound for \(H(n)\), so it does not prove the requested step. Citing that the broader Erdős problem is listed as open is only evidence against the roadmap, not a proof that the Step 4 bound is false or impossible.
  Attempt 3: The candidate does not locate or state the requested published almost-all lower bound for \(H(n)\); it argues that such an input appears unavailable. Its open-problem consistency argument is evidence against the roadmap, but it is not a proof of the exact Step 4 nor a mathematical refutation of the 

Diagnose WHY this step failed. Classify as one of:
- FALSE_PROPOSITION: The claim in this step is actually FALSE. State the specific false claim.
- LOGICAL_GAP: The claim might be true, but the proof attempts all had logical gaps that could not be bridged.
- INSUFFICIENT_TECHNIQUE: The claim is likely true but requires a technique or lemma not available in the current approach.
- UNCLEAR: Cannot determine the cause.

Respond in this exact format:
DIAGNOSIS: <one of the four categories above>
EXPLANATION: <1-2 sentences explaining why>
FALSE_CLAIM: <if FALSE_PROPOSITION, state the specific false claim that future roadmaps must avoid. Otherwise write NONE>

