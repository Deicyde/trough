---
catalog: module
lean: Cslib.Logic.Kleene.Value, Cslib.Logic.Kleene.Value.le_def, Cslib.Logic.Kleene.Value.top_eq_true, Cslib.Logic.Kleene.Value.bot_eq_false, Cslib.Logic.Kleene.Value.false_lt_unknown, Cslib.Logic.Kleene.Value.unknown_lt_true, Cslib.Logic.Kleene.Value.false_inf, Cslib.Logic.Kleene.Value.inf_false, Cslib.Logic.Kleene.Value.true_inf, Cslib.Logic.Kleene.Value.inf_true, Cslib.Logic.Kleene.Value.true_sup, Cslib.Logic.Kleene.Value.sup_true, Cslib.Logic.Kleene.Value.false_sup, Cslib.Logic.Kleene.Value.sup_false, Cslib.Logic.Kleene.Value.inf_eq_true_iff, Cslib.Logic.Kleene.Value.sup_eq_true_iff, Cslib.Logic.Kleene.Value.sup_eq_false_iff, Cslib.Logic.Kleene.Value.compl_true, Cslib.Logic.Kleene.Value.compl_false, Cslib.Logic.Kleene.Value.compl_unknown, Cslib.Logic.Kleene.Value.compl_compl, Cslib.Logic.Kleene.Value.compl_eq_true_iff, Cslib.Logic.Kleene.Value.compl_eq_false_iff, Cslib.Logic.Kleene.Value.compl_antitone, Cslib.Logic.Kleene.Value.compl_inf, Cslib.Logic.Kleene.Value.compl_sup, Cslib.Logic.Kleene.Value.ofBool, Cslib.Logic.Kleene.Value.ofBool_true, Cslib.Logic.Kleene.Value.ofBool_false, Cslib.Logic.Kleene.Value.ofBool_injective, Cslib.Logic.Kleene.Value.ofBool_inj, Cslib.Logic.Kleene.Value.ofBool_ne_unknown, Cslib.Logic.Kleene.Value.unknown_ne_ofBool, Cslib.Logic.Kleene.Value.ofBool_not, Cslib.Logic.Kleene.Value.ofBool_and, Cslib.Logic.Kleene.Value.ofBool_or, Cslib.Logic.Kleene.Value.InfoLE, Cslib.Logic.Kleene.Value.infoLE_def, Cslib.Logic.Kleene.Value.InfoLE.refl, Cslib.Logic.Kleene.Value.InfoLE.trans, Cslib.Logic.Kleene.Value.InfoLE.antisymm, Cslib.Logic.Kleene.Value.unknown_infoLE, Cslib.Logic.Kleene.Value.infoLE_unknown_iff, Cslib.Logic.Kleene.Value.ofBool_infoLE_iff, Cslib.Logic.Kleene.Value.true_infoLE_iff, Cslib.Logic.Kleene.Value.false_infoLE_iff, Cslib.Logic.Kleene.Value.InfoLE.compl, Cslib.Logic.Kleene.Value.InfoLE.inf, Cslib.Logic.Kleene.Value.InfoLE.sup, Cslib.Logic.Kleene.Value.infoLE_compl_of_extends, Cslib.Logic.Kleene.Value.eq_compl_of_extends, Cslib.Logic.Kleene.Value.infoLE_inf_of_extends, Cslib.Logic.Kleene.Value.infoLE_sup_of_extends, Cslib.Logic.Kleene.Value.toOption, Cslib.Logic.Kleene.Value.toOption_true, Cslib.Logic.Kleene.Value.toOption_false, Cslib.Logic.Kleene.Value.toOption_unknown, Cslib.Logic.Kleene.Value.toOption_ofBool, Cslib.Logic.Kleene.Value.toOption_symm_some, Cslib.Logic.Kleene.Value.toOption_symm_none, Cslib.Logic.Kleene.Value.toOption_eq_none_iff, Cslib.Logic.Kleene.Value.toOption_eq_some_iff, Cslib.Logic.Kleene.Value.toOption_compl, Cslib.Logic.Kleene.Value.toOption_symm_infoLE_iff
statement: formalized
proof: formalized
---

# Truth values of Kleene's strong three-valued logic

`Cslib.Logics.Kleene.Basic`, in [Cslib/Logics/Kleene/Basic.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean), by Jesse Alama.

