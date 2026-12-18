---
declaration: theorem
origin: cited
lean: OpaqueSets.Palomar.sharp_jones_lower, OpaqueSets.Palomar.matching_cone, OpaqueSets.Palomar.fixed_body_gap, OpaqueSets.Palomar.planar_width_bound, OpaqueSets.Palomar.finite_rectangle_infimum, OpaqueSets.Palomar.unit_equilateral_bound
statement: formalized
proof: formalized
---

# A sharp shape-dependent Jones bound for opaque barriers

> Proves a quantitative positive gap above Jones’s lower bound for countably rectifiable opaque barriers of full-dimensional compact convex Euclidean bodies in dimension at least two. An affine cone with any prescribed admissible John semiaxes matches the shape dependence. The proof develops finite rectangular approximation, planar incidence estimates, and integration over two-dimensional sections.

*Quoted from the card [LeanPool/projects/opaque-barrier-jones-gap.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/opaque-barrier-jones-gap.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`OpaqueSets.Palomar.sharp_jones_lower`](https://leanpool.github.io/lean-pool/LeanPool/OpaqueSets.html#OpaqueSets.Palomar.sharp_jones_lower) (theorem; a main declaration), declared in [LeanPool/OpaqueSets.lean, line 205](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OpaqueSets.lean#L205): “In dimension at least two, every admissible countably rectifiable barrier of a full-dimensional compact convex Euclidean body with specified John semiaxes has the stated shape-dependent excess over half the boundary measure.” Its source, as the card gives it: “Vu-Le, A sharp shape-dependent Jones bound for opaque barriers, Theorem 1, lower bound.”
- [`OpaqueSets.Palomar.matching_cone`](https://leanpool.github.io/lean-pool/LeanPool/OpaqueSets.html#OpaqueSets.Palomar.matching_cone) (theorem; a main declaration), declared in [LeanPool/OpaqueSets.lean, line 215](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OpaqueSets.lean#L215): “In each dimension at least two, every positive nonincreasing list of John semiaxes is attained by an affine cone whose rectifiable-barrier infimum has excess with matching shape dependence.” Its source, as the card gives it: “Vu-Le, Theorem 1, upper bound, and the section Cones with prescribed axes.”
- [`OpaqueSets.Palomar.fixed_body_gap`](https://leanpool.github.io/lean-pool/LeanPool/OpaqueSets.html#OpaqueSets.Palomar.fixed_body_gap) (theorem; a main declaration), declared in [LeanPool/OpaqueSets.lean, line 187](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OpaqueSets.lean#L187): “Each fixed full-dimensional compact convex body of dimension at least two has a positive additive gap uniform over its admissible countably rectifiable barriers.” Its source, as the card gives it: “Vu-Le, fixed-body consequence immediately following Theorem 1.”
- [`OpaqueSets.Palomar.planar_width_bound`](https://leanpool.github.io/lean-pool/LeanPool/OpaqueSets.html#OpaqueSets.Palomar.planar_width_bound) (theorem; a main declaration), declared in [LeanPool/OpaqueSets.lean, line 200](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OpaqueSets.lean#L200): “For a full-dimensional compact convex planar body, a countably rectifiable barrier of finite Hausdorff length, measurable up to a Hausdorff-null set, has excess at least 10 to the power minus 700 times the square of minimum width divided by eight times diameter.” Its source, as the card gives it: “Vu-Le, Theorem 2, The planar estimate.”
- [`OpaqueSets.Palomar.finite_rectangle_infimum`](https://leanpool.github.io/lean-pool/LeanPool/OpaqueSets.html#OpaqueSets.Palomar.finite_rectangle_infimum) (theorem; a main declaration), declared in [LeanPool/OpaqueSets.lean, line 163](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OpaqueSets.lean#L163): “For a compact target in dimension at least two, the infimum of the summed costs of finite blocking families of codimension-one rectangles equals the Hausdorff-cost infimum over admissible countably rectifiable barriers.” Its source, as the card gives it: “Vu-Le, appendix Finite rectangular barriers, infimum equality.”
- [`OpaqueSets.Palomar.unit_equilateral_bound`](https://leanpool.github.io/lean-pool/LeanPool/OpaqueSets.html#OpaqueSets.Palomar.unit_equilateral_bound) (theorem; a main declaration), declared in [LeanPool/OpaqueSets.lean, line 169](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OpaqueSets.lean#L169): “The unit equilateral triangle has rectifiable Hausdorff-cost barrier infimum at least 1.500166.” Its source, as the card gives it: “Tanaka, Planar Opaque Set Lower Bounds, Theorem 4, transferred to the rectifiable-barrier class as in Vu-Le.”

## Project

- Authors: The-Anh Vu-Le.
- Source: *A sharp shape-dependent Jones bound for opaque barriers*, [https://github.com/vltanh/lean4-opaque-sets/blob/8cbd0aefbf6ed1a0d1a6f15d7679f8f3d9e0063f/docs/paper/main.pdf](https://github.com/vltanh/lean4-opaque-sets/blob/8cbd0aefbf6ed1a0d1a6f15d7679f8f3d9e0063f/docs/paper/main.pdf).
- Project repository: [vltanh/lean4-opaque-sets](https://github.com/vltanh/lean4-opaque-sets), at commit [8cbd0aef](https://github.com/vltanh/lean4-opaque-sets/tree/8cbd0aefbf6ed1a0d1a6f15d7679f8f3d9e0063f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “The-Anh Vu-Le directed the work. The upstream credits GPT-6 Astra Pro for the proof and Lean draft and GPT-6 in Codex for packaging and verification. The adapted planar estimate credits Toru Tanaka.”
- License: Apache-2.0.
- MSC2020: 52A38, 28A75, 52A40.
- In Lean Pool: [LeanPool/OpaqueSets](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OpaqueSets), from the card [LeanPool/projects/opaque-barrier-jones-gap.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/opaque-barrier-jones-gap.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/opaque-barrier-jones-gap.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/opaque-barrier-jones-gap.yaml)
- [Lean Pool at 8288221d: LeanPool/OpaqueSets](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OpaqueSets)
