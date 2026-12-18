---
declaration: theorem
origin: cited
lean: Projectivization.wigner, Projectivization.wigner_unitaryGroup
statement: formalized
proof: formalized
---

# Wigner's theorem for finite-dimensional complex rays

> Every transition-probability-preserving self-map of complex projective space in finite dimension is induced by a linear isometry equivalence or by such an equivalence composed with conjugation. The unitary-matrix formulation is also proved. Four same-kind phase-uniqueness corollaries use Tau Ceti’s existing scalar-action criterion.

*Quoted from the card [LeanPool/projects/wigner-rays.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/wigner-rays.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Projectivization.wigner`](https://leanpool.github.io/lean-pool/LeanPool/WignerRays/Basic.html#Projectivization.wigner) (theorem; a main declaration), declared in [LeanPool/WignerRays/Basic.lean, line 45](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/WignerRays/Basic.lean#L45): “A transition-probability-preserving ray map in finite complex dimension is induced by a unitary or antiunitary operator.” Its source, as the card gives it: “Gehér (2014), the non-bijective Wigner theorem specialized to finite dimension. Blore proves the ray-space formulation using Mathlib's projectivization.”
- [`Projectivization.wigner_unitaryGroup`](https://leanpool.github.io/lean-pool/LeanPool/WignerRays/Basic.html#Projectivization.wigner_unitaryGroup) (theorem; a main declaration), declared in [LeanPool/WignerRays/Basic.lean, line 70](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/WignerRays/Basic.lean#L70): “The implementing operator can be represented by a unitary matrix acting directly or after coordinate conjugation.” Its source, as the card gives it: “Gehér (2014), the non-bijective Wigner theorem in finite dimension. Blore adds the explicit unitary-group formulation.”

## Project

- Authors: Zayn Blore.
- Source: *An elementary proof for the non-bijective version of Wigner's theorem*, [doi:10.1016/j.physleta.2014.05.039](https://doi.org/10.1016/j.physleta.2014.05.039).
- Project repository: [zblore/wigner-lean](https://github.com/zblore/wigner-lean), at commit [5f5c8784](https://github.com/zblore/wigner-lean/tree/5f5c8784bdc789cf846073f80e2e23997475e52a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81R05, 46C05.
- In Lean Pool: [LeanPool/WignerRays](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/WignerRays), from the card [LeanPool/projects/wigner-rays.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/wigner-rays.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/wigner-rays.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/wigner-rays.yaml)
- [Lean Pool at 8288221d: LeanPool/WignerRays](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/WignerRays)
