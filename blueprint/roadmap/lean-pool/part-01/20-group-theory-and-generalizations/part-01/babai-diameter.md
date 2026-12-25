---
declaration: theorem
origin: cited
lean: Babai.polynomial_diameter, Babai.signed_words, Babai.diameter_in_group_order
statement: formalized
proof: formalized
---

# Polynomial diameter of alternating and symmetric groups

> A single polynomial in the permutation degree bounds the undirected Cayley graph diameter of every alternating or symmetric group of degree at least three, uniformly over generating sets. The development also gives signed-word and polylogarithmic group-order bounds.

*Quoted from the card [LeanPool/projects/babai-diameter.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/babai-diameter.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Babai.polynomial_diameter`](https://leanpool.github.io/lean-pool/LeanPool/BabaiDiameter/Theorems.html#Babai.polynomial_diameter) (theorem; a main declaration), declared in [LeanPool/BabaiDiameter/Theorems.lean, line 17](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BabaiDiameter/Theorems.lean#L17): “One exponent bounds the undirected Cayley diameter by the degree raised to that power for every generating set in both families, at degree at least three.” Its source, as the card gives it: “Main theorem and symmetric-group extension”
- [`Babai.signed_words`](https://leanpool.github.io/lean-pool/LeanPool/BabaiDiameter/Theorems.html#Babai.signed_words) (theorem; a main declaration), declared in [LeanPool/BabaiDiameter/Theorems.lean, line 29](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BabaiDiameter/Theorems.lean#L29): “A single positive integer exponent bounds the length of a word in the generators and their inverses representing any element in either family.” Its source, as the card gives it: “Signed-word consequence of the main theorem proved in Solution.lean”
- [`Babai.diameter_in_group_order`](https://leanpool.github.io/lean-pool/LeanPool/BabaiDiameter/Theorems.html#Babai.diameter_in_group_order) (theorem; a main declaration), declared in [LeanPool/BabaiDiameter/Theorems.lean, line 40](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BabaiDiameter/Theorems.lean#L40): “A single positive exponent bounds the undirected Cayley diameter by that power of the natural logarithm of the group order, for both families.” Its source, as the card gives it: “Group-order consequence of the main theorem proved in Solution.lean”

## Project

- Authors: Matija Bucić.
- Source: *Polynomial diameter bounds for alternating and symmetric groups*, [paper](https://hexagonmath.org/2612.04299v2).
- Project repository: [mbucic4/polynomial-diameter-palomar](https://github.com/mbucic4/polynomial-diameter-palomar), at commit [9834e442](https://github.com/mbucic4/polynomial-diameter-palomar/tree/9834e442632fb44b1041533d8567e115e70bf31a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 20B30, 05C25, 05C12.
- In Lean Pool: [LeanPool/BabaiDiameter](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BabaiDiameter), from the card [LeanPool/projects/babai-diameter.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/babai-diameter.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/babai-diameter.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/babai-diameter.yaml)
- [Lean Pool at 51313807: LeanPool/BabaiDiameter](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BabaiDiameter)
