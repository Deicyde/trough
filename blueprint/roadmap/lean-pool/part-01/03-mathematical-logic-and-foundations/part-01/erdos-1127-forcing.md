---
declaration: theorem
origin: cited
lean: Erdos1127.erdos1127_independent, Erdos1127.erdos1127Dim_iff_CH, Erdos1127.erdos1127_sentence_faithful
statement: formalized
proof: formalized
---

# Erdős Problem 1127 and the continuum hypothesis

> A countable coloring of Euclidean space in positive dimension with distinct unordered distances in each color class exists exactly when the continuum hypothesis holds. The project connects the Mathlib statement to a first-order sentence, proves the equivalence inside models of ZFC, and establishes its independence by constructibility and Cohen forcing.

*Quoted from the card [LeanPool/projects/erdos-1127-forcing.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/erdos-1127-forcing.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Erdos1127.erdos1127_independent`](https://leanpool.github.io/lean-pool/LeanPool/Erdos1127/Main.html#Erdos1127.erdos1127_independent) (theorem; a main declaration), declared in [LeanPool/Erdos1127/Main.lean, line 111](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos1127/Main.lean#L111): “The first-order statement of Erdős Problem 1127 is independent of ZFC in Lean's ambient theory.”
- [`Erdos1127.erdos1127Dim_iff_CH`](https://leanpool.github.io/lean-pool/LeanPool/Erdos1127/Geometry.html#Erdos1127.erdos1127Dim_iff_CH) (theorem; a main declaration), declared in [LeanPool/Erdos1127/Geometry.lean, line 1898](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos1127/Geometry.lean#L1898): “In each positive dimension, the Euclidean countable-coloring statement is equivalent to the continuum hypothesis.”
- [`Erdos1127.erdos1127_sentence_faithful`](https://leanpool.github.io/lean-pool/LeanPool/Erdos1127/Main.html#Erdos1127.erdos1127_sentence_faithful) (theorem; a main declaration), declared in [LeanPool/Erdos1127/Main.lean, line 67](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos1127/Main.lean#L67): “The first-order sentence for the problem agrees with the Mathlib statement when interpreted in the cumulative hierarchy.”

## Project

- Authors: Chucheng Xiang.
- Source: *A Unified First-Order ZFC, Constructibility, and Forcing Framework in Lean 4* by Chucheng Xiang, [https://hexagonmath.org/2612.00709v1](https://hexagonmath.org/2612.00709v1).
- Project repository: [xccElephant/zfc-forcing-lean](https://github.com/xccElephant/zfc-forcing-lean), at commit [40dd04bf](https://github.com/xccElephant/zfc-forcing-lean/tree/40dd04bfb167739d3a1ee3e49848596340edcdcb).
- Provenance: mix, which in Lean Pool's terms means people and AI “both contributed substantially” to its Lean proofs.
- License: Apache-2.0.
- MSC2020: 03E35, 03E45, 52C10.
- In Lean Pool: [LeanPool/Erdos1127](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos1127), from the card [LeanPool/projects/erdos-1127-forcing.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/erdos-1127-forcing.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/erdos-1127-forcing.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/erdos-1127-forcing.yaml)
- [Lean Pool at 96955412: LeanPool/Erdos1127](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos1127)