> The truth values of Kleene's strong three-valued logic (K3) [Kleene1952], as an algebra: a bounded
> linear order `false < unknown < true`, the truth order, with a complement. Meet `⊓`, join `⊔` and
> complement `ᶜ` are Kleene's conjunction, disjunction and negation.
>
> These are also the truth values of SQL [Codd1979], where a comparison involving `NULL` evaluates
> to `unknown`, and `AND`, `OR` and `NOT` are the meet, join and complement defined here.
>
> In the information order `⊑`, `unknown` lies below both definite values, which are incomparable.
> Every operation is monotone in it, and `⊓`, `⊔` and `ᶜ` are the greatest monotone extensions of
> `&&`, `||` and `!`. Under `⊑`, `Kleene.Value` is the flat domain on `Bool`, so these results could
> be subsumed under a general development of domain theory.
>
> ## Main definitions
>
> - `Kleene.Value`: the three truth values.
> - `Compl Kleene.Value`: the complement, which swaps `true` and `false` and fixes `unknown`.
> - `Kleene.Value.ofBool`: the embedding of `Bool`.
> - `Kleene.Value.InfoLE`, written `⊑`: the information order.
> - `Kleene.Value.toOption`: the equivalence with `Option Bool`, `unknown` as `none`.
>
> ## Main results
>
> - `LinearOrder Kleene.Value`, `BoundedOrder Kleene.Value`: the truth order.
> - `Kleene.Value.compl_inf`, `Kleene.Value.compl_sup`: the De Morgan laws.
> - `Kleene.Value.ofBool_and` and friends: `ofBool` commutes with the operations.
> - `IsPartialOrder Kleene.Value Kleene.Value.InfoLE`, `Kleene.Value.InfoLE.inf` and friends: the
>   information order is a partial order in which every operation is monotone.
> - `Kleene.Value.infoLE_inf_of_extends` and friends: `⊓`, `⊔` and `ᶜ` are the greatest monotone
>   extensions of `&&`, `||` and `!`.
> - `Kleene.Value.eq_compl_of_extends`: `ᶜ` is the only monotone extension of `!`.
>
> ## References
>
> - [Kleene1952] S. C. Kleene, *Introduction to Metamathematics*, §64.
> - [Codd1979] E. F. Codd, *Extending the database relational model to capture more meaning*.

`Cslib.Logic.Kleene.Value` (inductive type, [line 59](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L59))

> A truth value of Kleene's strong three-valued logic.

```lean
inductive Value where
  | true
  | false
  | unknown
  deriving DecidableEq, Repr, Fintype
```

> ### The truth order

`Cslib.Logic.Kleene.Value.le_def` (theorem, [line 72](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L72))

```lean
theorem le_def {a b : Value} : a ≤ b ↔ a = b ∨ a = .false ∨ b = .true
```

`Cslib.Logic.Kleene.Value.top_eq_true` (theorem, [line 90](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L90))

```lean
theorem top_eq_true : (⊤ : Value) = .true
```

`Cslib.Logic.Kleene.Value.bot_eq_false` (theorem, [line 91](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L91))

```lean
theorem bot_eq_false : (⊥ : Value) = .false
```

`Cslib.Logic.Kleene.Value.false_lt_unknown` (theorem, [line 93](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L93))

```lean
theorem false_lt_unknown : (.false : Value) < .unknown
```

`Cslib.Logic.Kleene.Value.unknown_lt_true` (theorem, [line 95](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L95))

```lean
theorem unknown_lt_true : (.unknown : Value) < .true
```

> ### Meet and join

`Cslib.Logic.Kleene.Value.false_inf` (theorem, [line 99](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L99))

```lean
theorem false_inf (a : Value) : .false ⊓ a = .false
```

`Cslib.Logic.Kleene.Value.inf_false` (theorem, [line 100](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L100))

```lean
theorem inf_false (a : Value) : a ⊓ .false = .false
```

`Cslib.Logic.Kleene.Value.true_inf` (theorem, [line 101](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L101))

```lean
theorem true_inf (a : Value) : .true ⊓ a = a
```

`Cslib.Logic.Kleene.Value.inf_true` (theorem, [line 102](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L102))

```lean
theorem inf_true (a : Value) : a ⊓ .true = a
```

`Cslib.Logic.Kleene.Value.true_sup` (theorem, [line 104](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L104))

```lean
theorem true_sup (a : Value) : .true ⊔ a = .true
```

