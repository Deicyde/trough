---
declaration: theorem
origin: cited
lean: BlaschkeLebesgue.constantWidth_volume_gt
statement: formalized
proof: formalized
---

# A strict volume bound for bodies of constant width in three dimensions

> Every three-dimensional convex body of constant width w > 0 has Lebesgue volume strictly greater than 0.4144 w³. The proof separates small and large circumradii, combining a radial estimate with a volume bound from four contact points and a rigorous interpolation bound for the completion integrals.

*Quoted from the card [LeanPool/projects/constant-width-volume.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/constant-width-volume.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BlaschkeLebesgue.constantWidth_volume_gt`](https://leanpool.github.io/lean-pool/LeanPool/BlaschkeLebesgue/Final.html#BlaschkeLebesgue.constantWidth_volume_gt) (theorem; a main declaration), declared in [LeanPool/BlaschkeLebesgue/Final.lean, line 37](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BlaschkeLebesgue/Final.lean#L37): “A compact convex set with nonempty interior in Euclidean three-space and constant width w > 0 has Lebesgue volume greater than (259/625) w³.” Its source, as the card gives it: “Theorem 1.1 (thm:main) of the linked manuscript.”

## Project

- Authors: Yimin Zhong.
- Source: *A self-contained volume bound for bodies of constant width*, [https://github.com/lowrank/3d-blaschke-lebesgue/blob/8e57642c283f232ae9a782ad86408bfb7182dfb0/volume_bound_04144.tex](https://github.com/lowrank/3d-blaschke-lebesgue/blob/8e57642c283f232ae9a782ad86408bfb7182dfb0/volume_bound_04144.tex).
- Project repository: [lowrank/3d-blaschke-lebesgue](https://github.com/lowrank/3d-blaschke-lebesgue), at commit [b9280382](https://github.com/lowrank/3d-blaschke-lebesgue/tree/b92803823559576ecf6d487524c36a91d2e06740).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52A15, 52A40.
- In Lean Pool: [LeanPool/BlaschkeLebesgue](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BlaschkeLebesgue), from the card [LeanPool/projects/constant-width-volume.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/constant-width-volume.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/constant-width-volume.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/constant-width-volume.yaml)
- [Lean Pool at 96955412: LeanPool/BlaschkeLebesgue](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BlaschkeLebesgue)
