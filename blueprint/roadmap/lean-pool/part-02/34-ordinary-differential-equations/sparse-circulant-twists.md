---
declaration: theorem
origin: cited
lean: Twist.exists_stable_of_degree, Twist.RootGap.min_no_stable_sqrt, Twist.Cert.exact_order
statement: formalized
proof: formalized
---

# Stable twisted states on sparse circulant graphs

> This project models phase twists on finite circulant Kuramoto networks and shows that a connected circulant of order n and degree δ has a nonzero strictly stable twist when 2^δ < n. Strict stability means positivity of the energy Hessian on the zero-sum phase variations. The theory gives a Fourier criterion, improves the minimum-degree lower bound by a positive square-root term in log₂ n, and computes the exact minimum degree at order 1019 by a certified construction. It also treats cyclic packings and extensions to finite abelian groups.

*Quoted from the card [LeanPool/projects/sparse-circulant-twists.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/sparse-circulant-twists.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Twist.exists_stable_of_degree`](https://leanpool.github.io/lean-pool/LeanPool/SparseCirculantTwists/Main.html#Twist.exists_stable_of_degree) (theorem; a main declaration), declared in [LeanPool/SparseCirculantTwists/Main.lean, line 74](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SparseCirculantTwists/Main.lean#L74): “A connected circulant of degree δ on n vertices admits a nonzero twist whose Hessian is strictly positive on zero-sum phase variations if 2^δ < n.” Its source, as the card gives it: “Sparse existence theorem”
- [`Twist.RootGap.min_no_stable_sqrt`](https://leanpool.github.io/lean-pool/LeanPool/SparseCirculantTwists/SqrtUniform.html#Twist.RootGap.min_no_stable_sqrt) (theorem; a main declaration), declared in [LeanPool/SparseCirculantTwists/SqrtUniform.lean, line 48](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SparseCirculantTwists/SqrtUniform.lean#L48): “The minimum degree of a connected circulant of order n ≥ 2 with no stable nonzero twist is at least log₂ n plus a positive explicit constant times the square root of log₂ n minus log₂ 3.” Its source, as the card gives it: “Square-root lower bound”
- [`Twist.Cert.exact_order`](https://leanpool.github.io/lean-pool/LeanPool/SparseCirculantTwists/Certificate1019.html#Twist.Cert.exact_order) (theorem; a main declaration), declared in [LeanPool/SparseCirculantTwists/Certificate1019.lean, line 81](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SparseCirculantTwists/Certificate1019.lean#L81): “The minimum degree of a connected circulant of order 1019 with no stable nonzero twist is 12, and the minimum robust certificate cost at that order is 12.” Its source, as the card gives it: “Finite certificates and the order 1019”

## Project

- Authors: Ting-Chun Huang.
- Source: *Stable twisted states on sparse circulant graphs* by Ting-Chun Huang, [https://github.com/tch-netizen/sparse-circulant-twisted-states/blob/146cfdda49ccb0a01e5c0152be528c9a16b137e7/README.md](https://github.com/tch-netizen/sparse-circulant-twisted-states/blob/146cfdda49ccb0a01e5c0152be528c9a16b137e7/README.md).
- Project repository: [tch-netizen/sparse-circulant-twisted-states](https://github.com/tch-netizen/sparse-circulant-twisted-states), at commit [146cfdda](https://github.com/tch-netizen/sparse-circulant-twisted-states/tree/146cfdda49ccb0a01e5c0152be528c9a16b137e7).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 34D06, 05C50.
- In Lean Pool: [LeanPool/SparseCirculantTwists](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SparseCirculantTwists), from the card [LeanPool/projects/sparse-circulant-twists.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/sparse-circulant-twists.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/sparse-circulant-twists.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/sparse-circulant-twists.yaml)
- [Lean Pool at 51313807: LeanPool/SparseCirculantTwists](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SparseCirculantTwists)
