---
declaration: theorem
origin: cited
lean: PlanarSeparator.separator_theorem, PlanarSeparator.separator_theorem_induced, PlanarSeparator.sepTree_exists, PlanarSeparator.square_sepTree_exists, PlanarSeparator.fill_bound, PlanarSeparator.planar_nested_dissection, PlanarSeparator.square_nested_dissection, PlanarSeparator.separator_machine
statement: formalized
proof: formalized
---

# Planar separators and nested dissection

> Proves weighted separator bounds for finite plane rotation systems and induced vertex sets, constructs separator trees, and verifies fill and arithmetic-operation bounds for nested dissection. Also verifies a linear-step separator program using only natural word instructions for connected plane rotation systems with an edge, natural-number vertex weights, and darts ordered by initial vertex.

*Quoted from the card [LeanPool/projects/planar-separator.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/planar-separator.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 9 main results, each with its informal statement quoted from the card. The scan finds 9 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`PlanarSeparator.separator_theorem`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.separator_theorem) (theorem; a main declaration), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 48](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L48): “A connected finite plane rotation system with an edge and nonnegative vertex weights of total at most one admits a separator of size at most six times the square root of the number of vertices, with each side of weight at most two thirds.”
- [`PlanarSeparator.separator_theorem_induced`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.separator_theorem_induced) (theorem; a main declaration), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 53](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L53): “The weighted separator bound holds on every vertex-induced subgraph, with the size bound measured using the number of selected vertices.”
- [`PlanarSeparator.sepTree_exists`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.sepTree_exists) (theorem; a main declaration), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 58](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L58): “Plane rotation systems admit separator trees with shrinking parts and square-root bounds on separators and boundaries.”
- [`PlanarSeparator.square_sepTree_exists`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.square_sepTree_exists) (theorem; a main declaration), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 63](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L63): “The square of a bounded-degree plane graph also admits such a tree, with constants depending on the degree.”
- [`PlanarSeparator.fill_bound`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.fill_bound) (theorem; a main declaration), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 68](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L68): “Elimination in the order of a separator tree with square-root separator and boundary bounds creates at most a constant times n times one plus the logarithm of n filled edges.”
- [`PlanarSeparator.planar_nested_dissection`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.planar_nested_dissection) (theorem; a main declaration), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 105](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L105): “A nested dissection ordering for a plane rotation system gives the stated fill bound. Given the filled graph, it computes the totalized elimination stage using at most a constant times n to the power three halves charged field operations.”
- [`PlanarSeparator.square_nested_dissection`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.square_nested_dissection) (theorem; a main declaration), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 111](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L111): “The nested dissection fill and arithmetic bounds also hold for squares of bounded-degree plane graphs, with degree-dependent constants.”
- [`PlanarSeparator.separator_machine`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.separator_machine) (theorem; a main declaration), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 117](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L117): “One fixed RAM program computes a weighted separator for a connected plane rotation system with at least one edge, natural-number vertex weights, and darts ordered by initial vertex. It halts within 320m + 191n + 403 steps for n vertices and m darts when the natural word bound is at least 16m + 12n + 3 times the total weight plus 22.”
- [`PlanarSeparator.word_separator_machine`](https://leanpool.github.io/lean-pool/LeanPool/PlanarSeparator/PlanarSeparator/Main.html#PlanarSeparator.word_separator_machine) (theorem), declared in [LeanPool/PlanarSeparator/PlanarSeparator/Main.lean, line 120](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator/PlanarSeparator/Main.lean#L120): “One fixed program using only natural word instructions computes a weighted separator for a connected plane rotation system with at least one edge, natural-number vertex weights, and darts ordered by initial vertex. The same step and word bounds apply.”

## Project

- Authors: Robert D. Barish.
- Source: *A Separator Theorem for Planar Graphs* by Richard J. Lipton, Robert Endre Tarjan, [doi:10.1137/0136016](https://doi.org/10.1137/0136016).
- Project repository: [RBarish-UTokyo/PlanarSeparator-NestedDissection-WordRAM-Lean4](https://github.com/RBarish-UTokyo/PlanarSeparator-NestedDissection-WordRAM-Lean4), at commit [0b5373fd](https://github.com/RBarish-UTokyo/PlanarSeparator-NestedDissection-WordRAM-Lean4/tree/0b5373fd782ef11c5b049f03fa69506948092c05).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C10, 05C85, 65F50, 68Q25.
- In Lean Pool: [LeanPool/PlanarSeparator](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator), from the card [LeanPool/projects/planar-separator.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/planar-separator.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/planar-separator.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/planar-separator.yaml)
- [Lean Pool at e17b2049: LeanPool/PlanarSeparator](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarSeparator)
