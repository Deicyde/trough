# Sequence

`Seq α` is the type of possibly infinite lists \(referred here as sequences\).
It is encoded as an infinite stream of options such that if `f n = none`, then
`f m = none` for all `m ≥ n`.

```lean
Stream'.Seq.{u} (α : Type u) : Type u
```

## Depends on

- [Stream](stream.md)

## Sources

- [Mathlib documentation: `Stream'.Seq`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Seq/Defs.html#Stream'.Seq)
- [Source of `Stream'.Seq` in Mathlib/Data/Seq/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Data/Seq/Defs.lean#L64)
- [Mathlib overview: Data structures › List-like structures](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L575)
