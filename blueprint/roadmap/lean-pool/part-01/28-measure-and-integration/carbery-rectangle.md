---
declaration: theorem
origin: cited
lean: Carbery.rectangle_bounds, Carbery.rectangle_log_bound, Carbery.upper_open, Carbery.extremal_ratio_tendsto_zero, not_green_85
statement: formalized
proof: formalized
---

# Nontrivial bounds for Carbery's rectangle problem

> Proves two-sided logarithmic bounds on the largest area guaranteed for an axis-parallel rectangle with four corners in a Lebesgue-measurable subset of the unit square. For sufficiently small prescribed area α, the lower bound is α² divided by 2 log(1/α) + log(log(1/α)) + C, and the upper bound is C α² divided by log(log(log(1/α))). The upper bound is realized by open sets of exact area, constructed using finite-field towers and diagonal dilution. The normalized extremal area tends to zero as α decreases to zero, giving a negative answer to Green's Problem 85.

*Quoted from the card [LeanPool/projects/carbery-rectangle.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/carbery-rectangle.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Carbery.rectangle_bounds`](https://leanpool.github.io/lean-pool/LeanPool/CarberyRectangle/Bounds.html#Carbery.rectangle_bounds) (theorem; a main declaration), declared in [LeanPool/CarberyRectangle/Bounds.lean, line 21](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CarberyRectangle/Bounds.lean#L21): “For sufficiently small positive area α, the infimum of the supremal supported rectangle area among Lebesgue-measurable subsets of the unit square of area α lies between α²/(2 log(1/α) + log(log(1/α)) + C) and C α²/log(log(log(1/α))), for one absolute constant C > 0.” Its source, as the card gives it: “Theorem 1 of the manuscript, with the registered proof in Solution.lean at the pinned upstream revision.”
- [`Carbery.rectangle_log_bound`](https://leanpool.github.io/lean-pool/LeanPool/CarberyRectangle/LowerExtremal.html#Carbery.rectangle_log_bound) (theorem; a main declaration), declared in [LeanPool/CarberyRectangle/LowerExtremal.lean, line 27](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CarberyRectangle/LowerExtremal.lean#L27): “For a Lebesgue-measurable subset of the closed unit square of positive area α, its supremal supported rectangle area A is positive and α² ≤ A (log(1/A) + 6).” Its source, as the card gives it: “The formal lower-bound argument behind Section 2. The exact constant 6 comes from rectangle_log_bound in Carbery/LowerExtremal.lean and is explained in the Lower bound section of docs/proof.md at the pinned revision.”
- [`Carbery.upper_open`](https://leanpool.github.io/lean-pool/LeanPool/CarberyRectangle/Upper.html#Carbery.upper_open) (theorem; a main declaration), declared in [LeanPool/CarberyRectangle/Upper.lean, line 26](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CarberyRectangle/Upper.lean#L26): “Each sufficiently small positive area admits an open set in the unit square realizing the triple-logarithm upper bound.” Its source, as the card gives it: “The open-set construction in Section 3 of the manuscript. The exact statement is upper_open in Carbery/Upper.lean at the pinned revision.”
- [`Carbery.extremal_ratio_tendsto_zero`](https://leanpool.github.io/lean-pool/LeanPool/CarberyRectangle/Consequences.html#Carbery.extremal_ratio_tendsto_zero) (theorem; a main declaration), declared in [LeanPool/CarberyRectangle/Consequences.lean, line 41](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CarberyRectangle/Consequences.lean#L41): “The infimum of the supremal supported rectangle area over measurable subsets of the unit square of area α, divided by α², tends to zero as positive α tends to zero.” Its source, as the card gives it: “The limit stated after Theorem 1 in the manuscript. The registered proof is in Carbery/Consequences.lean at the pinned revision.”
- [`not_green_85`](https://leanpool.github.io/lean-pool/LeanPool/CarberyRectangle/Consequences.html#not_green_85) (theorem; a main declaration), declared in [LeanPool/CarberyRectangle/Consequences.lean, line 78](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CarberyRectangle/Consequences.lean#L78): “There is no positive constant c such that every nonempty open subset of the unit square contains the four vertices of a rectangle with area at least c times the squared area of the subset.” Its source, as the card gives it: “Consequence of Theorem 1 in the introduction. The positive proposition is adapted from Formal Conjectures, GreensOpenProblems/85.lean at f606af160664c5a10952e9a957b100a1cd45bbeb.”

## Project

- Authors: Vjekoslav Kovač.
- Source: *Nontrivial bounds for Carbery's rectangle problem*, [https://hexagonmath.org/2611.01444v1](https://hexagonmath.org/2611.01444v1).
- Project repository: [VjekoKovac/lean-carbery-rectangle](https://github.com/VjekoKovac/lean-carbery-rectangle), at commit [40c986f4](https://github.com/VjekoKovac/lean-carbery-rectangle/tree/40c986f4ba9ff97b56cfe010af2a84de3d7d48b1).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 28A75, 05B25.
- In Lean Pool: [LeanPool/CarberyRectangle](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CarberyRectangle), from the card [LeanPool/projects/carbery-rectangle.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/carbery-rectangle.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/carbery-rectangle.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/carbery-rectangle.yaml)
- [Lean Pool at 96955412: LeanPool/CarberyRectangle](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CarberyRectangle)
