---
catalog: module
lean: Cslib.RelationAlgebra.WCommute, Cslib.RelationAlgebra.WCommute.le, Commute.wcommute, Cslib.RelationAlgebra.WCommute.star_swap, Cslib.RelationAlgebra.WCommute.star_star_iff, Cslib.RelationAlgebra.WCommute.one_right, Cslib.RelationAlgebra.WCommute.one_left, Cslib.RelationAlgebra.WCommute.sup_right, Cslib.RelationAlgebra.WCommute.sup_left, Cslib.RelationAlgebra.WCommute.reflGen_right, Cslib.RelationAlgebra.WCommute.reflGen_left, Cslib.RelationAlgebra.WCommute.reflGen, Cslib.RelationAlgebra.WCommute.isRelTrans_mul, Cslib.RelationAlgebra.wcommute_of_isRelTrans_mul, Cslib.RelationAlgebra.wcommute_transGen_of_mul_le, Cslib.RelationAlgebra.transGen_wcommute_of_mul_le, Cslib.RelationAlgebra.WCommute.transGen_right, Cslib.RelationAlgebra.WCommute.transGen_left, Cslib.RelationAlgebra.WCommute.transGen, Cslib.RelationAlgebra.wcommute_reflTransGen_of_mul_le, Cslib.RelationAlgebra.reflTransGen_wcommute_of_mul_le, Cslib.RelationAlgebra.WCommute.reflTransGen_right, Cslib.RelationAlgebra.WCommute.reflTransGen_left, Cslib.RelationAlgebra.WCommute.reflTransGen, Cslib.RelationAlgebra.WCommute.reflTransGen_sup_eq, Cslib.RelationAlgebra.IsRelWF.reflTransGen_wcommute_of_mul_le_reflTransGen_mul, Cslib.RelationAlgebra.reflTransGen_mul_reflTransGen_eq_sup, Cslib.RelationAlgebra.wcommute_reflTransGen_of_mul_le_reflGen_mul, Cslib.RelationAlgebra.wcommute_reflTransGen_of_mul_le_one, SetRel.diamondCommute_iff, SetRel.diamond_iff, SetRel.commute_iff, SetRel.confluent_iff, SetRel.semiCommute_iff, SetRel.semiConfluent_iff, SetRel.churchRosser_iff, SetRel.locallyCommute_iff, SetRel.locallyConfluent_iff, SetRel.stronglyCommute_iff, SetRel.stronglyConfluent_iff
statement: formalized
proof: formalized
---

# Confluence-like results for relation algebras

`Cslib.Foundations.RelationAlgebra.Confluence`, in [Cslib/Foundations/RelationAlgebra/Confluence.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean), by Thomas Waring.

> This module extends the results of `RelationAlgebra.SpecialElements` to results on *confluence*,
> analogous to those in `Relation.Confluence`. The key insight is that the diamond condition
> ```lean4
> def Diamond (r : SetRel α α) : Prop := ∀ x y z, x ~[r] y → x ~[r] z → ∃ w, y ~[r] w ∧ z ~[r] w
> ```
> can be restated as `RelationAlgebra.WCommute (star r) r := star r ○ r ⊆ r ○ star r`. Here we prove
> relation-algebra equivalents of many standard results dealing with confluence (and its two-relation
> generalisation commutation) from term-rewriting theory.
>
> In many cases restating results in these terms suggests natural generalisations: for instance,
> `Relation.Commute.isTrans_join₂_reflTransGen` holds replacing `ReflTransGen ·` with any transitive
> relation --- see `WCommute.isRelTrans_mul`.
>
> ## References
>
> * [Doornbos et al, "A calculational approach to mathematical induction"][Doornbos1997]

> ### Commutation results in relation algebras

`Cslib.RelationAlgebra.WCommute` (abbreviation, [line 42](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L42))

> Weakly commuting elements: this definition relaxes `Commute a b` to an inequality.

```lean
abbrev WCommute {α : Type*} [Mul α] [LE α] (a b : α) : Prop
```

