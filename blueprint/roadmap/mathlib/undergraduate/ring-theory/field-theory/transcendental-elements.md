# Transcendental elements

An element of an R-algebra is transcendental over R if it is not algebraic over R.

```lean
Transcendental.{u, v} (R : Type u) {A : Type v} [CommRing R] [Ring A] [Algebra R A] (x : A) : Prop
```

## Depends on

- [Algebraic elements](algebraic-elements.md)

## Sources

- [Mathlib documentation: `Transcendental`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/RingTheory/Algebraic/Defs.html#Transcendental)
- [Source of `Transcendental` in Mathlib/RingTheory/Algebraic/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/RingTheory/Algebraic/Defs.lean#L51)
- [Mathlib undergraduate list: Ring Theory › Field Theory](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/undergrad.yaml#L183)
