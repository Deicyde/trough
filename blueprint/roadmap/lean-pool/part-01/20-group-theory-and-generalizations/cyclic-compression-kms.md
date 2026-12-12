---
declaration: theorem
origin: cited
lean: C126Qualitative.approximate_reachable_iff, C126Qualitative.positiveDefinite_exact_reachable_iff, C126Qualitative.approximate_separable_small_correlation, C126Qualitative.positiveDefinite_exact_separable_small_information
statement: formalized
proof: formalized
---

# Compact-group catalysis with exact catalyst return

> Theorem 1 of the C126 v0.6 manuscript assumes a compact Lie group. The pinned Lean development generalizes it to compact, locally connected Hausdorff topological groups. The four declarations here omit the Hausdorff hypothesis and use continuous finite-dimensional unitary actions and positive source dimension. Identity-component stabilizer inclusion characterizes approximate reachability with exact whole-catalyst return and exact reachability for positive-definite targets. The results also give separable protocols with arbitrarily small correlations and, for positive-definite exact targets, arbitrarily small mutual information.

*Quoted from the card [LeanPool/projects/cyclic-compression-kms.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/cyclic-compression-kms.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C126Qualitative.approximate_reachable_iff`](https://leanpool.github.io/lean-pool/LeanPool/CyclicCompressionKMS/SolutionQualitative.html#C126Qualitative.approximate_reachable_iff) (theorem; a main declaration), declared in [LeanPool/CyclicCompressionKMS/SolutionQualitative.lean, line 142](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CyclicCompressionKMS/SolutionQualitative.lean#L142): “For a compact locally connected topological group with continuous finite-dimensional unitary actions, positive source dimension, and source and target densities, approximate reachability at every positive target tolerance with exact whole-catalyst return is equivalent to identity-component stabilizer inclusion.” Its source, as the card gives it: “[C126 v0.6 Theorem 1, Eq. (5)\](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/paper/c126_manuscript_v0_6_finaldraft.pdf) · [pinned Lean generalization, closure criterion\](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/SolutionCatalysis.lean\#L123-L133)”
- [`C126Qualitative.positiveDefinite_exact_reachable_iff`](https://leanpool.github.io/lean-pool/LeanPool/CyclicCompressionKMS/SolutionQualitative.html#C126Qualitative.positiveDefinite_exact_reachable_iff) (theorem; a main declaration), declared in [LeanPool/CyclicCompressionKMS/SolutionQualitative.lean, line 151](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CyclicCompressionKMS/SolutionQualitative.lean#L151): “Under the same group, action, dimension, and density assumptions, a positive-definite target is exactly reachable with whole-catalyst return precisely when the identity-component stabilizer criterion holds.” Its source, as the card gives it: “[C126 v0.6 Theorem 1, exact reachability\](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/paper/c126_manuscript_v0_6_finaldraft.pdf) · [pinned Lean generalization, exact reachability\](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/SolutionCatalysis.lean\#L123-L139)”
- [`C126Qualitative.approximate_separable_small_correlation`](https://leanpool.github.io/lean-pool/LeanPool/CyclicCompressionKMS/SolutionQualitative.html#C126Qualitative.approximate_separable_small_correlation) (theorem; a main declaration), declared in [LeanPool/CyclicCompressionKMS/SolutionQualitative.lean, line 160](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CyclicCompressionKMS/SolutionQualitative.lean#L160): “Under the same group, action, dimension, and density assumptions and the identity-component stabilizer criterion, independent positive target-error and correlation tolerances are met by a separable protocol with exact whole-catalyst return. The correlation is measured against the product of the actual target marginal and the returned whole-catalyst state.” Its source, as the card gives it: “[C126 v0.6 Theorem 1, Eq. (6)\](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/paper/c126_manuscript_v0_6_finaldraft.pdf) · [pinned Lean generalization, separable approximation\](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/SolutionCatalysis.lean\#L143-L160)”
- [`C126Qualitative.positiveDefinite_exact_separable_small_information`](https://leanpool.github.io/lean-pool/LeanPool/CyclicCompressionKMS/SolutionQualitative.html#C126Qualitative.positiveDefinite_exact_separable_small_information) (theorem; a main declaration), declared in [LeanPool/CyclicCompressionKMS/SolutionQualitative.lean, line 184](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CyclicCompressionKMS/SolutionQualitative.lean#L184): “For a positive-definite target satisfying the identity-component stabilizer criterion in the same group model, a single separable protocol returns the whole catalyst and prepares the exact target. It meets independent positive correlation and mutual-information tolerances, with nonnegative mutual information.” Its source, as the card gives it: “[C126 v0.6 Theorem 1, exact separable conversion\](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/paper/c126_manuscript_v0_6_finaldraft.pdf) · [pinned Lean generalization, mutual information\](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/SolutionCatalysis.lean\#L164-L177)”

## Project

- Authors: Mark Gladden.
- Source: *Residual symmetry under finite correlated catalysis: a compact Lie group criterion and retained-memory bounds*, [paper](https://github.com/VanGogh7777/c126-lean/blob/9d9bed22a5c1632f279ea778eccb8a291abe9560/catalysis/paper/c126_manuscript_v0_6_finaldraft.pdf).
- Project repository: [VanGogh7777/c126-lean](https://github.com/VanGogh7777/c126-lean), at commit [9d9bed22](https://github.com/VanGogh7777/c126-lean/tree/9d9bed22a5c1632f279ea778eccb8a291abe9560).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 20C30, 81P47, 22C05, 81P17.
- In Lean Pool: [LeanPool/CyclicCompressionKMS](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CyclicCompressionKMS), from the card [LeanPool/projects/cyclic-compression-kms.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/cyclic-compression-kms.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/cyclic-compression-kms.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/cyclic-compression-kms.yaml)
- [Lean Pool at 96955412: LeanPool/CyclicCompressionKMS](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CyclicCompressionKMS)