`Cslib.Logic.Kleene.Value.sup_true` (theorem, [line 105](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L105))

```lean
theorem sup_true (a : Value) : a ⊔ .true = .true
```

`Cslib.Logic.Kleene.Value.false_sup` (theorem, [line 106](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L106))

```lean
theorem false_sup (a : Value) : .false ⊔ a = a
```

`Cslib.Logic.Kleene.Value.sup_false` (theorem, [line 107](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L107))

```lean
theorem sup_false (a : Value) : a ⊔ .false = a
```

`Cslib.Logic.Kleene.Value.inf_eq_true_iff` (theorem, [line 109](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L109))

```lean
theorem inf_eq_true_iff {a b : Value} : a ⊓ b = .true ↔ a = .true ∧ b = .true
```

`Cslib.Logic.Kleene.Value.sup_eq_true_iff` (theorem, [line 112](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L112))

```lean
theorem sup_eq_true_iff {a b : Value} : a ⊔ b = .true ↔ a = .true ∨ b = .true
```

`Cslib.Logic.Kleene.Value.sup_eq_false_iff` (theorem, [line 115](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L115))

```lean
theorem sup_eq_false_iff {a b : Value} : a ⊔ b = .false ↔ a = .false ∧ b = .false
```

> ### Complement

`Cslib.Logic.Kleene.Value.compl_true` (theorem, [line 127](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L127))

```lean
theorem compl_true : (Value.true)ᶜ = .false
```

`Cslib.Logic.Kleene.Value.compl_false` (theorem, [line 128](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L128))

```lean
theorem compl_false : (Value.false)ᶜ = .true
```

`Cslib.Logic.Kleene.Value.compl_unknown` (theorem, [line 129](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L129))

```lean
theorem compl_unknown : (Value.unknown)ᶜ = .unknown
```

`Cslib.Logic.Kleene.Value.compl_compl` (theorem, [line 131](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L131))

```lean
protected theorem compl_compl (a : Value) : aᶜᶜ = a
```

`Cslib.Logic.Kleene.Value.compl_eq_true_iff` (theorem, [line 133](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L133))

```lean
theorem compl_eq_true_iff {a : Value} : aᶜ = .true ↔ a = .false
```

`Cslib.Logic.Kleene.Value.compl_eq_false_iff` (theorem, [line 135](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L135))

```lean
theorem compl_eq_false_iff {a : Value} : aᶜ = .false ↔ a = .true
```

`Cslib.Logic.Kleene.Value.compl_antitone` (theorem, [line 138](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L138))

> The complement reverses the truth order.

```lean
theorem compl_antitone : Antitone fun a : Value => aᶜ
```

`Cslib.Logic.Kleene.Value.compl_inf` (theorem, [line 140](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L140))

```lean
protected theorem compl_inf (a b : Value) : (a ⊓ b)ᶜ = aᶜ ⊔ bᶜ
```

`Cslib.Logic.Kleene.Value.compl_sup` (theorem, [line 141](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L141))

```lean
protected theorem compl_sup (a b : Value) : (a ⊔ b)ᶜ = aᶜ ⊓ bᶜ
```

> ### The embedding of `Bool`

`Cslib.Logic.Kleene.Value.ofBool` (definition, [line 146](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L146))

> The embedding of `Bool`.

```lean
def ofBool : Bool → Value
```

`Cslib.Logic.Kleene.Value.ofBool_true` (theorem, [line 150](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L150))

```lean
theorem ofBool_true : ofBool Bool.true = .true
```

`Cslib.Logic.Kleene.Value.ofBool_false` (theorem, [line 151](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L151))

```lean
theorem ofBool_false : ofBool Bool.false = .false
```

`Cslib.Logic.Kleene.Value.ofBool_injective` (theorem, [line 153](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L153))

```lean
theorem ofBool_injective : Function.Injective ofBool
```

`Cslib.Logic.Kleene.Value.ofBool_inj` (theorem, [line 155](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L155))

```lean
theorem ofBool_inj {a b : Bool} : ofBool a = ofBool b ↔ a = b
```

`Cslib.Logic.Kleene.Value.ofBool_ne_unknown` (theorem, [line 157](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L157))

```lean
theorem ofBool_ne_unknown (b : Bool) : ofBool b ≠ .unknown
```

`Cslib.Logic.Kleene.Value.unknown_ne_ofBool` (theorem, [line 158](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L158))