`Cslib.RelationAlgebra.WCommute.le` (lemma, [line 44](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L44))

```lean
lemma WCommute.le {α : Type*} [Mul α] [LE α] {a b : α} (h : WCommute a b) : a * b ≤ b * a
```

`Commute.wcommute` (lemma, [line 46](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L46))

```lean
lemma _root_.Commute.wcommute (h : Commute a b) : WCommute a b
```

`Cslib.RelationAlgebra.WCommute.star_swap` (lemma, [line 48](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L48))

```lean
lemma WCommute.star_swap (h : WCommute a b) : WCommute (star b) (star a)
```

`Cslib.RelationAlgebra.WCommute.star_star_iff` (lemma, [line 51](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L51))

```lean
lemma WCommute.star_star_iff : WCommute (star a) (star b) ↔ WCommute b a
```

`Cslib.RelationAlgebra.WCommute.one_right` (lemma, [line 54](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L54))

```lean
lemma WCommute.one_right (a : α) : WCommute a 1
```

`Cslib.RelationAlgebra.WCommute.one_left` (lemma, [line 56](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L56))

```lean
lemma WCommute.one_left (a : α) : WCommute 1 a
```

`Cslib.RelationAlgebra.WCommute.sup_right` (lemma, [line 58](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L58))

```lean
lemma WCommute.sup_right (hb : WCommute a b) (hc : WCommute a c) : WCommute a (b ⊔ c)
```

`Cslib.RelationAlgebra.WCommute.sup_left` (lemma, [line 61](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L61))

```lean
lemma WCommute.sup_left (ha : WCommute a c) (hb : WCommute b c) : WCommute (a ⊔ b) c
```

`Cslib.RelationAlgebra.WCommute.reflGen_right` (lemma, [line 64](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L64))

```lean
lemma WCommute.reflGen_right (h : WCommute a b) : WCommute a (reflGen b)
```

`Cslib.RelationAlgebra.WCommute.reflGen_left` (lemma, [line 67](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L67))

```lean
lemma WCommute.reflGen_left (h : WCommute a b) : WCommute (reflGen a) b
```

`Cslib.RelationAlgebra.WCommute.reflGen` (lemma, [line 70](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L70))

```lean
protected lemma WCommute.reflGen (h : WCommute a b) : WCommute (reflGen a) (reflGen b)
```

`Cslib.RelationAlgebra.WCommute.isRelTrans_mul` (theorem, [line 76](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L76))

> Taking `a := reflTransGen (star r₂)` and `b := reflTransGen r₁`, this is a relation-algebra
> generalisation of `Relation.Commute.isTrans_join₂_reflTransGen`, noting that `Relation.Commute` is
> symmetric.

```lean
theorem WCommute.isRelTrans_mul [IsRelTrans a] [IsRelTrans b] (h : WCommute a b) :
    IsRelTrans (b * a)
```

`Cslib.RelationAlgebra.wcommute_of_isRelTrans_mul` (theorem, [line 86](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L86))

> A relation-algebra generalisation of the implication
> `IsTrans α (Join₂ (ReflTransGen r₁) (ReflTransGen r₂)) → Commute r₁ r₂` of
> `Relation.commute_equivalents`.

```lean
theorem wcommute_of_isRelTrans_mul [IsRelRefl a] [IsRelRefl b] (hab : IsRelTrans (b * a)) :
    WCommute a b
```

`Cslib.RelationAlgebra.wcommute_transGen_of_mul_le` (lemma, [line 95](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L95))

```lean
lemma wcommute_transGen_of_mul_le (h : a * b ≤ transGen b * a) : WCommute a (transGen b)
```

`Cslib.RelationAlgebra.transGen_wcommute_of_mul_le` (lemma, [line 99](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L99))

```lean
lemma transGen_wcommute_of_mul_le (h : a * b ≤ b * transGen a) : WCommute (transGen a) b
```

`Cslib.RelationAlgebra.WCommute.transGen_right` (lemma, [line 104](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L104))

