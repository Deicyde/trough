---
declaration: theorem
origin: cited
lean: Sept.affine_cosines, Sept.extremal_lines, Sept.roots_of_unity, Sept.other_pairs, Sept.extremal_parametrization, Sept.extremal_root_lines
statement: formalized
proof: formalized
---

# Seven cosines on a line

> Let C be the set of cosines of rational multiples of 2π. An affine line y = a + bx with ab ≠ 0 contains at most seven points of C × C, and exactly sixteen lines attain the bound. The corresponding equation in two complex roots of unity has at most 26 ordered solutions, with equality on the same lines, and at most 24 elsewhere.

*Quoted from the card [LeanPool/projects/seven-cosines.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/seven-cosines.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Sept.affine_cosines`](https://leanpool.github.io/lean-pool/LeanPool/SevenCosines.html#Sept.affine_cosines) (theorem; a main declaration), declared in [LeanPool/SevenCosines.lean, line 35](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SevenCosines.lean#L35): “For real a,b with ab ≠ 0, at most seven first coordinates x satisfy x and a+bx in C. Equality holds exactly when the set of doubled absolute axis intercepts is the set {1,φ} or {1,1/φ}, with φ the golden ratio.” Its source, as the card gives it: “Upstream README, sharp bound and equality criterion, and docs/proof.md.”
- [`Sept.extremal_lines`](https://leanpool.github.io/lean-pool/LeanPool/SevenCosines/Main.html#Sept.extremal_lines) (theorem; a main declaration), declared in [LeanPool/SevenCosines/Main.lean, line 89](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SevenCosines/Main.lean#L89): “Exactly sixteen pairs (a,b) with ab ≠ 0 give seven such points.” Its source, as the card gives it: “Upstream README, the sixteen extremal lines.”
- [`Sept.roots_of_unity`](https://leanpool.github.io/lean-pool/LeanPool/SevenCosines.html#Sept.roots_of_unity) (theorem; a main declaration), declared in [LeanPool/SevenCosines.lean, line 44](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SevenCosines.lean#L44): “The equation w+w⁻¹=2a+b(z+z⁻¹) has at most 26 ordered pairs of complex roots of unity for ab ≠ 0, with equality under the same intercept condition.” Its source, as the card gives it: “Upstream README, roots of unity result.”
- [`Sept.other_pairs`](https://leanpool.github.io/lean-pool/LeanPool/SevenCosines/Main.html#Sept.other_pairs) (theorem; a main declaration), declared in [LeanPool/SevenCosines/Main.lean, line 95](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SevenCosines/Main.lean#L95): “Off the sixteen extremal lines there are at most 24 ordered pairs of roots of unity satisfying the equation.” Its source, as the card gives it: “Upstream README, roots of unity result.”
- [`Sept.extremal_parametrization`](https://leanpool.github.io/lean-pool/LeanPool/SevenCosines.html#Sept.extremal_parametrization) (theorem; a main declaration), declared in [LeanPool/SevenCosines.lean, line 54](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SevenCosines.lean#L54): “The line parametrization by the project function line gives precisely the seven-point lines when ab ≠ 0.” Its source, as the card gives it: “Upstream Sept.lean and Sept/Count.lean, parametrization.”
- [`Sept.extremal_root_lines`](https://leanpool.github.io/lean-pool/LeanPool/SevenCosines.html#Sept.extremal_root_lines) (theorem; a main declaration), declared in [LeanPool/SevenCosines.lean, line 59](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SevenCosines.lean#L59): “Exactly sixteen pairs (a,b) with ab ≠ 0 give 26 ordered root-of-unity solutions.” Its source, as the card gives it: “Upstream Sept.lean, extremal_root_lines.”

## Project

- Authors: Florent Tariolle.
- Source: *Seven cosines on a line: the sharp bound seven and the sixteen extremal lines* by Florent Tariolle, [doi:10.5281/zenodo.25456712](https://doi.org/10.5281/zenodo.25456712), [https://github.com/Tariolle/seven-cosines/blob/7ba9154a5673430405e4ef2f1f81f580a3449c5e/docs/proof.md](https://github.com/Tariolle/seven-cosines/blob/7ba9154a5673430405e4ef2f1f81f580a3449c5e/docs/proof.md).
- Project repository: [Tariolle/seven-cosines](https://github.com/Tariolle/seven-cosines), at commit [7ba9154a](https://github.com/Tariolle/seven-cosines/tree/7ba9154a5673430405e4ef2f1f81f580a3449c5e).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11R18, 11D61, 11L03.
- In Lean Pool: [LeanPool/SevenCosines](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SevenCosines), from the card [LeanPool/projects/seven-cosines.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/seven-cosines.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/seven-cosines.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/seven-cosines.yaml)
- [Lean Pool at e17b2049: LeanPool/SevenCosines](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SevenCosines)
