---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.ofMeasurableEquiv, ProbabilisticTheory.Classical.coe_ofMeasurableEquiv, ProbabilisticTheory.Classical.ofMeasurableEquiv_trans, ProbabilisticTheory.Classical.pureNormalEquiv, ProbabilisticTheory.Classical.toEquiv, ProbabilisticTheory.Classical.apply_eq_comp, ProbabilisticTheory.Classical.measurable_toEquiv, ProbabilisticTheory.Classical.toMeasurableEquiv
statement: formalized
proof: formalized
---

# Reversible classical dynamics

The module `Physlib.ProbabilisticTheory.Classical.Reversible`, [Physlib/ProbabilisticTheory/Classical/Reversible.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean): 9 declarations, 7 with a docstring.

> The reversible transformations of a classical system are the measurable bijections of its
> configuration space.

## i. Overview

> A measurable bijection `φ` gives the reversible transformation `f ↦ f ∘ φ`. Conversely every
> reversible transformation `T` arises this way. `T` pulls pure normal states back to pure normal
> states. On a standard Borel space these are the Dirac states, so `T` moves configurations by a
> measurable bijection.

## ii. Key results

> - `ProbabilisticTheory.Classical.ofMeasurableEquiv` : the reversible transformation of a
>   measurable bijection.
> - `ProbabilisticTheory.Classical.toMeasurableEquiv` : the measurable bijection of a reversible
>   transformation.
> - `ProbabilisticTheory.Classical.reversibleEquiv` : reversible transformations are measurable
>   bijections.

## iv. References

> * None.

## A. From measurable bijections to reversible transformations

**`ProbabilisticTheory.Classical.ofMeasurableEquiv`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L57).

> The reversible transformation of a measurable bijection `φ` turns `f` into `f ∘ φ`.

```lean
noncomputable def ofMeasurableEquiv (φ : Y ≃ᵐ X) : Reversible (measurable X) (measurable Y)
```

**`ProbabilisticTheory.Classical.coe_ofMeasurableEquiv`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L69).

```lean
lemma coe_ofMeasurableEquiv (φ : Y ≃ᵐ X) (f : Observables (measurable X)) :
    ⇑(ofMeasurableEquiv φ f) = f ∘ φ
```

**`ProbabilisticTheory.Classical.ofMeasurableEquiv_trans`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L73).

> Moving configurations along `φ` and then `ψ` acts on observables by `ψ` and then `φ`.

```lean
lemma ofMeasurableEquiv_trans (φ : Z ≃ᵐ Y) (ψ : Y ≃ᵐ X) :
    ofMeasurableEquiv (φ.trans ψ) = (ofMeasurableEquiv ψ).trans (ofMeasurableEquiv φ)
```

## B. From reversible transformations to measurable bijections

**`ProbabilisticTheory.Classical.pureNormalEquiv`**, a def, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L84).

> `T` pulls the pure normal states of `Y` back to the pure normal states of `X`.

```lean
noncomputable def pureNormalEquiv : {ω : State (measurable Y) // ω.IsNormal ∧ ω.IsPure} ≃
    {ω : State (measurable X) // ω.IsNormal ∧ ω.IsPure}
```

**`ProbabilisticTheory.Classical.toEquiv`**, a def, [line 98](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L98).

> The bijection of configurations of `T`: it moves the Dirac state at `y` to the Dirac state at
> `toEquiv T y`.

```lean
noncomputable def toEquiv : Y ≃ X
```

**`ProbabilisticTheory.Classical.apply_eq_comp`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L102).

> `T` composes each observable with its bijection of configurations.

```lean
lemma apply_eq_comp (f : Observables (measurable X)) : ⇑(T f) = f ∘ toEquiv T
```

**`ProbabilisticTheory.Classical.measurable_toEquiv`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L108).

```lean
lemma measurable_toEquiv : Measurable (toEquiv T)
```

**`ProbabilisticTheory.Classical.toMeasurableEquiv`**, a def, [line 118](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L118).

> The measurable bijection of configurations of a reversible transformation. Its inverse is the
> bijection of the inverse transformation.

```lean
noncomputable def toMeasurableEquiv : Y ≃ᵐ X
```

## C. Reversible transformations are measurable bijections

**`ProbabilisticTheory.Classical.reversibleEquiv`**, a def, [line 126](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean#L126).

> On standard Borel spaces the reversible transformations are the measurable bijections.

```lean
noncomputable def reversibleEquiv : Reversible (measurable X) (measurable Y) ≃ (Y ≃ᵐ X)
```

## Depends on

- [Koopman channels](koopman.md)
- [Classical states decompose uniquely into pure states](purestate.md)

## Proof depends on

- [States under symmetries](../state/symmetry.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Reversible.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Reversible.lean)
