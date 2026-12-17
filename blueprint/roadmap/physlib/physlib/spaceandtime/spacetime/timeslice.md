---
declaration: module
origin: cited
lean: SpaceTime.timeSlice, SpaceTime.timeSlice_contDiff, SpaceTime.timeSlice_differentiable, SpaceTime.timeSlice_symm_contDiff, SpaceTime.timeSlice_symm_differentiable, SpaceTime.timeSliceLinearEquiv, SpaceTime.timeSliceLinearEquiv_apply, SpaceTime.timeSliceLinearEquiv_symm_apply
statement: formalized
proof: formalized
---

# Time slice

The module `Physlib.SpaceAndTime.SpaceTime.TimeSlice`, [Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean): 17 declarations, 4 with a docstring.

> Time slicing functions on spacetime, turning them into a function
> `Time → Space d → M`.
>
> This is useful when going from relativistic physics (defined using `SpaceTime`)
> to non-relativistic physics (defined using `Space` and `Time`).

**`SpaceTime.timeSlice`**, a def, [line 35](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L35).

> The timeslice of a function `SpaceTime d → M` forming a function
> `Time → Space d → M`.

```lean
def timeSlice {d : ℕ} {M : Type} (c : SpeedOfLight := 1) :
    (SpaceTime d → M) ≃ (Time → Space d → M)
```

**`SpaceTime.timeSlice_contDiff`**, a lemma, [line 47](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L47).

```lean
lemma timeSlice_contDiff {d : ℕ} {M : Type} [NormedAddCommGroup M]
    [NormedSpace ℝ M]
    {n} (c : SpeedOfLight) (f : SpaceTime d → M) (h : ContDiff ℝ n f) :
    ContDiff ℝ n ↿(timeSlice c f)
```

**`SpaceTime.timeSlice_differentiable`**, a lemma, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L57).

```lean
lemma timeSlice_differentiable {d : ℕ} {M : Type} [NormedAddCommGroup M]
    [NormedSpace ℝ M] (c : SpeedOfLight)
    (f : SpaceTime d → M) (h : Differentiable ℝ f) :
    Differentiable ℝ ↿(timeSlice c f)
```

**`SpaceTime.timeSlice_symm_contDiff`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L67).

```lean
lemma timeSlice_symm_contDiff {d : ℕ} {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M]
    {n} (c : SpeedOfLight) (f : Time → Space d → M) (h : ContDiff ℝ n ↿f) :
    ContDiff ℝ n ((timeSlice c).symm f)
```

**`SpaceTime.timeSlice_symm_differentiable`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L76).

```lean
lemma timeSlice_symm_differentiable {d : ℕ} {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (c : SpeedOfLight)
    (f : Time → Space d → M) (h : Differentiable ℝ ↿f) :
    Differentiable ℝ ↿((timeSlice c).symm f)
```

**`SpaceTime.timeSliceLinearEquiv`**, a def, [line 87](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L87).

> The timeslice of a function `SpaceTime d → M` forming a function
> `Time → Space d → M`, as a linear equivalence.

```lean
def timeSliceLinearEquiv {d : ℕ} {M : Type} [AddCommGroup M] [Module ℝ M]
    (c : SpeedOfLight := 1) :
    (SpaceTime d → M) ≃ₗ[ℝ] (Time → Space d → M)
```

**`SpaceTime.timeSliceLinearEquiv_apply`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L102).

```lean
lemma timeSliceLinearEquiv_apply {d : ℕ} {M : Type} [AddCommGroup M] [Module ℝ M]
    (c : SpeedOfLight) (f : SpaceTime d → M) : timeSliceLinearEquiv c f = timeSlice c f
```

**`SpaceTime.timeSliceLinearEquiv_symm_apply`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L106).

```lean
lemma timeSliceLinearEquiv_symm_apply {d : ℕ} {M : Type} [AddCommGroup M] [Module ℝ M]
    (c : SpeedOfLight) (f : Time → Space d → M) :
    (timeSliceLinearEquiv c).symm f = (timeSlice c).symm f
```

## B. Time slices of distributions

**`SpaceTime.timeSliceOfDist`**, a def, [line 121](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L121).

> The time slice of a distribution on `SpaceTime d` to form a distribution
> on `Time × Space d`.

