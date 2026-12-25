---
declaration: theorem
origin: cited
lean: P044B.main_theorem, P044.main_theorem
statement: formalized
proof: formalized
---

# Binary subarrays in cyclic difference schemes

> Formalizes a construction proving the Niu--Lei--Tian conjecture on nested orthogonal arrays. For every odd s at least 5 it constructs a cyclic difference scheme whose development contains an OA(8, 4, 2, 3), with explicit certificates through s = 73 and a general orthomorphism construction above that range.

*Quoted from the card [LeanPool/projects/nested-oa.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/nested-oa.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`P044B.main_theorem`](https://leanpool.github.io/lean-pool/LeanPool/NestedOA/P044B.html#P044B.main_theorem) (theorem; a main declaration), declared in [LeanPool/NestedOA/P044B.lean, line 775](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/NestedOA/P044B.lean#L775): “For every odd s with 5 ≤ s ≤ 73, there is a cyclic difference scheme D₃(s², 4, s) whose development contains an OA(8, 4, 2, 3), and the outer size s³ is optimal.” Its source, as the card gives it: “Problems/P044B.lean; Conjecture 2.16 of Niu, Lei and Tian.”
- [`P044.main_theorem`](https://leanpool.github.io/lean-pool/LeanPool/NestedOA/P044.html#P044.main_theorem) (theorem; a main declaration), declared in [LeanPool/NestedOA/P044.lean, line 862](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/NestedOA/P044.lean#L862): “For every odd s ≥ 5, there is a cyclic difference scheme D₃(s², 4, s) whose development contains an OA(8, 4, 2, 3), and the outer size s³ is optimal.” Its source, as the card gives it: “Problems/P044.lean; the general orthomorphism construction extends the explicit range.”

## Project

- Authors: Matthew Fong.
- Source: *Binary subarrays in cyclic difference schemes: a proof of Conjecture 2.16 of Niu, Lei and Tian* by Matthew Fong, [doi:10.5281/zenodo.25423830](https://doi.org/10.5281/zenodo.25423830).
- Project repository: [matthewfongappdev-lgtm/nested-oa-binary-subarrays](https://github.com/matthewfongappdev-lgtm/nested-oa-binary-subarrays), at commit 0bc310fcb284635ea7d891477449ef981a340694e.
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05B05, 05B20.
- In Lean Pool: [LeanPool/NestedOA](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/NestedOA), from the card [LeanPool/projects/nested-oa.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/nested-oa.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/nested-oa.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/nested-oa.yaml)
- [Lean Pool at 51313807: LeanPool/NestedOA](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/NestedOA)
