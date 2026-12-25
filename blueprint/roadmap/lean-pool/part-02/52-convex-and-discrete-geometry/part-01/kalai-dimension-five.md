---
declaration: theorem
origin: cited
lean: KalaiD5.kalai_d5_bound, KalaiD5.kalai_d5_equality, KalaiD5.kalai_d5_equality_std, KalaiD5.exists_polytope_faceCount_eq_two_hundred_forty_three
statement: formalized
proof: formalized
---

# Kalai's face-count conjecture in dimension five

> Proves that every centrally symmetric five-dimensional polytope has at least 243 nonempty faces and characterizes equality by Hanner polytopes. The development also exhibits a polytope attaining the bound and builds a library of polytope faces, polarity, face and flag counts, and rigidity.

*Quoted from the card [LeanPool/projects/kalai-dimension-five.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/kalai-dimension-five.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`KalaiD5.kalai_d5_bound`](https://leanpool.github.io/lean-pool/LeanPool/KalaiD5/Targets.html#KalaiD5.kalai_d5_bound) (theorem; a main declaration), declared in [LeanPool/KalaiD5/Targets.lean, line 41](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/KalaiD5/Targets.lean#L41): “A full-dimensional centrally symmetric convex polytope in Euclidean five-space has at least 243 nonempty faces, including the polytope itself.”
- [`KalaiD5.kalai_d5_equality`](https://leanpool.github.io/lean-pool/LeanPool/KalaiD5/Targets.html#KalaiD5.kalai_d5_equality) (theorem; a main declaration), declared in [LeanPool/KalaiD5/Targets.lean, line 50](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/KalaiD5/Targets.lean#L50): “For such a polytope, equality holds exactly when translating it to its center gives a Hanner polytope, defined by products and free sums in complementary subspaces.”
- [`KalaiD5.kalai_d5_equality_std`](https://leanpool.github.io/lean-pool/LeanPool/KalaiD5/Targets.html#KalaiD5.kalai_d5_equality_std) (theorem; a main declaration), declared in [LeanPool/KalaiD5/Targets.lean, line 59](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/KalaiD5/Targets.lean#L59): “Equivalently, the centered polytope attaining equality is an invertible linear image of a standard Hanner polytope in dimension five.”
- [`KalaiD5.exists_polytope_faceCount_eq_two_hundred_forty_three`](https://leanpool.github.io/lean-pool/LeanPool/KalaiD5/Examples/Sharp.html#KalaiD5.exists_polytope_faceCount_eq_two_hundred_forty_three) (theorem; a main declaration), declared in [LeanPool/KalaiD5/Examples/Sharp.lean, line 34](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/KalaiD5/Examples/Sharp.lean#L34): “A full-dimensional centrally symmetric five-dimensional polytope with exactly 243 nonempty faces exists.”

## Project

- Authors: Jesús A. De Loera, Ethan Fang, Shengtao Guo, Junwei Lu, S. Morales, Yuan Yao, Hailun Zheng.
- Source: *Kalai's 3^d conjecture in dimension five: long proof*.
- Project repository: [smoralesduarte/kalai-d5-long](https://github.com/smoralesduarte/kalai-d5-long), at commit [7b4f7cc9](https://github.com/smoralesduarte/kalai-d5-long/tree/7b4f7cc9fb100822fd756844fc40ceb785919e76).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “The authors wrote the comparator statements and supervised the project. Claude Opus 5.5 agents wrote the Lean proofs, with planning assistance from GPT-6 Astra, as described in the upstream README.”
- License: Apache-2.0.
- MSC2020: 52B05, 52B11, 52B12.
- In Lean Pool: [LeanPool/KalaiD5](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/KalaiD5), from the card [LeanPool/projects/kalai-dimension-five.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/kalai-dimension-five.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/kalai-dimension-five.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/kalai-dimension-five.yaml)
- [Lean Pool at 51313807: LeanPool/KalaiD5](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/KalaiD5)