```lean
noncomputable def timeSliceOfDist {F} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (c : SpeedOfLight := 1) :
    Distribution (⟨Set.univ (α := SpaceTime d), isOpen_univ⟩) F ⊤ ≃L[ℝ]
    Distribution (⟨Set.univ (α := Time × Space d), isOpen_univ⟩) F ⊤
```

**`SpaceTime.timeSliceOfTempDist`**, a def, [line 145](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L145).

> The time slice of a tempered distribution on `SpaceTime d` to form a distribution
> on `Time × Space d`.

```lean
noncomputable def timeSliceOfTempDist {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (c : SpeedOfLight := 1) :
    ((SpaceTime d) →d[ℝ] M) ≃L[ℝ] ((Time × Space d) →d[ℝ] M)
```

**`SpaceTime.timeSliceOfTempDist_apply`**, a lemma, [line 171](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L171).

```lean
lemma timeSliceOfTempDist_apply {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (c : SpeedOfLight) (f : (SpaceTime d) →d[ℝ] M)
    (κ : 𝓢(Time × Space d, ℝ)) : timeSliceOfTempDist c f κ =
    f (compCLMOfContinuousLinearEquiv ℝ (toTimeAndSpace c) κ)
```

**`SpaceTime.timeSliceOfTempDist_symm_apply`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L176).

```lean
lemma timeSliceOfTempDist_symm_apply {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (c : SpeedOfLight) (f : (Time × (Space d)) →d[ℝ] M)
    (κ : 𝓢(SpaceTime d, ℝ)) : (timeSliceOfTempDist c).symm f κ =
    f (compCLMOfContinuousLinearEquiv ℝ (toTimeAndSpace c).symm κ)
```

### B.1. Time slices and derivatives

**`SpaceTime.timeSliceOfTempDist_derivOfTempDist_inl`**, a lemma, [line 187](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L187).

```lean
lemma timeSliceOfTempDist_derivOfTempDist_inl {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    {c : SpeedOfLight}
    (f : (SpaceTime d) →d[ℝ] M) :
    timeSliceOfTempDist c (derivOfTempDist (Sum.inl 0) f) =
    (1/c.val) • Space.distTimeDeriv (timeSliceOfTempDist c f)
```

**`SpaceTime.derivOfTempDist_inl_timeSliceOfTempDist_symm`**, a lemma, [line 212](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L212).

```lean
lemma derivOfTempDist_inl_timeSliceOfTempDist_symm {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    {c : SpeedOfLight}
    (f : (Time × Space d) →d[ℝ] M) :
    derivOfTempDist (Sum.inl 0) ((timeSliceOfTempDist c).symm f) =
    (1/c.val) • (timeSliceOfTempDist c).symm (Space.distTimeDeriv f)
```

**`SpaceTime.timeSliceOfTempDist_symm_timeDerivOfTempDist_eq`**, a lemma, [line 224](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L224).

```lean
lemma timeSliceOfTempDist_symm_timeDerivOfTempDist_eq {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    {c : SpeedOfLight}
    (f : (Time × Space d) →d[ℝ] M) :
    (timeSliceOfTempDist c).symm (Space.distTimeDeriv f) =
    c.val • derivOfTempDist (Sum.inl 0) ((timeSliceOfTempDist c).symm f)
```

**`SpaceTime.timeSliceOfTempDist_derivOfTempDist_inr`**, a lemma, [line 232](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L232).

```lean
lemma timeSliceOfTempDist_derivOfTempDist_inr {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    {c : SpeedOfLight}
    (i : Fin d) (f : (SpaceTime d) →d[ℝ] M) :
    timeSliceOfTempDist c (derivOfTempDist (Sum.inr i) f) =
    Space.distSpaceDeriv i (timeSliceOfTempDist c f)
```

**`SpaceTime.derivOfTempDist_inr_timeSliceOfTempDist_symm`**, a lemma, [line 253](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean#L253).

```lean
lemma derivOfTempDist_inr_timeSliceOfTempDist_symm {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    {c : SpeedOfLight}
    (i : Fin d) (f : (Time × Space d) →d[ℝ] M) :
    derivOfTempDist (Sum.inr i) ((timeSliceOfTempDist c).symm f) =
    (timeSliceOfTempDist c).symm (Space.distSpaceDeriv i f)
```

## Depends on

- [Distribution](../../mathematics/formathlib/part-01/distribution.md)
- [Derivatives on SpaceTime](derivatives.md)
- [Functions and distributions on Time and Space d](../timeandspace/basic.md)

## Sources

- [Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/TimeSlice.lean)
