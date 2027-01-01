---
declaration: theorem
origin: cited
lean: PuncturedSimplex.exact_counts, PuncturedSimplex.check_spectrum
statement: formalized
proof: formalized
---

# Farthest cosets of punctured binary simplex codes

> A binary linear code of dimension r ≥ 15 and length 2^r − k with distinct nonzero coordinate functionals has covering radius 2^(r−1) − k for 1 ≤ k ≤ r. For k < r exactly one coset attains the radius. At k = r the missing nonzero functionals determine which of three counts occurs. All three are attained in every such dimension as the deleted set varies.

*Quoted from the card [LeanPool/projects/punctured-simplex.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/punctured-simplex.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`PuncturedSimplex.exact_counts`](https://leanpool.github.io/lean-pool/LeanPool/PuncturedSimplex/Solution.html#PuncturedSimplex.exact_counts) (theorem; a main declaration), declared in [LeanPool/PuncturedSimplex/Solution.lean, line 35](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PuncturedSimplex/Solution.lean#L35): “Let C be a binary linear code of dimension r ≥ 15 and length N − k, where N = 2^r and 1 ≤ k ≤ r. Assume that its coordinate functionals are nonzero and pairwise distinct. The covering radius is N/2 − k. In fixed coordinates there are m farthest cosets and Nm farthest words. Write Q = N/4 and let T consist of the missing nonzero functionals. For k = r, m is 1 + 5Q if T is linearly independent and 1 + 3Q² if its span has dimension r − 2 and its sum is zero. In all other cases m is 1.” Its source, as the card gives it: “https://github.com/Ranbaixin/three-weight-code-involutions/blob/70fca29421f52ee555c1182f27f834a3fc81eaaf/Solution.lean\#L22”
- [`PuncturedSimplex.check_spectrum`](https://leanpool.github.io/lean-pool/LeanPool/PuncturedSimplex/Solution.html#PuncturedSimplex.check_spectrum) (theorem; a main declaration), declared in [LeanPool/PuncturedSimplex/Solution.lean, line 80](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PuncturedSimplex/Solution.lean#L80): “Fix a finite binary vector space of dimension r ≥ 15. Delete zero and a set T of r − 1 nonzero vectors. Evaluate all linear forms on the remaining vectors. As T varies, the possible counts of cosets of minimum weight 2^(r−1) − r are exactly 1, 1 + 5Q and 1 + 3Q², where Q = 2^(r−2).” Its source, as the card gives it: “https://github.com/Ranbaixin/three-weight-code-involutions/blob/70fca29421f52ee555c1182f27f834a3fc81eaaf/Solution.lean\#L63”

## Project

- Authors: Ranbaixin.
- Source: *Farthest cosets of punctured binary simplex codes* by Ranbaixin.
- Project repository: [Ranbaixin/three-weight-code-involutions](https://github.com/Ranbaixin/three-weight-code-involutions), at commit [70fca294](https://github.com/Ranbaixin/three-weight-code-involutions/tree/70fca29421f52ee555c1182f27f834a3fc81eaaf).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “Ranbaixin maintains the project. OpenAI Codex developed the Lean proofs and verification material, prepared the source edition and separately reviewed the mathematics and the source mapping. OpenAI Codex also prepared this adaptation. The wider project used DeepSeek and MiMo for earlier exploration and checks. No model output serves as an axiom.”
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 94B05.
- In Lean Pool: [LeanPool/PuncturedSimplex](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PuncturedSimplex), from the card [LeanPool/projects/punctured-simplex.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/punctured-simplex.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/punctured-simplex.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/punctured-simplex.yaml)
- [Lean Pool at e17b2049: LeanPool/PuncturedSimplex](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PuncturedSimplex)
