---
declaration: theorem
origin: cited
lean: MarmorQ51.no_exceptional_family, MarmorQ51.sum_incidenceSum_sq, MarmorQ51.pathQuad_pos_of_ne_zero
statement: formalized
proof: formalized
---

# Extremal path-intersecting uniform families

> Answers Marmor's Question 5.1 in the negative for an extremal family of n distinct k-subsets of an n-element set when n ≥ 3 and n ≠ 5. Consecutive sets have intersection size l₁ and all other pairs have intersection size l₂. The proof shows l₁ = l₂ using first and second incidence moments, hypermetric inequalities on integer test vectors, and strict positivity of a tridiagonal quadratic form.

*Quoted from the card [LeanPool/projects/marmor-path-families.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/marmor-path-families.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MarmorQ51.no_exceptional_family`](https://leanpool.github.io/lean-pool/LeanPool/MarmorPathFamilies/Theorem.html#MarmorQ51.no_exceptional_family) (theorem; a main declaration), declared in [LeanPool/MarmorPathFamilies/Theorem.lean, line 51](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/MarmorPathFamilies/Theorem.lean#L51): “No extremal uniform path-intersecting family on n ≥ 3 points with n ≠ 5 has unequal consecutive and nonconsecutive intersection sizes.” Its source, as the card gives it: “Theorem 1 of the pinned research note answers Marmor's Question 5.1 (arXiv:2210.11858v2, Section 5.1).”
- [`MarmorQ51.sum_incidenceSum_sq`](https://leanpool.github.io/lean-pool/LeanPool/MarmorPathFamilies/Moments.html#MarmorQ51.sum_incidenceSum_sq) (theorem; a main declaration), declared in [LeanPool/MarmorPathFamilies/Moments.lean, line 157](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/MarmorPathFamilies/Moments.lean#L157): “Over any commutative ring, the sum of squared point-incidence weights equals the tridiagonal path form plus l₂ times the square of the total weight.” Its source, as the card gives it: “Equation (2.2) in the pinned research note and Moments.lean.”
- [`MarmorQ51.pathQuad_pos_of_ne_zero`](https://leanpool.github.io/lean-pool/LeanPool/MarmorPathFamilies/PositiveDefinite.html#MarmorQ51.pathQuad_pos_of_ne_zero) (theorem; a main declaration), declared in [LeanPool/MarmorPathFamilies/PositiveDefinite.lean, line 147](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/MarmorPathFamilies/PositiveDefinite.lean#L147): “The rational path form with diagonal a and off-diagonal d is strictly positive on nonzero weights if d ≠ 0 and 2|d| ≤ a.” Its source, as the card gives it: “Equation (4.1) in the pinned research note and PositiveDefinite.lean.”

## Project

- Authors: Linh V. H. Le.
- Source: *Extremal Uniform (ℓ₁, ℓ₂)-Intersecting Families Have ℓ₁ = ℓ₂ Unless n = 5*, [https://github.com/linh-math-proofs/marmor-path-intersecting-families/blob/4359dde11d6293d123a703babba02784111caa77/RESEARCH_NOTE.pdf](https://github.com/linh-math-proofs/marmor-path-intersecting-families/blob/4359dde11d6293d123a703babba02784111caa77/RESEARCH_NOTE.pdf).
- Project repository: [linh-math-proofs/marmor-path-intersecting-families](https://github.com/linh-math-proofs/marmor-path-intersecting-families), at commit [4359dde1](https://github.com/linh-math-proofs/marmor-path-intersecting-families/tree/4359dde11d6293d123a703babba02784111caa77).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05D05, 05B05.
- In Lean Pool: [LeanPool/MarmorPathFamilies](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/MarmorPathFamilies), from the card [LeanPool/projects/marmor-path-families.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/marmor-path-families.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/marmor-path-families.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/marmor-path-families.yaml)
- [Lean Pool at 51313807: LeanPool/MarmorPathFamilies](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/MarmorPathFamilies)