```lean
theorem unknown_ne_ofBool (b : Bool) : .unknown ≠ ofBool b
```

`Cslib.Logic.Kleene.Value.ofBool_not` (theorem, [line 161](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L161))

```lean
theorem ofBool_not (b : Bool) : ofBool (!b) = (ofBool b)ᶜ
```

`Cslib.Logic.Kleene.Value.ofBool_and` (theorem, [line 164](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L164))

```lean
theorem ofBool_and (a b : Bool) : ofBool (a && b) = ofBool a ⊓ ofBool b
```

`Cslib.Logic.Kleene.Value.ofBool_or` (theorem, [line 167](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L167))

```lean
theorem ofBool_or (a b : Bool) : ofBool (a || b) = ofBool a ⊔ ofBool b
```

> ### The information order

`Cslib.Logic.Kleene.Value.InfoLE` (definition, [line 173](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L173))

> The information order: `unknown` lies below every value, and the definite values are
> incomparable. It is distinct from the truth order `≤`.

```lean
def InfoLE (a b : Value) : Prop
```

`Cslib.Logic.Kleene.Value.infoLE_def` (theorem, [line 177](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L177))

```lean
theorem infoLE_def {a b : Value} : a ⊑ b ↔ a = .unknown ∨ a = b
```

`Cslib.Logic.Kleene.Value.InfoLE.refl` (theorem, [line 181](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L181))

```lean
protected theorem InfoLE.refl (a : Value) : a ⊑ a
```

`Cslib.Logic.Kleene.Value.InfoLE.trans` (theorem, [line 183](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L183))

```lean
protected theorem InfoLE.trans {a b c : Value} : a ⊑ b → b ⊑ c → a ⊑ c
```

`Cslib.Logic.Kleene.Value.InfoLE.antisymm` (theorem, [line 185](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L185))

```lean
protected theorem InfoLE.antisymm {a b : Value} : a ⊑ b → b ⊑ a → a = b
```

`Cslib.Logic.Kleene.Value.unknown_infoLE` (theorem, [line 193](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L193))

> `unknown` is the least informative value.

```lean
theorem unknown_infoLE (a : Value) : .unknown ⊑ a
```

`Cslib.Logic.Kleene.Value.infoLE_unknown_iff` (theorem, [line 195](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L195))

```lean
theorem infoLE_unknown_iff {a : Value} : a ⊑ .unknown ↔ a = .unknown
```

`Cslib.Logic.Kleene.Value.ofBool_infoLE_iff` (theorem, [line 199](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L199))

> Definite values are maximal in the information order.

```lean
theorem ofBool_infoLE_iff {x : Bool} {b : Value} : ofBool x ⊑ b ↔ b = ofBool x
```

`Cslib.Logic.Kleene.Value.true_infoLE_iff` (theorem, [line 202](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L202))

```lean
theorem true_infoLE_iff {b : Value} : .true ⊑ b ↔ b = .true
```

`Cslib.Logic.Kleene.Value.false_infoLE_iff` (theorem, [line 203](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L203))

```lean
theorem false_infoLE_iff {b : Value} : .false ⊑ b ↔ b = .false
```

> ### Monotonicity in the information order

`Cslib.Logic.Kleene.Value.InfoLE.compl` (theorem, [line 207](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L207))

```lean
protected theorem InfoLE.compl {a a' : Value} (h : a ⊑ a') : aᶜ ⊑ a'ᶜ
```

`Cslib.Logic.Kleene.Value.InfoLE.inf` (theorem, [line 209](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L209))

```lean
protected theorem InfoLE.inf {a a' b b' : Value} (ha : a ⊑ a') (hb : b ⊑ b') :
    a ⊓ b ⊑ a' ⊓ b'
```

`Cslib.Logic.Kleene.Value.InfoLE.sup` (theorem, [line 212](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L212))

```lean
protected theorem InfoLE.sup {a a' b b' : Value} (ha : a ⊑ a') (hb : b ⊑ b') :
    a ⊔ b ⊑ a' ⊔ b'
```

> ### Greatest monotone extensions

`Cslib.Logic.Kleene.Value.infoLE_compl_of_extends` (theorem, [line 219](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L219))

> The complement is the greatest extension of Boolean negation that is monotone in the
> information order.

