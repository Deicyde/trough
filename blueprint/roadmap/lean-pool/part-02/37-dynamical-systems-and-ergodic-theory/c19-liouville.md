---
declaration: theorem
origin: cited
lean: Liouville.native_step_conjugacy, Liouville.nativePairStep_measurePreserving, Liouville.c19_pair_volume, Liouville.c19_iterate_volume, Liouville.nativeStaggeredStep_measurePreserving, Liouville.pairToStaggered_staggeredToPair, Liouville.coordAcceleration_eq_neg_nativeGradient, Liouville.nativePairStep_symplectic, Liouville.nativePairStep_iterate_symplectic, Liouville.c19_pair_symplectic, Liouville.c19_iterate_symplectic
statement: formalized
proof: formalized
---

# Finite C19 phase-space volume and symplectic preservation

> The full action-derived two-field C19 position-Verlet map preserves finite-dimensional complex product Lebesgue volume at every finite iterate. A lossless field-coordinate chart connects the theorem to the exact native Psi-chi update, and the staggered-momentum chart has an explicit inverse for nonzero step size. The native wrapper specializes C19Core's existing zero-source kick–drift theorem. The implemented action force is proved to be the negative gradient of the complete native potential; its symmetric Hessian makes the exact update symplectic at every finite iterate. Exact nonlinear Hamiltonian conservation is not claimed.

*Quoted from the card [LeanPool/projects/c19-liouville.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-liouville.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 11 main results, each with its informal statement quoted from the card. The scan finds 11 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Liouville.native_step_conjugacy`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Native.html#Liouville.native_step_conjugacy) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Native.lean, line 147](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Native.lean#L147): “The lossless full two-field coordinate chart conjugates the exact native action-derived update to a position-Verlet shear.”
- [`Liouville.nativePairStep_measurePreserving`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Native.html#Liouville.nativePairStep_measurePreserving) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Native.lean, line 171](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Native.lean#L171): “On any finite sites and directed bonds, the complete coupled C19 update preserves product complex Lebesgue volume, for any real step size.”
- [`Liouville.c19_pair_volume`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Consequences.html#Liouville.c19_pair_volume) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Consequences.lean, line 76](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Consequences.lean#L76): “The exact C19 face-and-edge bond geometry inherits one-step volume preservation.”
- [`Liouville.c19_iterate_volume`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Consequences.html#Liouville.c19_iterate_volume) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Consequences.lean, line 83](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Consequences.lean#L83): “The native C19 update preserves volume for every finite number of steps.”
- [`Liouville.nativeStaggeredStep_measurePreserving`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Staggered.html#Liouville.nativeStaggeredStep_measurePreserving) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Staggered.lean, line 65](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Staggered.lean#L65): “The action-derived kick-drift update preserves the product volume in staggered phase-space coordinates.”
- [`Liouville.pairToStaggered_staggeredToPair`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Staggered.html#Liouville.pairToStaggered_staggeredToPair) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Staggered.lean, line 91](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Staggered.lean#L91): “At a nonzero step size, reconstructing two consecutive configurations from staggered momentum and reading them back recovers the original staggered phase.”
- [`Liouville.coordAcceleration_eq_neg_nativeGradient`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Symplectic.html#Liouville.coordAcceleration_eq_neg_nativeGradient) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Symplectic.lean, line 222](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Symplectic.lean#L222): “Every implemented complex Psi and chi force component is the negative real-coordinate gradient of the full pinned substrate potential.”
- [`Liouville.nativePairStep_symplectic`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Symplectic.html#Liouville.nativePairStep_symplectic) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Symplectic.lean, line 505](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Symplectic.lean#L505): “The Frechet derivative of the actual coupled two-field update preserves the nondegenerate canonical symplectic form at every finite state and step size.”
- [`Liouville.nativePairStep_iterate_symplectic`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Symplectic.html#Liouville.nativePairStep_iterate_symplectic) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Symplectic.lean, line 548](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Symplectic.lean#L548): “Every finite iterate of the full action-derived native update preserves the canonical symplectic form.”
- [`Liouville.c19_pair_symplectic`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Symplectic.html#Liouville.c19_pair_symplectic) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Symplectic.lean, line 570](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Symplectic.lean#L570): “The native update with the exact directed C19 geometry preserves the canonical symplectic form in one step.”
- [`Liouville.c19_iterate_symplectic`](https://leanpool.github.io/lean-pool/LeanPool/C19Liouville/Symplectic.html#Liouville.c19_iterate_symplectic) (theorem; a main declaration), declared in [LeanPool/C19Liouville/Symplectic.lean, line 580](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville/Symplectic.lean#L580): “The exact directed C19 update preserves that form after any finite number of unrestricted steps.”

## Project

- Authors: G. D. Partin.
- Source: *LeanLiouvilleDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanLiouvilleDerivation](https://github.com/gpartin/LeanLiouvilleDerivation), at commit [f7c57457](https://github.com/gpartin/LeanLiouvilleDerivation/tree/f7c5745723feca9beef2bed66501a03dfef7900a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 37M25, 70H15.
- In Lean Pool: [LeanPool/C19Liouville](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville), from the card [LeanPool/projects/c19-liouville.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-liouville.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-liouville.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-liouville.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Liouville](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Liouville)
