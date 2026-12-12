---
catalog: module
lean: HasAddResidual, HasMulResidual, HasMulResidual.mul_left_gc, HasMulResidual.mul_right_gc, HasMulResidual.le_leftMulResidual_mul, HasMulResidual.le_rightMulResidual_mul, HasMulResidual.leftMulResidual_mul_le, HasMulResidual.mul_rightMulResidual_le, HasMulResidual.leftMulResidual_mono, HasMulResidual.rightMulResidual_mono, HasMulResidual.leftMulResidual_mono_right, HasMulResidual.rightMulResidual_mono_right, HasMulResidual.leftMulResidual_anti_left, HasMulResidual.rightMulResidual_anti_left, HasMulResidual.one_leftMulResidual, HasMulResidual.one_rightMulResidual, HasMulResidual.mul_leftMulResidual, HasMulResidual.mul_rightMulResidual, HasMulResidual.leftMulResidual_rightMulResidual_assoc, HasMulResidual.mul_bot, HasMulResidual.bot_mul, HasMulResidual.bot_leftMulResidual, HasMulResidual.bot_rightMulResidual, HasMulResidual.leftMulResidual_top, HasMulResidual.rightMulResidual_top, HasMulResidual.mul_sup, HasMulResidual.sup_mul, HasMulResidual.leftMulResidual_inf, HasMulResidual.rightMulResidual_inf, HasMulResidual.sup_leftMulResidual, HasMulResidual.sup_rightMulResidual, HasMulResidual.mul_sSup, HasMulResidual.sSup_mul, HasMulResidual.mul_iSup, HasMulResidual.iSup_mul, HasMulResidual.leftMulResidual_sInf, HasMulResidual.rightMulResidual_sInf, HasMulResidual.leftMulResidual_iInf, HasMulResidual.rightMulResidual_iInf, HasMulResidual.sSup_leftMulResidual, HasMulResidual.sSup_rightMulResidual, HasMulResidual.iSup_leftMulResidual, HasMulResidual.iSup_rightMulResidual, HasMulResidual.leftMulResidual_eq_sSup, HasMulResidual.rightMulResidual_eq_sSup, HasMulResidual.ofSSupDistrib
statement: formalized
proof: formalized
---

# Theory of quantales and residuals

`Cslib.Foundations.Order.Residual`, in [Cslib/Foundations/Order/Residual.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean), by Thomas Waring.

