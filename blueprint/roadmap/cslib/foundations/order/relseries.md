---
catalog: module
lean: RelSeries.exists_of_id_union, RelSeries.StaysWithin, SetRel.Reaches, SetRel.Reaches.refl, SetRel.Reaches.single, SetRel.Reaches.trans, SetRel.Reaches.mono, SetRel.Reaches.mapRefl, SetRel.ReachesWithin, SetRel.reachesWithin_iff, SetRel.ReachesWithin.head_mem, SetRel.ReachesWithin.last_mem, SetRel.ReachesWithin.refl, SetRel.ReachesWithin.single, SetRel.ReachesWithin.trans, SetRel.ReachesWithin.head, SetRel.ReachesWithin.mapRefl, SetRel.ReachesWithin.map, SetRel.ReachesWithin.mono
statement: formalized
proof: formalized
---

# Reachability in a bounded number of steps

`Cslib.Foundations.Order.RelSeries`, in [Cslib/Foundations/Order/RelSeries.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean), by Aviv Bar Natan.

> Given a relation `r` on `α`, this file defines what it means for `a` to reach `b` in at most `n`
> steps of `r`, and what it means to do so without leaving a set `s`. Both notions are stated with
> relation series (`RelSeries`).
>
> ## Main definitions
>
> * `SetRel.Reaches r a b n`: there is a relation series of `r` from `a` to `b` of length at most
>   `n`.
> * `SetRel.ReachesWithin r a b n s`: the same, with every member of the series in `s`.
> * `RelSeries.StaysWithin p s`: every member of the series `p` lies in `s`.
>
> ## Main statements
>
> * `SetRel.reachesWithin_iff`: `ReachesWithin` in terms of a relation series that stays within `s`.
> * `SetRel.ReachesWithin.trans`: reachability within `s` is transitive, and the step bounds add up.
> * `SetRel.ReachesWithin.mapRefl`: a map `f` preserves reachability if for every step of `r` from
>   `x` to `y`, either `f x` steps to `f y` in `r'` or `f x = f y`.
>
> ## Implementation notes
>
> `ReachesWithin r a b n s` is defined as `a ∈ s ∧ (r ∩ s ×ˢ s).Reaches a b n`. Restricting `r` to
> `s` says nothing about a series with no steps, so `a ∈ s` is required separately.

`RelSeries.exists_of_id_union` (lemma, [line 47](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L47))

> In a series of `SetRel.id ∪ r` a step may stay at the same element. Removing those steps gives
> a series of `r` with the same head and last element that is no longer.

```lean
lemma exists_of_id_union (p : RelSeries (SetRel.id ∪ r)) :
    ∃ q : RelSeries r, q.head = p.head ∧ q.last = p.last ∧ q.length ≤ p.length
```

`RelSeries.StaysWithin` (definition, [line 58](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L58))

> A relation series stays within a set `s` if all its members lie in `s`.

```lean
def StaysWithin (p : RelSeries r) (s : Set α) : Prop
```

`SetRel.Reaches` (definition, [line 69](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L69))

> `r.Reaches a b n` means that there is a relation series of `r` from `a` to `b` of length at
> most `n`.

```lean
def Reaches (r : SetRel α α) (a b : α) (n : ℕ) : Prop
```

`SetRel.Reaches.refl` (lemma, [line 75](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L75))

> Every element reaches itself in zero steps.

```lean
lemma refl (a : α) : r.Reaches a a 0
```

`SetRel.Reaches.single` (lemma, [line 79](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L79))

> If `a` is related to `b`, then `a` reaches `b` in one step.

```lean
lemma single (h : a ~[r] b) : r.Reaches a b 1
```

`SetRel.Reaches.trans` (lemma, [line 84](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L84))

> Reachability is transitive, and the step bounds add up.

```lean
lemma trans (h : r.Reaches a b m) (h' : r.Reaches b c n) : r.Reaches a c (m + n)
```

`SetRel.Reaches.mono` (lemma, [line 90](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L90))

> The step bound can be increased.

```lean
lemma mono (h : r.Reaches a b m) (hn : m ≤ n) : r.Reaches a b n
```

`SetRel.Reaches.mapRefl` (lemma, [line 96](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L96))

