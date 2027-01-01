---
declaration: theorem
origin: cited
lean: Gdd28.exists_all_fifty_one, Gdd28.certify
statement: formalized
proof: formalized
---

# Fifty-one group-divisible designs of type 2^t 8^s with blocks of size four

> Constructs index-one group-divisible designs of block size four in all 51 types left open by Abel, Britz, Bunjamin and Combe for groups of sizes two and eight. The Lean development proves a general soundness theorem for its checker on up to 256 vertices and checks all 51 block lists.

*Quoted from the card [LeanPool/projects/gdd28.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gdd28.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Gdd28.exists_all_fifty_one`](https://leanpool.github.io/lean-pool/LeanPool/Gdd28.html#Gdd28.exists_all_fifty_one) (theorem; a main declaration), declared in [LeanPool/Gdd28.lean, line 87](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Gdd28.lean#L87): “An index-one group-divisible design exists for each of the 51 pairs (t, s) left open by the 2022 classification of type 2^t 8^s.”
- [`Gdd28.certify`](https://leanpool.github.io/lean-pool/LeanPool/Gdd28/Verifier.html#Gdd28.certify) (theorem; a main declaration), declared in [LeanPool/Gdd28/Verifier.lean, line 644](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Gdd28/Verifier.lean#L644): “For t groups of size two and s groups of size eight on at most 256 points, an accepted list of quadruples gives an index-one group-divisible design.”

## Project

- Authors: Christopher Nelson.
- Source: *Complete existence spectra for six families of group divisible designs and uniform 4-frames* by Christopher Nelson, [https://hexagonmath.org/2612.08592v1](https://hexagonmath.org/2612.08592v1).
- Project repository: [cbnnexus/gdd-block-size-four-2-8-lean](https://github.com/cbnnexus/gdd-block-size-four-2-8-lean), at commit [44e5113c](https://github.com/cbnnexus/gdd-block-size-four-2-8-lean/tree/44e5113c76e1033f7d163684d70063157799488e).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “Christopher Nelson (Multipass AI, LLC) maintains the upstream project. AI models found the designs and wrote, adapted and audited the Lean code.”
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05B05.
- In Lean Pool: [LeanPool/Gdd28](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Gdd28), from the card [LeanPool/projects/gdd28.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gdd28.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/gdd28.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gdd28.yaml)
- [Lean Pool at e17b2049: LeanPool/Gdd28](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Gdd28)
