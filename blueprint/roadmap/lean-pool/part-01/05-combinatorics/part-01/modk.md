---
declaration: theorem
origin: cited
lean: ModK.modk_chromatic_index_degenerate, ModK.modk_sharp, ModK.Gk_index_eq, ModK.star_sharp, ModK.weighted_sharp
statement: formalized
proof: formalized
---

# The 1 mod k chromatic index of d-degenerate graphs

> Formalizes the 1 mod k edge-colouring theorem for finite simple d-degenerate graphs, together with sharpness for the paper's explicit 2-degenerate graph and the corresponding star and weighted-list bounds.

*Quoted from the card [LeanPool/projects/modk.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/modk.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ModK.modk_chromatic_index_degenerate`](https://leanpool.github.io/lean-pool/LeanPool/ModK/Main.html#ModK.modk_chromatic_index_degenerate) (theorem; a main declaration), declared in [LeanPool/ModK/Main.lean, line 224](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ModK/Main.lean#L224): “Every finite simple d-degenerate graph has a 1 mod k edge colouring with k + 2d - 2 colours for k at least 2 and d at least 1.”
- [`ModK.modk_sharp`](https://leanpool.github.io/lean-pool/LeanPool/ModK/Sharp.html#ModK.modk_sharp) (theorem; a main declaration), declared in [LeanPool/ModK/Sharp.lean, line 367](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ModK/Sharp.lean#L367): “For every k at least 3 there is a 2-degenerate graph with no 1 mod k edge colouring using k + 1 colours.”
- [`ModK.Gk_index_eq`](https://leanpool.github.io/lean-pool/LeanPool/ModK/Extras.html#ModK.Gk_index_eq) (theorem; a main declaration), declared in [LeanPool/ModK/Extras.lean, line 76](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ModK/Extras.lean#L76): “The explicit graph G_k has a 1 mod k edge colouring with k + 2 colours and none with k + 1 colours.”
- [`ModK.star_sharp`](https://leanpool.github.io/lean-pool/LeanPool/ModK/Extras.html#ModK.star_sharp) (theorem; a main declaration), declared in [LeanPool/ModK/Extras.lean, line 131](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ModK/Extras.lean#L131): “The star K\_{1,k} needs k colours in the 1 mod k model.”
- [`ModK.weighted_sharp`](https://leanpool.github.io/lean-pool/LeanPool/ModK/Extras.html#ModK.weighted_sharp) (theorem; a main declaration), declared in [LeanPool/ModK/Extras.lean, line 163](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ModK/Extras.lean#L163): “The strict inequality in the weighted list lemma cannot be relaxed.”

## Project

- Authors: Alegonca.
- Source: [arXiv:2612.35798](https://arxiv.org/abs/2612.35798).
- Project repository: [Alegonca/modk-degenerate-lean](https://github.com/Alegonca/modk-degenerate-lean), at commit f8dfe6f00f4bea6a474a8cf917dc8be72630344206314a948efc02a0a38bd2d9.
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C15, 05C20, 05C35.
- In Lean Pool: [LeanPool/ModK](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ModK), from the card [LeanPool/projects/modk.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/modk.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/modk.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/modk.yaml)
- [Lean Pool at e17b2049: LeanPool/ModK](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ModK)