> Let `f` be a map such that for every step of `r` from `x` to `y`, either `f x` steps to `f y`
> in `r'` or `f x = f y`. Then `f` preserves reachability, with the same step bound.

```lean
lemma mapRefl (f : r.Hom (SetRel.id ∪ r')) (h : r.Reaches a b n) : r'.Reaches (f a) (f b) n
```

`SetRel.ReachesWithin` (definition, [line 105](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L105))

> `r.ReachesWithin a b n s` means that `a` reaches `b` in at most `n` steps of `r` without
> leaving `s`. See `reachesWithin_iff` for the statement with a relation series.

```lean
def ReachesWithin (r : SetRel α α) (a b : α) (n : ℕ) (s : Set α) : Prop
```

`SetRel.reachesWithin_iff` (theorem, [line 110](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L110))

> `a` reaches `b` within `s` if and only if there is a relation series of `r` from `a` to `b` of
> length at most `n` that stays within `s`.

```lean
theorem reachesWithin_iff : r.ReachesWithin a b n s ↔
    ∃ p : RelSeries r, p.head = a ∧ p.last = b ∧ p.length ≤ n ∧ p.StaysWithin s
```

`SetRel.ReachesWithin.head_mem` (lemma, [line 121](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L121))

> If `a` reaches `b` within `s`, then `a` lies in `s`.

```lean
lemma head_mem (h : r.ReachesWithin a b n s) : a ∈ s
```

`SetRel.ReachesWithin.last_mem` (lemma, [line 125](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L125))

> If `a` reaches `b` within `s`, then `b` lies in `s`.

```lean
lemma last_mem (h : r.ReachesWithin a b n s) : b ∈ s
```

`SetRel.ReachesWithin.refl` (lemma, [line 130](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L130))

> An element of `s` reaches itself within `s` in zero steps.

```lean
lemma refl (ha : a ∈ s) : r.ReachesWithin a a 0 s
```

`SetRel.ReachesWithin.single` (lemma, [line 134](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L134))

> If `a` is related to `b` and both lie in `s`, then `a` reaches `b` within `s` in one step.

```lean
lemma single (h : a ~[r] b) (ha : a ∈ s) (hb : b ∈ s) : r.ReachesWithin a b 1 s
```

`SetRel.ReachesWithin.trans` (lemma, [line 138](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L138))

> Reachability within `s` is transitive, and the step bounds add up.

```lean
lemma trans (h : r.ReachesWithin a b m s) (h' : r.ReachesWithin b c n s) :
    r.ReachesWithin a c (m + n) s
```

`SetRel.ReachesWithin.head` (lemma, [line 144](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L144))

> If `a` lies in `s` and is related to `b`, and `b` reaches `c` within `s`, then `a` reaches `c`
> within `s` in one more step.

```lean
lemma head (h : a ~[r] b) (ha : a ∈ s) (h' : r.ReachesWithin b c n s) :
    r.ReachesWithin a c (n + 1) s
```

`SetRel.ReachesWithin.mapRefl` (lemma, [line 150](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L150))

> The version of `Reaches.mapRefl` within sets: if `f` also maps `s` into `u`, then it sends
> reachability within `s` to reachability within `u`.

```lean
lemma mapRefl (f : r.Hom (SetRel.id ∪ r')) (h : r.ReachesWithin a b n s)
    (hf : Set.MapsTo f s u) : r'.ReachesWithin (f a) (f b) n u
```

`SetRel.ReachesWithin.map` (lemma, [line 157](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L157))

> A relation homomorphism that maps `s` into `u` sends reachability within `s` to reachability
> within `u`.

```lean
lemma map (f : r.Hom r') (h : r.ReachesWithin a b n s) (hf : Set.MapsTo f s u) :
    r'.ReachesWithin (f a) (f b) n u
```

`SetRel.ReachesWithin.mono` (lemma, [line 162](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean#L162))

> The step bound and the set can both be enlarged.

```lean
lemma mono (h : r.ReachesWithin a b m s) (hn : m ≤ n) (hs : s ⊆ t) : r.ReachesWithin a b n t
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Order/RelSeries.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Order/RelSeries.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Order.RelSeries.json)
