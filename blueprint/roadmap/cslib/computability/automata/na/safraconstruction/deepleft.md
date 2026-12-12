---
catalog: module
lean: List.take_le_take_of_le, List.LeftOf, List.LeftOf.of_append_cons, List.LeftOf.right_not_prefix, List.LeftOf.proper_prefix, List.LeftOf.left_is_prefix_lt, List.LeftOf.right_has_prefix, List.LeftOf.right_is_prefix_leftOf, List.LeftOf.right_leftOf_not_prefix, List.LeftOf.prefix_right_leftOf, List.DeepLeft, List.deepLeft_total, List.deepLeft_refl, List.deepLeft_antisymm, List.deepLeft_trans, List.deepLeft_min_exists, List.deepLeftMin, List.deepLeftMin_mem, List.le_deepLeftMin, List.take_le_take_of_deepLeft, List.prefix_deepLeft, List.prefix_deepLeft_has_prefix
statement: formalized
proof: formalized
---

# The deep-left order

`Cslib.Computability.Automata.NA.SafraConstruction.DeepLeft`, in [Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean), by Ching-Tsun Chou.

> The main goal of this file is to define the `DeepLeft` order on `List α` (where `α` is
> linearly ordered) and prove some results about it.  Think of the lists in `List α` as
> arranged in an infinite tree where the branches are ordered lexicographically from left
> to right.  `DeepLeft x y` means that either `x` is deeper than `y` (namely, `y <+: x`),
> or `x` is to the left of `y` (namely, `x < y ∧ ¬ x <+: y`).  The `DeepLeft` order plays
> a key role in the Safra construction, though that fact is not immediately obvious from
> [Safra1988] and [Schewe2009].

`List.take_le_take_of_le` (lemma, [line 35](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L35))

> If `x ≤ y` lexicographically, then any same-length prefixes of `x` and `y`
> are lexicographically ordered by `≤`.

```lean
lemma take_le_take_of_le (h : x ≤ y) (n : ℕ) : x.take n ≤ y.take n
```

`List.LeftOf` (structure, [line 46](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L46))

> `LeftOf x y` means that `x` is to the left of `y` in the tree of lists, namely,
> `x < y` lexicographically and `x` is not a prefix of `y`.

```lean
structure LeftOf (x y : List α) : Prop where
  protected lt : x < y
  left_not_prefix : ¬ x <+: y
```

`List.LeftOf.of_append_cons` (theorem, [line 52](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L52))

> Two lists that agree up to a position where the first has a smaller element are in the
> `LeftOf` relation.

```lean
theorem LeftOf.of_append_cons {a b : α} (x y z : List α) (hab : a < b) :
    LeftOf (x ++ a :: y) (x ++ b :: z)
```

`List.LeftOf.right_not_prefix` (theorem, [line 57](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L57))

> If `x` is to the left of `y`, then `y` is not a prefix of `x`.

```lean
theorem LeftOf.right_not_prefix (hlo : LeftOf x y) : ¬ y <+: x
```

`List.LeftOf.proper_prefix` (theorem, [line 63](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L63))

> When `x` is to the left of `y`, the two lists share a common prefix `z` and then their
> respective next elements `a` and `b` satisfy `a < b`.

```lean
theorem LeftOf.proper_prefix (hlo : LeftOf x y) :
    ∃ z a b x' y', a < b ∧ x = z ++ a :: x' ∧ y = z ++ b :: y'
```

`List.LeftOf.left_is_prefix_lt` (theorem, [line 76](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L76))

> When `x` is to the left of `y`, the two lists differ at a position inside `x`, which is
> therefore also a position at which any extension `z` of `x` is less than `y`.

```lean
theorem LeftOf.left_is_prefix_lt (hlo : LeftOf x y) (hp : x <+: z) : z < y
```

`List.LeftOf.right_has_prefix` (theorem, [line 84](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L84))

> When `x` is to the left of `y`, any prefix `z` of `y` is either a prefix of `x` (if it ends
> before the position where `x` and `y` differ) or else `x` is to the left of `z`.

```lean
theorem LeftOf.right_has_prefix (hlo : LeftOf x y) (hp : z <+: y) :
    z <+: x ∨ LeftOf x z
```

`List.LeftOf.right_is_prefix_leftOf` (theorem, [line 95](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L95))

> When `x` is to the left of `y`, `x` is also to the left of any extension `z` of `y`.

```lean
theorem LeftOf.right_is_prefix_leftOf (hlo : LeftOf x y) (hp : y <+: z) : LeftOf x z
```

`List.LeftOf.right_leftOf_not_prefix` (theorem, [line 103](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L103))