```lean
lemma WCommute.transGen_right (h : WCommute a b) : WCommute a (transGen b)
```

`Cslib.RelationAlgebra.WCommute.transGen_left` (lemma, [line 108](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L108))

```lean
lemma WCommute.transGen_left (h : WCommute a b) : WCommute (transGen a) b
```

`Cslib.RelationAlgebra.WCommute.transGen` (lemma, [line 112](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L112))

```lean
protected lemma WCommute.transGen (h : WCommute a b) : WCommute (transGen a) (transGen b)
```

`Cslib.RelationAlgebra.wcommute_reflTransGen_of_mul_le` (lemma, [line 115](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L115))

```lean
lemma wcommute_reflTransGen_of_mul_le (h : a * b ≤ reflTransGen b * a) :
    WCommute a (reflTransGen b)
```

`Cslib.RelationAlgebra.reflTransGen_wcommute_of_mul_le` (lemma, [line 122](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L122))

> With `a := star r₁` and `b := reflTransGen r₂` this generalizes
> `Relation.SemiCommute.to_commute`.

```lean
lemma reflTransGen_wcommute_of_mul_le (h : a * b ≤ b * reflTransGen a) :
    WCommute (reflTransGen a) b
```

`Cslib.RelationAlgebra.WCommute.reflTransGen_right` (lemma, [line 129](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L129))

> Relation-algebra equivalent of `Relation.DiamondCommute.diamond_commute_reflTransGen_right`.

```lean
lemma WCommute.reflTransGen_right (h : WCommute a b) : WCommute a (reflTransGen b)
```

`Cslib.RelationAlgebra.WCommute.reflTransGen_left` (lemma, [line 133](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L133))

> Relation-algebra equivalent of `Relation.DiamondCommute.diamond_commute_reflTransGen_left`.

```lean
lemma WCommute.reflTransGen_left (h : WCommute a b) : WCommute (reflTransGen a) b
```

`Cslib.RelationAlgebra.WCommute.reflTransGen` (lemma, [line 137](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L137))

> Relation-algebra equivalent of `Relation.DiamondCommute.to_commute`.

```lean
protected lemma WCommute.reflTransGen (h : WCommute a b) :
    WCommute (reflTransGen a) (reflTransGen b)
```

`Cslib.RelationAlgebra.WCommute.reflTransGen_sup_eq` (theorem, [line 144](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L144))

> A relation-algebra generalisation of the implication
> `Commute r₁ r₂ → ReflTransGen (r₁ ⊔ swap r₂) = Join₂ (ReflTransGen r₁) (ReflTransGen r₂)` of
> `Relation.commute_equivalents`.

```lean
theorem WCommute.reflTransGen_sup_eq (h : WCommute (reflTransGen a) (reflTransGen b)) :
    reflTransGen (a ⊔ b) = reflTransGen b * reflTransGen a
```

`Cslib.RelationAlgebra.IsRelWF.reflTransGen_wcommute_of_mul_le_reflTransGen_mul` (theorem, [line 158](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L158))

> **Newman's lemma** in a relation algebra: this result generalises
> `Relation.LocallyCommute.commute_of_terminating_sup` to relation algebras.

```lean
theorem IsRelWF.reflTransGen_wcommute_of_mul_le_reflTransGen_mul (hwf : IsRelWF (a ⊔ star b))
    (h : a * b ≤ reflTransGen b * reflTransGen a) : WCommute (reflTransGen a) (reflTransGen b)
```

`Cslib.RelationAlgebra.reflTransGen_mul_reflTransGen_eq_sup` (lemma, [line 197](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L197))

> `Relation.ReflTransGen.total_of_right_unique` in a relation algebra, see also
> `SetRel.rightUnique_iff`.

```lean
lemma reflTransGen_mul_reflTransGen_eq_sup (h : a * b ≤ 1) :
    reflTransGen a * reflTransGen b = reflTransGen a ⊔ reflTransGen b
```

