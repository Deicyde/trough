---
declaration: theorem
origin: cited
lean: EN.erdosNesetrilLarge, EN.fractionalStrongColouring, EN.strongCliqueBound, EN.mainInequality
statement: formalized
proof: formalized
---

# The Erdős–Nešetřil conjecture for large maximum degree

> For sufficiently large maximum degree, every finite simple graph has a strong edge-colouring with at most Δ² + floor(Δ/2)² colours. The proof uses an exact rational flag-algebra certificate for the weighted loss inequality and formalizes the accompanying fractional strong edge-colouring and clique bounds.

*Quoted from the card [LeanPool/projects/erdos-nesetril.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/erdos-nesetril.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`EN.erdosNesetrilLarge`](https://leanpool.github.io/lean-pool/LeanPool/ErdosNesetril.html#EN.erdosNesetrilLarge) (theorem; a main declaration), declared in [LeanPool/ErdosNesetril.lean, line 35](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ErdosNesetril.lean#L35): “A single degree threshold suffices for all finite simple graphs. Above it, the edges can be partitioned into at most Δ² + floor(Δ/2)² induced matchings.” Its source, as the card gives it: “Theorem 1.2”
- [`EN.fractionalStrongColouring`](https://leanpool.github.io/lean-pool/LeanPool/ErdosNesetril.html#EN.fractionalStrongColouring) (theorem; a main declaration), declared in [LeanPool/ErdosNesetril.lean, line 41](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ErdosNesetril.lean#L41): “A finite simple graph of maximum degree Δ ≥ 1 has a fractional strong edge-colouring of total weight at most 5Δ²/4.” Its source, as the card gives it: “Theorem 1.3”
- [`EN.strongCliqueBound`](https://leanpool.github.io/lean-pool/LeanPool/ErdosNesetril.html#EN.strongCliqueBound) (theorem; a main declaration), declared in [LeanPool/ErdosNesetril.lean, line 47](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ErdosNesetril.lean#L47): “A set of pairwise conflicting edges in a finite simple graph of maximum degree Δ ≥ 1 has at most 5Δ²/4 elements.” Its source, as the card gives it: “Theorem 1.3”
- [`EN.mainInequality`](https://leanpool.github.io/lean-pool/LeanPool/ErdosNesetril.html#EN.mainInequality) (theorem; a main declaration), declared in [LeanPool/ErdosNesetril.lean, line 31](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ErdosNesetril.lean#L31): “The weighted loss bound holds for all nonzero nonnegative edge weightings and positive integral degree bounds. Its saving is a positive coefficient times the total density of patterns outside P5 and vanishes when that density is zero.” Its source, as the card gives it: “Proposition 3.6 in the released paper”

## Project

- Authors: Abhishek Methuku.
- Source: *A proof of the Erdős–Nešetřil conjecture for large Δ* by Ramon I. Garcia, Bernard Lidický, Abhishek Methuku, [paper](https://hexagonmath.org/pdf/2612.03776v1).
- Project repository: [methuku-git-hub/erdos-nesetril-lean](https://github.com/methuku-git-hub/erdos-nesetril-lean), at commit [2928ef57](https://github.com/methuku-git-hub/erdos-nesetril-lean/tree/2928ef5789f42bd9859f6dc562f6d54288f79431).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C15, 05C35.
- In Lean Pool: [LeanPool/ErdosNesetril](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ErdosNesetril), from the card [LeanPool/projects/erdos-nesetril.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/erdos-nesetril.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/erdos-nesetril.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/erdos-nesetril.yaml)
- [Lean Pool at e17b2049: LeanPool/ErdosNesetril](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/ErdosNesetril)
