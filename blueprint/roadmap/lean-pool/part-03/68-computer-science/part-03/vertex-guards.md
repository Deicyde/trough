---
declaration: theorem
origin: cited
lean: VertexGuards.art_gallery_corner_guards
statement: formalized
proof: formalized
---

# Vertex guards in polygons with holes

> Every compact planar region that is the closure of its interior and whose boundary is the union of h + 1 pairwise disjoint simple polygons can be guarded by at most floor((n + h) / 3) corners, where n counts the corners of all boundary polygons. Visibility means the entire closed segment from the guard to the point lies in the region. The development proves triangulation without new corners, triangulation flips, and the combinatorial guard bound for triangles glued along sides. It also identifies the region bounded by disjoint polygons using the odd number of interiors rule.

*Quoted from the card [LeanPool/projects/vertex-guards.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/vertex-guards.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`VertexGuards.art_gallery_corner_guards`](https://leanpool.github.io/lean-pool/LeanPool/VertexGuards/Corners/Main.html#VertexGuards.art_gallery_corner_guards) (theorem; a main declaration), declared in [LeanPool/VertexGuards/Corners/Main.lean, line 25](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/VertexGuards/Corners/Main.lean#L25): “At most floor((n + h) / 3) corners see every point of a planar region bounded by h + 1 disjoint simple polygons with n corners in total.” Its source, as the card gives it: “Section 12 of the upstream preprint states the full result, including disconnected regions. The connected case is Theorem 1.2 of the preprint and Conjecture 5.1 in O'Rourke's Art Gallery Theorems and Algorithms (1987).”

## Project

- Authors: Nicholas Amirsoleimani.
- Source: *A proof of the vertex guard conjecture for polygons with holes* by Nicholas Amirsoleimani.
- Project repository: [Nicholas-Amirsoleimani/vertex-guards-polygons-holes](https://github.com/Nicholas-Amirsoleimani/vertex-guards-polygons-holes), at commit [f9619577](https://github.com/Nicholas-Amirsoleimani/vertex-guards-polygons-holes/tree/f9619577534250efdbdac4a1595fa37d89769589).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 68U05, 05C10, 52C99.
- In Lean Pool: [LeanPool/VertexGuards](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/VertexGuards), from the card [LeanPool/projects/vertex-guards.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/vertex-guards.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/vertex-guards.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/vertex-guards.yaml)
- [Lean Pool at e17b2049: LeanPool/VertexGuards](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/VertexGuards)