`Cslib.RelationAlgebra.wcommute_reflTransGen_of_mul_le_reflGen_mul` (lemma, [line 206](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L206))

> `Relation.StronglyCommute.to_commute` in a relation algebra.

```lean
lemma wcommute_reflTransGen_of_mul_le_reflGen_mul (h : a * b ≤ reflGen b * reflTransGen a) :
    WCommute (reflTransGen a) (reflTransGen b)
```

`Cslib.RelationAlgebra.wcommute_reflTransGen_of_mul_le_one` (theorem, [line 213](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L213))

> `Relation.RightUnique.to_confluent` in a relation algebra.

```lean
theorem wcommute_reflTransGen_of_mul_le_one (h : a * b ≤ 1) :
    WCommute (reflTransGen a) (reflTransGen b)
```

> ### Commutation conditions for `SetRel`

`SetRel.diamondCommute_iff` (theorem, [line 229](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L229))

```lean
theorem diamondCommute_iff :
    Relation.DiamondCommute (· ~[s] ·) (· ~[r] ·) ↔ WCommute (star s) r
```

`SetRel.diamond_iff` (theorem, [line 234](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L234))

```lean
theorem diamond_iff : Relation.Diamond (· ~[r] ·) ↔ WCommute (star r) r
```

`SetRel.commute_iff` (theorem, [line 237](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L237))

```lean
theorem commute_iff : Relation.Commute (· ~[s] ·) (· ~[r] ·) ↔
    WCommute (reflTransGen (star s)) (reflTransGen r)
```

`SetRel.confluent_iff` (theorem, [line 242](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L242))

```lean
theorem confluent_iff : Relation.Confluent (· ~[r] ·) ↔
    WCommute (reflTransGen (star r)) (reflTransGen r)
```

`SetRel.semiCommute_iff` (theorem, [line 246](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L246))

```lean
theorem semiCommute_iff : Relation.SemiCommute (· ~[s] ·) (· ~[r] ·) ↔
    star s * reflTransGen r ⊆ reflTransGen r * reflTransGen (star s)
```

`SetRel.semiConfluent_iff` (theorem, [line 251](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L251))

```lean
theorem semiConfluent_iff : Relation.SemiConfluent (· ~[r] ·) ↔
    star r * reflTransGen r ⊆ reflTransGen r * reflTransGen (star r)
```

`SetRel.churchRosser_iff` (theorem, [line 255](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L255))

```lean
theorem churchRosser_iff : Relation.ChurchRosser (· ~[r] ·) ↔
    reflTransGen (symmGen r) ⊆ reflTransGen r * reflTransGen (star r)
```

`SetRel.locallyCommute_iff` (theorem, [line 260](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L260))

```lean
theorem locallyCommute_iff : Relation.LocallyCommute (· ~[s] ·) (· ~[r] ·) ↔
    star s * r ⊆ reflTransGen r * reflTransGen (star s)
```

`SetRel.locallyConfluent_iff` (theorem, [line 265](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L265))

```lean
theorem locallyConfluent_iff : Relation.LocallyConfluent (· ~[r] ·) ↔
    star r * r ⊆ reflTransGen r * reflTransGen (star r)
```

`SetRel.stronglyCommute_iff` (theorem, [line 269](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L269))

```lean
theorem stronglyCommute_iff : Relation.StronglyCommute (· ~[s] ·) (· ~[r] ·) ↔
    star s * r ⊆ reflGen r * reflTransGen (star s)
```

`SetRel.stronglyConfluent_iff` (theorem, [line 274](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean#L274))

```lean
theorem stronglyConfluent_iff : Relation.StronglyConfluent (· ~[r] ·) ↔
    star r * r ⊆ reflGen r * reflTransGen (star r)
```

## Depends on

- [Element properties for relation algebras](specialelements.md)

## Sources

- [Cslib/Foundations/RelationAlgebra/Confluence.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/RelationAlgebra/Confluence.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.RelationAlgebra.Confluence.json)
