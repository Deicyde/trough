---
declaration: module
origin: cited
lean: ProbabilisticTheory.State.instMulActionReversible, ProbabilisticTheory.State.reversible_smul_apply, ProbabilisticTheory.State.IsInvariant, ProbabilisticTheory.State.IsInvariant.comap, ProbabilisticTheory.State.IsPure.comap
statement: formalized
proof: formalized
---

# States under symmetries

The module `Physlib.ProbabilisticTheory.State.Symmetry`, [Physlib/ProbabilisticTheory/State/Symmetry.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Symmetry.lean): 5 declarations, 4 with a docstring.

> Reversible changes of observables act on states by inverse pullback.

## i. Overview

> A state is invariant under a group action when every transformation leaves it fixed.
> Pullback along an intertwining channel preserves this invariance.

## ii. Key results

> - `ProbabilisticTheory.State.reversible_smul_apply` : evaluation after a reversible action.
> - `ProbabilisticTheory.State.IsInvariant` : states fixed by a group action.
> - `ProbabilisticTheory.State.IsInvariant.comap` : pullback preserves invariant states.
> - `ProbabilisticTheory.State.IsPure.comap` : reversible transformations preserve pure states.

## iv. References

## A. Reversible action

**`ProbabilisticTheory.State.instMulActionReversible`**, an instance, [line 49](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Symmetry.lean#L49).

> The action on states induced by the inverse of a reversible transformation.

```lean
instance instMulActionReversible : MulAction (Reversible P P) P.State
```

**`ProbabilisticTheory.State.reversible_smul_apply`**, a lemma, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Symmetry.lean#L54).

```lean
lemma reversible_smul_apply (φ : Reversible P P) (ω : P.State) (x : P.Observables) :
    (φ • ω) x = ω (φ.symm x)
```

## B. Invariant states

**`ProbabilisticTheory.State.IsInvariant`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Symmetry.lean#L60).

> A state is invariant when every transformation of the group action fixes it.

```lean
def IsInvariant (ω : P.State) (ρ : G →* Reversible P P) : Prop
```

**`ProbabilisticTheory.State.IsInvariant.comap`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Symmetry.lean#L63).

> Pulling back an invariant state along an intertwining channel preserves invariance.

```lean
lemma IsInvariant.comap {ρ : G →* Reversible P P} {σ : G →* Reversible Q Q}
    {Φ : Channel P Q} {ω : Q.State} (hω : ω.IsInvariant σ)
    (h : Φ.IsIntertwining ρ σ) : (ω.comap Φ).IsInvariant ρ
```

## C. Pure states

**`ProbabilisticTheory.State.IsPure.comap`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Symmetry.lean#L77).

> Pullback along a reversible transformation maps pure states to pure states.

```lean
lemma IsPure.comap {ω : Q.State} (h : ω.IsPure) (e : Reversible P Q) :
    (ω.comap e.toChannel).IsPure
```

## Depends on

- [Covariant channels](../channel/covariant.md)
- [States](basic.md)

## Sources

- [Physlib/ProbabilisticTheory/State/Symmetry.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Symmetry.lean)
