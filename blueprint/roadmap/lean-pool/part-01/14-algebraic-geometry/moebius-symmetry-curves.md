---
declaration: theorem
origin: cited
lean: MoebiusSymmetry.Main.sharp_four_n_bound
statement: formalized
proof: formalized
---

# The sharp 4n bound for Möbius symmetries of real curves of bidegree (n, n)

> Let C be an irreducible curve of bidegree (n, n), n ≥ 2, in P¹ × P¹ over the complex numbers, real for the structure (x, y) ↦ (ȳ, x̄), whose real points lie on the sphere of fixed points (z, z̄). Let F be a finite group of Möbius and anti-Möbius maps of the sphere preserving C, whose holomorphic part is cyclic or dihedral. The project proves that F has order at most 4n. More precisely, if N is the largest order of a holomorphic element of F, then |F| ≤ 4N when N ≤ n, and when N > n the number N is even, N ≤ 2n − 2 and |F| ≤ 2N. The bound is sharp in every degree: for every n ≥ 2 there are such a curve, with infinitely many real points, and such a group, with dihedral holomorphic part of order 2n, for which |F| = 4n. Preserving the curve is stated on the equation: the map sends the equation to a nonzero multiple of itself. Polyhedral holomorphic parts are outside the theorem. The library also proves that the explicit curve XⁿYⁿ − 2(Xⁿ + Yⁿ) + 1 = 0 attains the bound. The upper bound is the equation-based generalization of Theorem 4 described in Remark 7 of the author's draft, without an infinitude assumption on the real locus. Sharpness is the existential consequence of Theorem 8.

*Quoted from the card [LeanPool/projects/moebius-symmetry-curves.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/moebius-symmetry-curves.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MoebiusSymmetry.Main.sharp_four_n_bound`](https://leanpool.github.io/lean-pool/LeanPool/MoebiusSymmetry/MainTheorem.html#MoebiusSymmetry.Main.sharp_four_n_bound) (theorem; a main declaration), declared in [LeanPool/MoebiusSymmetry/MainTheorem.lean, line 42](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MoebiusSymmetry/MainTheorem.lean#L42): “For an irreducible real curve of bidegree (n, n), n ≥ 2, and a finite group F of Möbius and anti-Möbius maps preserving it with cyclic or dihedral holomorphic part, |F| ≤ 4n, with the refined bounds in terms of the largest holomorphic order N; and for every n ≥ 2 some such curve, with infinitely many real points, and group, with dihedral holomorphic part of order 2n, have |F| = 4n.” Its source, as the card gives it: “Equation-based generalization of Theorem 4 (Remark 7) and the existential consequence of Theorem 8”

## Project

- Authors: Carlo Perassi.
- Source: *The largest Möbius symmetry group of a real curve of bidegree (n,n) on the ellipsoid (unpublished draft, 11 December 2026), Theorem 4, Remark 7, and Theorem 8* by Carlo Perassi, Background, not used by the statement or the proof: T. Takahashi, Galois morphism computing the gonality of a nonsingular projective curve on a Hirzebruch surface, J. Pure Appl. Algebra 216 (2012), 12–19 (doi:10.1016/j.jpaa.2011.04.020), Theorem 3; T. Hayashi and K. Shimahara, Large orders of automorphisms of smooth curves in P¹ × P¹, arXiv:2512.14948v1., [https://github.com/carlok/moebius-symmetry-curves-lean/blob/94c90e7c2f41bcd662f0941bde7081ae32e28612/paper/moebius_symmetry_bound.pdf](https://github.com/carlok/moebius-symmetry-curves-lean/blob/94c90e7c2f41bcd662f0941bde7081ae32e28612/paper/moebius_symmetry_bound.pdf).
- Project repository: [carlok/moebius-symmetry-curves-lean](https://github.com/carlok/moebius-symmetry-curves-lean), at commit [94c90e7c](https://github.com/carlok/moebius-symmetry-curves-lean/tree/94c90e7c2f41bcd662f0941bde7081ae32e28612).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 14H37, 14P05, 51B10.
- In Lean Pool: [LeanPool/MoebiusSymmetry](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MoebiusSymmetry), from the card [LeanPool/projects/moebius-symmetry-curves.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/moebius-symmetry-curves.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/moebius-symmetry-curves.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/moebius-symmetry-curves.yaml)
- [Lean Pool at 8288221d: LeanPool/MoebiusSymmetry](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MoebiusSymmetry)
