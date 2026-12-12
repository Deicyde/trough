---
declaration: theorem
origin: cited
lean: SubgroupTestValue.aldous_lyons_false, TailoredGameValue.tailored_halting_reduction
statement: formalized
proof: formalized
---

# The refutation of the Aldous–Lyons conjecture

> Reduces the halting problem to finite tailored nonlocal games and proves that an invariant random subgroup of a finitely generated free group need not be a weak limit of those arising from finite actions. The reduction yields perfect Z-aligned permutation strategies commuting along edges on halting inputs and bounds synchronous game value by one half on nonhalting inputs.

*Quoted from the card [LeanPool/projects/aldous-lyons.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/aldous-lyons.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SubgroupTestValue.aldous_lyons_false`](https://leanpool.github.io/lean-pool/LeanPool/AldousLyons/MIPRE/TailoredMIP.html#SubgroupTestValue.aldous_lyons_false) (theorem; a main declaration), declared in [LeanPool/AldousLyons/MIPRE/TailoredMIP.lean, line 84](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AldousLyons/MIPRE/TailoredMIP.lean#L84): “For some finitely generated free group, an invariant random subgroup lies outside the weak closure of the stabilizer distributions of finite actions. This is the refutation of the Aldous–Lyons conjecture in arXiv:2408.00110.” Its source, as the card gives it: “Bowen, Chapman, Lubotzky and Vidick, arXiv:2408.00110, Conjecture 1.6 and Corollary 7.5.”
- [`TailoredGameValue.tailored_halting_reduction`](https://leanpool.github.io/lean-pool/LeanPool/AldousLyons/MIPRE/TailoredMIP.html#TailoredGameValue.tailored_halting_reduction) (theorem; a main declaration), declared in [LeanPool/AldousLyons/MIPRE/TailoredMIP.lean, line 47](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AldousLyons/MIPRE/TailoredMIP.lean#L47): “A computable map sends Turing-machine codes to tailored nonlocal games, with a perfect Z-aligned permutation strategy commuting along edges on halting inputs and synchronous value at most one half on nonhalting inputs.” Its source, as the card gives it: “Bowen, Chapman and Vidick, arXiv:2501.00173, Theorems 1.1 and 2.31. The comparator uses computability and the non-strict one-half bound of Theorem 1.1.”

## Project

- Authors: Thomas Vidick, Sean Perazzolo, Sirui Lu, Ruixuan Deng, Zhengfeng Ji.
- Source: *The Aldous–Lyons Conjecture I: Subgroup Tests*, [arXiv:2408.00110](https://arxiv.org/abs/2408.00110).
- Project repository: [vidick/MIPRE-formalization](https://github.com/vidick/MIPRE-formalization), at commit [5926bdff](https://github.com/vidick/MIPRE-formalization/tree/5926bdff5db621f44682a101007ef2fe3ae8d970).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 37A20, 68Q15, 81P45.
- In Lean Pool: [LeanPool/AldousLyons](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AldousLyons), from the card [LeanPool/projects/aldous-lyons.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/aldous-lyons.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/aldous-lyons.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/aldous-lyons.yaml)
- [Lean Pool at 96955412: LeanPool/AldousLyons](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AldousLyons)
