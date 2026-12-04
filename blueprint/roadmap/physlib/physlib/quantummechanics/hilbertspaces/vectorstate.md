---
declaration: module
origin: cited
lean: QuantumMechanics.vectorFunctional, QuantumMechanics.vectorState, QuantumMechanics.extend_vectorState_mk, QuantumMechanics.extend_vectorState_starProjection_eq_one_iff, QuantumMechanics.vectorState_inj
statement: formalized
proof: formalized
---

# Vector states (Physlib)

The module `Physlib.QuantumMechanics.HilbertSpaces.VectorState`, [Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean): 5 declarations, 5 with a docstring.

> The vector state of a ray of a Hilbert space.

## i. Overview

> A vector `v` of the Hilbert space `H` defines the positive functional `A ↦ ⟪v, A v⟫` on the
> bounded operators. Dividing by `‖v‖²` normalizes it to a state. This state only depends on the ray
> through `v`. Different rays give different states.

## ii. Key results

> - `QuantumMechanics.vectorFunctional` : the vector functional `A ↦ ⟪v, A v⟫` of a vector.
> - `QuantumMechanics.vectorState` : the vector state of a ray.
> - `QuantumMechanics.extend_vectorState_mk` : the vector state of `v` sends `A` to
>   `⟪v, A v⟫ / ‖v‖²`.
> - `QuantumMechanics.vectorState_inj` : different rays give different vector states.

## iv. References

> * None.

## A. Vector states

**`QuantumMechanics.vectorFunctional`**, a def, [line 55](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean#L55).

> The vector functional `A ↦ ⟪v, A v⟫` of a vector `v`.

```lean
noncomputable def vectorFunctional (v : H) : 𝓑(H) →ₚ[ℂ] ℂ
```

**`QuantumMechanics.vectorState`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean#L60).

> The vector state of a ray `p`, the vector functional of a unit vector on `p`.

```lean
noncomputable def vectorState (p : ℙ ℂ H) : (quantum H).State
```

**`QuantumMechanics.extend_vectorState_mk`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean#L69).

> The vector state of the ray through `v` sends `A` to `⟪v, A v⟫ / ‖v‖²`.

```lean
lemma extend_vectorState_mk (v : H) (hv : v ≠ 0) (A : 𝓑(H)) :
    (vectorState (mk ℂ v hv)).extend A = ⟪v, A v⟫_ℂ / ‖v‖ ^ 2
```

## B. Projections onto subspaces

**`QuantumMechanics.extend_vectorState_starProjection_eq_one_iff`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean#L88).

> A vector state has value one on the projection onto a closed subspace `K` exactly when its
> ray lies in `K`.

```lean
lemma extend_vectorState_starProjection_eq_one_iff (p : ℙ ℂ H) (K : Submodule ℂ H)
    [K.HasOrthogonalProjection] :
    (vectorState p).extend K.starProjection = 1 ↔ p.submodule ≤ K
```

**`QuantumMechanics.vectorState_inj`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean#L104).

> Different rays give different vector states.

```lean
lemma vectorState_inj {p q : ℙ ℂ H} : vectorState p = vectorState q ↔ p = q
```

## Depends on

- [States of a C⋆-algebra](../../probabilistictheory/cstaralgebra/state.md)
- [The Hilbert space of a quantum system](basic.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/VectorState.lean)