```lean
theorem infoLE_compl_of_extends {f : Value → Value}
    (mono : ∀ {a a'}, a ⊑ a' → f a ⊑ f a')
    (ext : ∀ x : Bool, f (ofBool x) = ofBool (!x)) (a : Value) : f a ⊑ aᶜ
```

`Cslib.Logic.Kleene.Value.eq_compl_of_extends` (theorem, [line 227](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L227))

> The complement is the only extension of Boolean negation that is monotone in the information
> order.

```lean
theorem eq_compl_of_extends {f : Value → Value}
    (mono : ∀ {a a'}, a ⊑ a' → f a ⊑ f a')
    (ext : ∀ x : Bool, f (ofBool x) = ofBool (!x)) (a : Value) : f a = aᶜ
```

`Cslib.Logic.Kleene.Value.infoLE_inf_of_extends` (theorem, [line 235](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L235))

> The meet is the greatest extension of Boolean conjunction that is monotone in the information
> order.

```lean
theorem infoLE_inf_of_extends {f : Value → Value → Value}
    (mono : ∀ {a a' b b'}, a ⊑ a' → b ⊑ b' → f a b ⊑ f a' b')
    (ext : ∀ x y : Bool, f (ofBool x) (ofBool y) = ofBool (x && y))
    (a b : Value) : f a b ⊑ a ⊓ b
```

`Cslib.Logic.Kleene.Value.infoLE_sup_of_extends` (theorem, [line 245](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L245))

> The join is the greatest extension of Boolean disjunction that is monotone in the information
> order.

```lean
theorem infoLE_sup_of_extends {f : Value → Value → Value}
    (mono : ∀ {a a' b b'}, a ⊑ a' → b ⊑ b' → f a b ⊑ f a' b')
    (ext : ∀ x y : Bool, f (ofBool x) (ofBool y) = ofBool (x || y))
    (a b : Value) : f a b ⊑ a ⊔ b
```

> ### The equivalence with `Option Bool`

`Cslib.Logic.Kleene.Value.toOption` (definition, [line 256](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L256))

> `Kleene.Value` is `Option Bool`: the definite values as `some`, `unknown` as `none`.

```lean
def toOption : Value ≃ Option Bool
```

`Cslib.Logic.Kleene.Value.toOption_true` (theorem, [line 268](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L268))

```lean
theorem toOption_true : toOption .true = some Bool.true
```

`Cslib.Logic.Kleene.Value.toOption_false` (theorem, [line 269](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L269))

```lean
theorem toOption_false : toOption .false = some Bool.false
```

`Cslib.Logic.Kleene.Value.toOption_unknown` (theorem, [line 270](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L270))

```lean
theorem toOption_unknown : toOption .unknown = none
```

`Cslib.Logic.Kleene.Value.toOption_ofBool` (theorem, [line 271](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L271))

```lean
theorem toOption_ofBool (b : Bool) : toOption (ofBool b) = some b
```

`Cslib.Logic.Kleene.Value.toOption_symm_some` (theorem, [line 274](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L274))

```lean
theorem toOption_symm_some (b : Bool) :
    toOption.symm (some b) = ofBool b
```

`Cslib.Logic.Kleene.Value.toOption_symm_none` (theorem, [line 276](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L276))

```lean
theorem toOption_symm_none : toOption.symm none = .unknown
```

`Cslib.Logic.Kleene.Value.toOption_eq_none_iff` (theorem, [line 278](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L278))

```lean
theorem toOption_eq_none_iff {a : Value} : toOption a = none ↔ a = .unknown
```

`Cslib.Logic.Kleene.Value.toOption_eq_some_iff` (theorem, [line 281](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L281))

```lean
theorem toOption_eq_some_iff {a : Value} {b : Bool} :
    toOption a = some b ↔ a = ofBool b
```

`Cslib.Logic.Kleene.Value.toOption_compl` (theorem, [line 285](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L285))

```lean
theorem toOption_compl (a : Value) :
    toOption aᶜ = (toOption a).map Bool.not
```

`Cslib.Logic.Kleene.Value.toOption_symm_infoLE_iff` (theorem, [line 289](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean#L289))

> The information order, read through `toOption`.

```lean
theorem toOption_symm_infoLE_iff {o o' : Option Bool} :
    toOption.symm o ⊑ toOption.symm o' ↔ o = none ∨ o = o'
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Logics/Kleene/Basic.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Kleene/Basic.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Logics.Kleene.Basic.json)
