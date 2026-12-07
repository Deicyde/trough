# Smn theorem

The $S_n^m$ theorem: There is a computable function, namely `Nat.Partrec.Code.curry`, that takes a
program and a ℕ `n`, and returns a new program using `n` as the first argument.

```lean
Nat.Partrec.Code.smn :
  ∃ f, Computable₂ f ∧ ∀ (c : Nat.Partrec.Code) (n x : ℕ), (f c n).eval x = c.eval (Nat.pair n x)
```

## Depends on

- [In terms of general recursive functions](../../overview/logic-and-computation/computability/computable-function/in-terms-of-general-recursive-functions.md)

## Proof depends on

- [Primitive recursive function](../../overview/logic-and-computation/computability/primitive-recursive-function.md)

## Sources

- [Mathlib documentation: `Nat.Partrec.Code.smn`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Computability/PartrecCode.html#Nat.Partrec.Code.smn)
- [Source of `Nat.Partrec.Code.smn` in Mathlib/Computability/PartrecCode.lean](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/Mathlib/Computability/PartrecCode.lean#L519)
- [1000+ theorems list: Q1766814](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/1000.yaml#L1889)
- [1000+ theorems project: Q1766814](https://1000-plus.github.io/all.html?length=-1#Q1766814)
- [Wikipedia: Smn theorem](https://en.wikipedia.org/wiki/Smn_theorem)
- [Wikidata: Q1766814](https://www.wikidata.org/wiki/Q1766814)
