---
declaration: theorem
origin: cited
lean: LogConcaveMoments.logConvex_moments, LogConcaveMoments.forward_holder, LogConcaveMoments.forward_holder_rv
statement: formalized
proof: formalized
---

# Sharp forward moment comparison for centered log-concave laws

> The normalized absolute moments of a centered log-concave density on the real line are log-convex on the nonnegative exponents. The resulting sharp comparison of positive moments has equality exactly for uniform laws on centered intervals. The development proves exponential tail bounds and uses localization to reduce the comparison to truncated exponential densities.

*Quoted from the card [LeanPool/projects/log-concave-moments.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/log-concave-moments.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LogConcaveMoments.logConvex_moments`](https://leanpool.github.io/lean-pool/LeanPool/LogConcaveMoments/Main.html#LogConcaveMoments.logConvex_moments) (theorem; a main declaration), declared in [LeanPool/LogConcaveMoments/Main.lean, line 56](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LogConcaveMoments/Main.lean#L56): “The function s ↦ log((1 + s) E|X|^s) is convex for s ≥ 0 when X has mean zero and a log-concave density.” Its source, as the card gives it: “Upstream README, Theorem 1.”
- [`LogConcaveMoments.forward_holder`](https://leanpool.github.io/lean-pool/LeanPool/LogConcaveMoments/Main.html#LogConcaveMoments.forward_holder) (theorem; a main declaration), declared in [LeanPool/LogConcaveMoments/Main.lean, line 61](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LogConcaveMoments/Main.lean#L61): “The ratio of the p-norm to the q-norm is at most (q+1)^(1/q)/(p+1)^(1/p) for 0 < p < q, with equality exactly for uniform densities on symmetric intervals up to null sets.” Its source, as the card gives it: “Upstream README, Theorem 2.”
- [`LogConcaveMoments.forward_holder_rv`](https://leanpool.github.io/lean-pool/LeanPool/LogConcaveMoments/Main.html#LogConcaveMoments.forward_holder_rv) (theorem; a main declaration), declared in [LeanPool/LogConcaveMoments/Main.lean, line 126](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LogConcaveMoments/Main.lean#L126): “The same sharp moment comparison expressed using the law of a random variable on an arbitrary probability space.” Its source, as the card gives it: “Upstream README, Theorem 2, random-variable formulation.”

## Project

- Authors: Yoshitsugu Kojima.
- Source: *Sharp forward comparison of moments for centered log-concave laws* by Yoshitsugu Kojima.
- Project repository: [YK-math/log-concave-moments](https://github.com/YK-math/log-concave-moments), at commit [bc943688](https://github.com/YK-math/log-concave-moments/tree/bc9436889b1ed426db43155a9f9b91dbd92532ab).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60E15, 26D15, 52A40.
- In Lean Pool: [LeanPool/LogConcaveMoments](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LogConcaveMoments), from the card [LeanPool/projects/log-concave-moments.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/log-concave-moments.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/log-concave-moments.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/log-concave-moments.yaml)
- [Lean Pool at e17b2049: LeanPool/LogConcaveMoments](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LogConcaveMoments)