> `LeftOf` is transitive: the prefix part. (The `<` part is just `lt_trans`.)

```lean
theorem LeftOf.right_leftOf_not_prefix (hloxy : LeftOf x y) (hloyz : LeftOf y z) :
    ¬ x <+: z
```

`List.LeftOf.prefix_right_leftOf` (theorem, [line 119](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L119))

> When `y` is to the left of `z`, any prefix `x` of `y` is either a prefix of `z` or else
> `x` is to the left of `z`.

```lean
theorem LeftOf.prefix_right_leftOf (hp : x <+: y) (hlo : LeftOf y z) :
    x <+: z ∨ LeftOf x z
```

`List.DeepLeft` (definition, [line 132](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L132))

> `DeepLeft x y` iff either `x` is an extension of `y` (corresponding to `Deep`),
> or `x` is to the left of `y` (corresponding to `Left`).

```lean
def DeepLeft (x y : List α) : Prop
```

`List.deepLeft_total` (theorem, [line 136](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L136))

> `DeepLeft` is a total order.

```lean
theorem deepLeft_total (x y : List α) :
    DeepLeft x y ∨ DeepLeft y x
```

`List.deepLeft_refl` (theorem, [line 141](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L141))

> `DeepLeft` is reflexive.

```lean
theorem deepLeft_refl (p : List α) : DeepLeft p p
```

`List.deepLeft_antisymm` (theorem, [line 145](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L145))

> `DeepLeft` is antisymmetric.

```lean
theorem deepLeft_antisymm (hxy : DeepLeft x y) (hyx : DeepLeft y x) : x = y
```

`List.deepLeft_trans` (theorem, [line 149](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L149))

> `DeepLeft` is transitive.

```lean
theorem deepLeft_trans (hxy : DeepLeft x y) (hyz : DeepLeft y z) : DeepLeft x z
```

`List.deepLeft_min_exists` (theorem, [line 164](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L164))

> Every finite nonempty set of lists has a least element with respect to `DeepLeft`.

```lean
theorem deepLeft_min_exists (s : Set (List α)) (hf : s.Finite) (hne : s.Nonempty) :
    ∃ m ∈ s, ∀ y ∈ s, DeepLeft m y
```

`List.deepLeftMin` (definition, [line 183](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L183))

> The `DeepLeft` minimum of a finite nonempty set of lists.
> NOTE: What we really would like to have is a version of `Finset.min'` for unbundled linear orders.

```lean
noncomputable def deepLeftMin (s : Set (List α)) (hf : s.Finite) (hne : s.Nonempty) : List α
```

`List.deepLeftMin_mem` (theorem, [line 186](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L186))

```lean
theorem deepLeftMin_mem (s : Set (List α)) (hf : s.Finite) (hne : s.Nonempty) :
    deepLeftMin s hf hne ∈ s
```

`List.le_deepLeftMin` (theorem, [line 190](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L190))

```lean
theorem le_deepLeftMin (s : Set (List α)) (hf : s.Finite) {y : List α}
    (hy : y ∈ s) : DeepLeft (deepLeftMin s hf ⟨y, hy⟩) y
```

`List.take_le_take_of_deepLeft` (theorem, [line 196](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L196))

> If `DeepLeft x y`, then any same-length prefixes of `x` and `y` up to `y.length`
> are lexicographically ordered by `≤`.

```lean
theorem take_le_take_of_deepLeft {n : ℕ} (hl : n ≤ y.length)
    (h : DeepLeft x y) : x.take n ≤ y.take n
```

`List.prefix_deepLeft` (theorem, [line 203](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L203))

> A prefix of a list that is `DeepLeft` of `z` is either a prefix of `z` or `DeepLeft` of `z`.

```lean
theorem prefix_deepLeft (ht : x <+: y) (h : DeepLeft y z) :
    x <+: z ∨ DeepLeft x z
```

`List.prefix_deepLeft_has_prefix` (theorem, [line 215](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean#L215))

> If `y` is `DeepLeft` of `z`, then any prefix of `y` is `DeepLeft` of the prefix of `z` of the
> same length.

```lean
theorem prefix_deepLeft_has_prefix (hz : x <+: y) (h : DeepLeft y z)
    (hy : w <+: z) (hl : x.length = w.length) : DeepLeft x w
```

## Depends on

Its statements use no other CSLib module's declarations.

## Proof depends on

- [Some miscellaneous results about lists](../../../../foundations/data/list/miscellaneous.md)

## Sources

- [Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/NA/SafraConstruction/DeepLeft.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Computability.Automata.NA.SafraConstruction.DeepLeft.json)
