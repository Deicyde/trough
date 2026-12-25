---
declaration: theorem
origin: cited
lean: LeastActionProjectile.exists_least_action, LeastActionProjectile.Curve.min_le_action, LeastActionProjectile.brokenLine_isLocalMin, LeastActionProjectile.lowerParabola_isLocalMin, LeastActionProjectile.upperParabola_not_isLocalMin, LeastActionProjectile.tangentParabola_not_isLocalMin, LeastActionProjectile.brokenAction_lt_upperAction
statement: formalized
proof: formalized
---

# Least action between two points under uniform gravity

> Solves the problem of least action for a projectile, that is, of the least value of ∫√x ds over curves joining two points at the depths f, h > 0 and at the horizontal distance 2g > 0 in the half-plane x ≥ 0, where x is the depth below the level at which the projectile would be at rest. Curves are parametrized by [0, 1], continuous, with a derivative on the right at every interior time (so that corners are allowed) and with an integrable weight. The least value is attained. If g² ≥ fh it is the action 2/3 (f^(3/2) + h^(3/2)) of the discontinuous solution, the broken line that goes straight up to the level x = 0, along it and straight down. If g² < fh it is the lesser of that and the action of the lower of the two parabolic trajectories. The broken line and the lower parabola are local minima for the uniform distance of parametrized curves. The upper parabola, and the single parabola of the limiting case g² = fh, are not, and the upper one always has a greater action than the broken line. The proof calibrates the lower parabola by its characteristic function, whose gradient has the length √x inside the envelope y² = 4fx of the trajectories.

*Quoted from the card [LeanPool/projects/least-action-projectile.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/least-action-projectile.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeastActionProjectile.exists_least_action`](https://leanpool.github.io/lean-pool/LeanPool/LeastActionProjectile/LeastAction.html#LeastActionProjectile.exists_least_action) (theorem; a main declaration), declared in [LeanPool/LeastActionProjectile/LeastAction.lean, line 24](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile/LeastAction.lean#L24): “For f, h, g > 0 some curve from (0, f) to (2g, h) in the half-plane x ≥ 0 has the least action ∫√x ds among all such curves. Its action is that of the broken line if g² ≥ fh, and the lesser of that and the action of the lower parabola if g² < fh.” Its source, as the card gives it: “I. Todhunter, Researches in the Calculus of Variations, Macmillan, 1871, Arts. 164–176, treats the same problem of least action; the proof here is another one. The problem and the two values are in L. Euler, E735, Mém. Acad. Sci. St.-Pétersbourg 3 (1811), 16–25, §§ 9–15.”
- [`LeastActionProjectile.Curve.min_le_action`](https://leanpool.github.io/lean-pool/LeanPool/LeastActionProjectile/Curve.html#LeastActionProjectile.Curve.min_le_action) (theorem; a main declaration), declared in [LeanPool/LeastActionProjectile/Curve.lean, line 198](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile/Curve.lean#L198): “For f > 0, every curve from (0, f) to (2g, h) has at least the action of the broken line or at least the value lowerAction f (2g) h, which for g² ≤ fh is the action of the lower parabola.”
- [`LeastActionProjectile.brokenLine_isLocalMin`](https://leanpool.github.io/lean-pool/LeanPool/LeastActionProjectile/LocalMinima.html#LeastActionProjectile.brokenLine_isLocalMin) (theorem; a main declaration), declared in [LeanPool/LeastActionProjectile/LocalMinima.lean, line 31](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile/LocalMinima.lean#L31): “For f, h, g > 0 the broken line has at most the action of every curve with the same ends that is uniformly close to it as a parametrized curve.” Its source, as the card gives it: “Stated by Euler, E735, § 15.”
- [`LeastActionProjectile.lowerParabola_isLocalMin`](https://leanpool.github.io/lean-pool/LeanPool/LeastActionProjectile/LocalMinima.html#LeastActionProjectile.lowerParabola_isLocalMin) (theorem; a main declaration), declared in [LeanPool/LeastActionProjectile/LocalMinima.lean, line 53](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile/LocalMinima.lean#L53): “If f, h, g > 0 and g² < fh, the lower parabola has at most the action of every curve with the same ends that is uniformly close to it as a parametrized curve.”
- [`LeastActionProjectile.upperParabola_not_isLocalMin`](https://leanpool.github.io/lean-pool/LeanPool/LeastActionProjectile/LocalMinima.html#LeastActionProjectile.upperParabola_not_isLocalMin) (theorem; a main declaration), declared in [LeanPool/LeastActionProjectile/LocalMinima.lean, line 107](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile/LocalMinima.lean#L107): “If f, h, g > 0 and g² < fh, curves with the same ends, uniformly as close as one likes to the upper parabola, have a smaller action.” Its source, as the card gives it: “Contrary to Euler, E735, § 13, who calls both parabolas minima; known since Todhunter 1871, Arts. 164–176.”
- [`LeastActionProjectile.tangentParabola_not_isLocalMin`](https://leanpool.github.io/lean-pool/LeanPool/LeastActionProjectile/LocalMinima.html#LeastActionProjectile.tangentParabola_not_isLocalMin) (theorem; a main declaration), declared in [LeanPool/LeastActionProjectile/LocalMinima.lean, line 255](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile/LocalMinima.lean#L255): “If f, h, g > 0 and g² = fh, the single parabola through the two points is not a local minimum either.” Its source, as the card gives it: “Contrary to Euler, E735, § 14; known since Todhunter 1871, Arts. 164–176.”
- [`LeastActionProjectile.brokenAction_lt_upperAction`](https://leanpool.github.io/lean-pool/LeanPool/LeastActionProjectile/CharacteristicFunction.html#LeastActionProjectile.brokenAction_lt_upperAction) (theorem; a main declaration), declared in [LeanPool/LeastActionProjectile/CharacteristicFunction.lean, line 211](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile/CharacteristicFunction.lean#L211): “If f, h > 0, g ≠ 0 and g² ≤ fh, the action of the broken line is less than that of the upper parabola.”

## Project

- Authors: Michel Hua.
- Source: [https://scholarlycommons.pacific.edu/euler-works/735/](https://scholarlycommons.pacific.edu/euler-works/735/).
- Project repository: [Commutator-IO/EulerArchivesProofs](https://github.com/Commutator-IO/EulerArchivesProofs), at commit [07ceee83](https://github.com/Commutator-IO/EulerArchivesProofs/tree/07ceee8360edfe66776baa85736e811f234c157e).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 49K05, 49Q20, 70H25, 01A50.
- In Lean Pool: [LeanPool/LeastActionProjectile](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile), from the card [LeanPool/projects/least-action-projectile.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/least-action-projectile.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/least-action-projectile.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/least-action-projectile.yaml)
- [Lean Pool at 51313807: LeanPool/LeastActionProjectile](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LeastActionProjectile)
