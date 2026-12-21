# Fundamental sequences

A fundamental sequence for `o` is a strictly monotonic function `Iio o.cof.ord → Iio o` with
cofinal range. We provide `a = o.cof.ord` explicitly to avoid type rewrites.

```lean
Ordinal.IsFundamentalSeq.{u_1} {a o : Ordinal.{u_1}} (f : ↑(Set.Iio a) → ↑(Set.Iio o)) : Prop
```

## Depends on

- [Cofinality](../cardinals/cofinality.md)
- [Ordinal](ordinal.md)

## Sources

- [Mathlib documentation: `Ordinal.IsFundamentalSeq`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/SetTheory/Ordinal/FundamentalSequence.html#Ordinal.IsFundamentalSeq)
- [Source of `Ordinal.IsFundamentalSeq` in Mathlib/SetTheory/Ordinal/FundamentalSequence.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/SetTheory/Ordinal/FundamentalSequence.lean#L34)
- [Mathlib overview: Logic and computation › Set theory › Ordinals](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L627)