> A *residual* is a right adjoint (in the order sense) to multiplication. If the underlying type is a
> complete lattice, the existence of a left (resp. right) residual is equivalent to a distributive
> law for `(· * a)` (resp `(a * ·)`) over arbitrary joins --- such structures are called *quantales*
> and appear in point-free topology, logic and computer science.
>
> This file will become obsolete if
> [Mathlib PR #46713](https://github.com/leanprover-community/mathlib4/pull/46713) is merged.
>
> ## Main definitions
>
> * `HasMulResidual` and `HasAddResidual` : classes for types whose multiplication (resp. addition)
>   has a right adjoint;
>
> * `HasMulResidual.ofSSupDistrib` and `HasAddResidual.ofSSupDistrib` : constructors for
>   `Has{Mul/Add}Residual` on a complete lattice whose multiplication (resp. addition) distributes
>   over `sSup`.
>
> ## Notation
>
> * `x ⇨ₗ y` : the `leftMulResidual` of `y` over `x`;
>
> * `x ⇨ᵣ y` : the `rightMulResidual` of `y` over `x`;
>
> ## References
>
> * [Galatos et al, *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*][Galatos2007]

`HasAddResidual` (class, [line 50](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L50))

> A type has an additive residual if addition on the left and right have right adjoints.

```lean
class HasAddResidual (α : Type*) [Add α] [LE α] where
  /-- A left (additive) residual is an operation `· ⇨ₗ ·` such that `a ≤ b ⇨ₗ c ↔ a + b ≤ c`. -/
  leftAddResidual (a b : α) : α
  le_leftAddResidual_iff {a b c : α} : a ≤ leftAddResidual b c ↔ a + b ≤ c
  /-- A right (additive) residual is an operation `· ⇨ᵣ ·` such that `a ≤ b ⇨ᵣ c ↔ b + a ≤ c`. -/
  rightAddResidual (a b : α) : α
  le_rightAddResidual_iff {a b c : α} : a ≤ rightAddResidual b c ↔ b + a ≤ c
```

`HasMulResidual` (class, [line 61](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L61))

> A type has a multiplicative residual if multiplication on the left and right have right
> adjoints.

```lean
class HasMulResidual (α : Type*) [Mul α] [LE α] where
  /-- A left (multiplicative) residual is an operation `· ⇨ₗ ·` such that
  `a ≤ b ⇨ₗ c ↔ a * b ≤ c`. -/
  leftMulResidual (a b : α) : α
  le_leftMulResidual_iff {a b c : α} : a ≤ leftMulResidual b c ↔ a * b ≤ c
  /-- A right (multiplicative) residual is an operation `· ⇨ᵣ ·` such that
  `a ≤ b ⇨ᵣ c ↔ b * a ≤ c`. -/
  rightMulResidual (a b : α) : α
  le_rightMulResidual_iff {a b c : α} : a ≤ rightMulResidual b c ↔ b * a ≤ c
```

`HasMulResidual.mul_left_gc` (lemma, [line 84](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L84))

```lean
lemma mul_left_gc (a : α) : GaloisConnection (· * a) (a ⇨ₗ ·)
```

`HasMulResidual.mul_right_gc` (lemma, [line 88](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L88))

```lean
lemma mul_right_gc (a : α) : GaloisConnection (a * ·) (a ⇨ᵣ ·)
```

`HasMulResidual.le_leftMulResidual_mul` (lemma, [line 92](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L92))

```lean
lemma le_leftMulResidual_mul (a b : α) : a ≤ b ⇨ₗ a * b
```

`HasMulResidual.le_rightMulResidual_mul` (lemma, [line 96](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L96))

```lean
lemma le_rightMulResidual_mul (a b : α) : b ≤ a ⇨ᵣ a * b
```

`HasMulResidual.leftMulResidual_mul_le` (lemma, [line 100](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L100))

```lean
lemma leftMulResidual_mul_le (a b : α) : (a ⇨ₗ b) * a ≤ b
```

`HasMulResidual.mul_rightMulResidual_le` (lemma, [line 104](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L104))

```lean
lemma mul_rightMulResidual_le (a b : α) : a * (a ⇨ᵣ b) ≤ b
```

`HasMulResidual.leftMulResidual_mono` (lemma, [line 116](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L116))

```lean
lemma leftMulResidual_mono {a b c d : α} (hab : a ≤ b) (hcd : c ≤ d) : b ⇨ₗ c ≤ a ⇨ₗ d
```

`HasMulResidual.rightMulResidual_mono` (lemma, [line 120](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L120))

```lean
lemma rightMulResidual_mono {a b c d : α} (hab : a ≤ b) (hcd : c ≤ d) : b ⇨ᵣ c ≤ a ⇨ᵣ d
```

`HasMulResidual.leftMulResidual_mono_right` (lemma, [line 124](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L124))

```lean
lemma leftMulResidual_mono_right {a b c : α} (h : b ≤ c) : a ⇨ₗ b ≤ a ⇨ₗ c
```

`HasMulResidual.rightMulResidual_mono_right` (lemma, [line 128](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L128))

```lean
lemma rightMulResidual_mono_right {a b c : α} (h : b ≤ c) : a ⇨ᵣ b ≤ a ⇨ᵣ c
```

`HasMulResidual.leftMulResidual_anti_left` (lemma, [line 132](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L132))

```lean
lemma leftMulResidual_anti_left {a b c : α} (h : a ≤ b) : b ⇨ₗ c ≤ a ⇨ₗ c
```

`HasMulResidual.rightMulResidual_anti_left` (lemma, [line 136](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L136))

```lean
lemma rightMulResidual_anti_left {a b c : α} (h : a ≤ b) : b ⇨ᵣ c ≤ a ⇨ᵣ c
```

`HasMulResidual.one_leftMulResidual` (lemma, [line 140](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L140))

```lean
lemma one_leftMulResidual {α : Type*} [MulOneClass α] [PartialOrder α] [HasMulResidual α] {a : α} :
  1 ⇨ₗ a = a
```

`HasMulResidual.one_rightMulResidual` (lemma, [line 144](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L144))

```lean
lemma one_rightMulResidual {α : Type*} [MulOneClass α] [PartialOrder α] [HasMulResidual α] {a : α} :
  1 ⇨ᵣ a = a
```

`HasMulResidual.mul_leftMulResidual` (lemma, [line 148](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L148))

```lean
lemma mul_leftMulResidual {α : Type*} [Semigroup α] [PartialOrder α] [HasMulResidual α]
    {a b c : α} : a * b ⇨ₗ c = a ⇨ₗ b ⇨ₗ c
```

`HasMulResidual.mul_rightMulResidual` (lemma, [line 153](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L153))

```lean
lemma mul_rightMulResidual {α : Type*} [Semigroup α] [PartialOrder α] [HasMulResidual α]
    {a b c : α} : a * b ⇨ᵣ c = b ⇨ᵣ a ⇨ᵣ c
```

`HasMulResidual.leftMulResidual_rightMulResidual_assoc` (lemma, [line 158](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L158))

```lean
lemma leftMulResidual_rightMulResidual_assoc {α : Type*} [Semigroup α] [PartialOrder α]
    [HasMulResidual α] {a b c : α} : a ⇨ₗ b ⇨ᵣ c = b ⇨ᵣ a ⇨ₗ c
```

`HasMulResidual.mul_bot` (lemma, [line 165](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L165))

```lean
lemma mul_bot [OrderBot α] {a : α} : a * ⊥ = ⊥
```

`HasMulResidual.bot_mul` (lemma, [line 168](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L168))

```lean
lemma bot_mul [OrderBot α] {a : α} : ⊥ * a = ⊥
```

`HasMulResidual.bot_leftMulResidual` (lemma, [line 176](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L176))

```lean
lemma bot_leftMulResidual [BoundedOrder α] {a : α} : ⊥ ⇨ₗ a = ⊤
```

`HasMulResidual.bot_rightMulResidual` (lemma, [line 180](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L180))

```lean
lemma bot_rightMulResidual [BoundedOrder α] {a : α} : ⊥ ⇨ᵣ a = ⊤
```

`HasMulResidual.leftMulResidual_top` (lemma, [line 184](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L184))

```lean
lemma leftMulResidual_top [OrderTop α] {a : α} : a ⇨ₗ ⊤ = ⊤
```

`HasMulResidual.rightMulResidual_top` (lemma, [line 187](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L187))

```lean
lemma rightMulResidual_top [OrderTop α] {a : α} : a ⇨ᵣ ⊤ = ⊤
```

`HasMulResidual.mul_sup` (lemma, [line 190](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L190))

```lean
lemma mul_sup {α : Type*} [Mul α] [SemilatticeSup α] [HasMulResidual α] {a b c : α} :
  a * (b ⊔ c) = a * b ⊔ a * c
```

`HasMulResidual.sup_mul` (lemma, [line 194](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L194))

```lean
lemma sup_mul {α : Type*} [Mul α] [SemilatticeSup α] [HasMulResidual α] {a b c : α} :
  (a ⊔ b) * c = a * c ⊔ b * c
```

`HasMulResidual.leftMulResidual_inf` (lemma, [line 198](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L198))

```lean
lemma leftMulResidual_inf {α : Type*} [Mul α] [SemilatticeInf α] [HasMulResidual α] {a b c : α} :
  a ⇨ₗ b ⊓ c = (a ⇨ₗ b) ⊓ (a ⇨ₗ c)
```

`HasMulResidual.rightMulResidual_inf` (lemma, [line 202](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L202))

```lean
lemma rightMulResidual_inf {α : Type*} [Mul α] [SemilatticeInf α] [HasMulResidual α] {a b c : α} :
  a ⇨ᵣ b ⊓ c = (a ⇨ᵣ b) ⊓ (a ⇨ᵣ c)
```

`HasMulResidual.sup_leftMulResidual` (lemma, [line 206](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L206))

```lean
lemma sup_leftMulResidual {α : Type*} [Mul α] [Lattice α] [HasMulResidual α] {a b c : α} :
    a ⊔ b ⇨ₗ c = (a ⇨ₗ c) ⊓ (b ⇨ₗ c)
```

`HasMulResidual.sup_rightMulResidual` (lemma, [line 211](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L211))

```lean
lemma sup_rightMulResidual {α : Type*} [Mul α] [Lattice α] [HasMulResidual α] {a b c : α} :
    a ⊔ b ⇨ᵣ c = (a ⇨ᵣ c) ⊓ (b ⇨ᵣ c)
```

`HasMulResidual.mul_sSup` (lemma, [line 218](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L218))

```lean
lemma mul_sSup {a : α} {s : Set α} : a * sSup s = ⨆ b ∈ s, a * b
```

`HasMulResidual.sSup_mul` (lemma, [line 221](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L221))

```lean
lemma sSup_mul {a : α} {s : Set α} : sSup s * a = ⨆ b ∈ s, b * a
```

`HasMulResidual.mul_iSup` (lemma, [line 224](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L224))

```lean
lemma mul_iSup {a : α} {f : ι → α} : a * ⨆ i, f i = ⨆ i, a * f i
```

`HasMulResidual.iSup_mul` (lemma, [line 227](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L227))

```lean
lemma iSup_mul {a : α} {f : ι → α} : (⨆ i, f i) * a = ⨆ i, f i * a
```

`HasMulResidual.leftMulResidual_sInf` (lemma, [line 230](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L230))

```lean
lemma leftMulResidual_sInf {a : α} {s : Set α} : a ⇨ₗ sInf s = ⨅ b ∈ s, a ⇨ₗ b
```

`HasMulResidual.rightMulResidual_sInf` (lemma, [line 234](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L234))

```lean
lemma rightMulResidual_sInf {a : α} {s : Set α} : a ⇨ᵣ sInf s = ⨅ b ∈ s, a ⇨ᵣ b
```

`HasMulResidual.leftMulResidual_iInf` (lemma, [line 238](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L238))

```lean
lemma leftMulResidual_iInf {a : α} {f : ι → α} : a ⇨ₗ ⨅ i, f i = ⨅ i, a ⇨ₗ f i
```

`HasMulResidual.rightMulResidual_iInf` (lemma, [line 242](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L242))

```lean
lemma rightMulResidual_iInf {a : α} {f : ι → α} : a ⇨ᵣ ⨅ i, f i = ⨅ i, a ⇨ᵣ f i
```

`HasMulResidual.sSup_leftMulResidual` (lemma, [line 246](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L246))

```lean
lemma sSup_leftMulResidual {a : α} {s : Set α} : sSup s ⇨ₗ a = ⨅ b ∈ s, b ⇨ₗ a
```

`HasMulResidual.sSup_rightMulResidual` (lemma, [line 250](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L250))

```lean
lemma sSup_rightMulResidual {a : α} {s : Set α} : sSup s ⇨ᵣ a = ⨅ b ∈ s, b ⇨ᵣ a
```

`HasMulResidual.iSup_leftMulResidual` (lemma, [line 254](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L254))

```lean
lemma iSup_leftMulResidual {a : α} {f : ι → α} : (⨆ i, f i) ⇨ₗ a = ⨅ i, f i ⇨ₗ a
```

`HasMulResidual.iSup_rightMulResidual` (lemma, [line 258](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L258))

```lean
lemma iSup_rightMulResidual {a : α} {f : ι → α} : (⨆ i, f i) ⇨ᵣ a = ⨅ i, f i ⇨ᵣ a
```

`HasMulResidual.leftMulResidual_eq_sSup` (lemma, [line 284](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L284))

```lean
lemma leftMulResidual_eq_sSup {a b : α} : a ⇨ₗ b = sSup {c | c * a ≤ b}
```

`HasMulResidual.rightMulResidual_eq_sSup` (lemma, [line 289](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L289))

```lean
lemma rightMulResidual_eq_sSup {a b : α} : a ⇨ᵣ b = sSup {c | a * c ≤ b}
```

`HasMulResidual.ofSSupDistrib` (definition, [line 297](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean#L297))

> Construct multiplicative residuals on a complete lattice equipped with a multiplication
> distributing over `sSup`.

```lean
protected def ofSSupDistrib {α : Type*} [Mul α] [CompleteLattice α]
    (hl : ∀ (a : α) (s : Set α), a * sSup s = ⨆ b ∈ s, a * b)
    (hr : ∀ (a : α) (s : Set α), sSup s * a = ⨆ b ∈ s, b * a) : HasMulResidual α
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Order/Residual.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Order/Residual.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Order.Residual.json)
