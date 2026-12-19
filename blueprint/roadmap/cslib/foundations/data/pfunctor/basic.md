---
catalog: module
lean: PFunctor.ext, PFunctor.const, PFunctor.const_apply, PFunctor.monomial, PFunctor.monomial_A, PFunctor.monomial_B, PFunctor.instZeroPFunctor, PFunctor.instIsEmptyZeroPFunctor, PFunctor.instOnePFunctor, PFunctor.instUniqueOneA, PFunctor.instIsEmptyOneB, PFunctor.C, PFunctor.linear, PFunctor.selfMonomial, PFunctor.purePower, PFunctor.y, PFunctor.C_pempty, PFunctor.C_punit, PFunctor.linear_punit, PFunctor.selfMonomial_punit, PFunctor.purePower_punit, PFunctor.add, PFunctor.instHAddPFunctor, PFunctor.add_eq_add, PFunctor.prod, PFunctor.instHMulPFunctor, PFunctor.prod_eq_mul, PFunctor.Unary, PFunctor.Unary.fun_eq_const, PFunctor.DecidableEqChildren, PFunctor.mkUnary
statement: formalized
proof: formalized
---

# Polynomial Functors

`Cslib.Foundations.Data.PFunctor.Basic`, in [Cslib/Foundations/Data/PFunctor/Basic.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean), by Fabrizio Montesi, Devon Tuma, Quang Dao.

> Definitions of common `PFunctor` constructions:
> - `monomial A B`: constant direction `B` for any shape `a : A`
> - `P + Q`: shapes are a disjoint sum, directions are defined by sum elimination on `a : P.A ⊕ Q.A`
> - `P * Q`: shapes are pairs of underlying shapes, directions are a disjoint sum over both shapes.
>
> Special cases `C`, `linear`, `selfMonomial`, `purePower`, the indeterminate `y`,
> and canonical choices of `0` and `1` are defined as abbreviations or instances over `monomial`.
> The scoped notations `A y^ B` and `y^ B` denote `monomial A B` and `purePower B`, respectively.
>
> The child-map API includes `const`, `Unary`, and `DecidableEqChildren`.

`PFunctor.ext` (theorem, [line 37](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L37))

> Two polynomial functors are equal if their head types are equal and their child types
> agree over that equality.

```lean
theorem ext {P Q : PFunctor.{uA, uB}} (h : P.A = Q.A) (h' : ∀ a, P.B a = Q.B (h ▸ a)) :
    P = Q
```

`PFunctor.const` (definition, [line 43](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L43))

> The constant child map for `a`.

```lean
def const {P : PFunctor} (a : P.A) (x : α) : P.B a → α
```

`PFunctor.const_apply` (theorem, [line 46](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L46))

```lean
theorem const_apply {P : PFunctor} (a : P.A) (x : α) (i : P.B a) : PFunctor.const a x i = x
```

`PFunctor.monomial` (abbreviation, [line 51](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L51))

> The monomial `PFunctor` with head type `A` and constant `B` for any `a : A`.

```lean
abbrev monomial (A : Type uA) (B : Type uB) : PFunctor
```

`PFunctor.monomial_A` (lemma, [line 55](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L55))

```lean
lemma monomial_A (A : Type uA) (B : Type uB) : (monomial A B).A = A
```

`PFunctor.monomial_B` (lemma, [line 57](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L57))

```lean
lemma monomial_B (A : Type uA) (B : Type uB) (a : (monomial A B).A) :
    (monomial A B).B a = B
```

`PFunctor.instZeroPFunctor` (instance, [line 66](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L66))

> The zero polynomial functor, defined as `A = PEmpty` and `B _ = PEmpty`, is the identity with
> respect to sum (up to equivalence).

```lean
instance instZeroPFunctor : Zero PFunctor
```

`PFunctor.instIsEmptyZeroPFunctor` (instance, [line 70](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L70))

```lean
instance instIsEmptyZeroPFunctor : IsEmpty (0 : PFunctor.{uA, 0}).A
```

`PFunctor.instOnePFunctor` (instance, [line 79](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L79))

> The unit polynomial functor, defined as `A = PUnit` and `B _ = PEmpty`, is the identity with
> respect to product (up to equivalence).

```lean
instance instOnePFunctor : One PFunctor
```

`PFunctor.instUniqueOneA` (instance, [line 81](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L81))

```lean
instance instUniqueOneA : Unique (1 : PFunctor.{uA, 0}).A
```

`PFunctor.instIsEmptyOneB` (instance, [line 83](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L83))

```lean
instance instIsEmptyOneB (a : (1 : PFunctor.{uA, uB}).A) : IsEmpty ((1 : PFunctor.{uA, uB}).B a)
```

`PFunctor.C` (abbreviation, [line 89](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L89))

> The constant polynomial functor `P(y) = A y^ PEmpty = A`.

```lean
abbrev C (A : Type uA) : PFunctor
```

`PFunctor.linear` (abbreviation, [line 92](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L92))

> The linear polynomial functor `P(y) = A y`.

```lean
abbrev linear (A : Type uA) : PFunctor
```

`PFunctor.selfMonomial` (abbreviation, [line 95](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L95))

> The self-monomial polynomial functor `P(y) = S y^ S`.

```lean
abbrev selfMonomial (S : Type uA) : PFunctor.{uA, uA}
```

`PFunctor.purePower` (abbreviation, [line 98](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L98))

> The pure-power polynomial functor `y^ B`, representable on `B`.

```lean
abbrev purePower (B : Type uB) : PFunctor
```

`PFunctor.y` (abbreviation, [line 104](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L104))

> The indeterminate polynomial functor `P(y) = y`, the identity with respect to
> composition and tensor product (up to equivalence).

```lean
abbrev y : PFunctor
```

`PFunctor.C_pempty` (lemma, [line 111](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L111))

```lean
lemma C_pempty : C PEmpty = 0
```

`PFunctor.C_punit` (lemma, [line 113](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L113))

```lean
lemma C_punit : C PUnit = 1
```

`PFunctor.linear_punit` (lemma, [line 115](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L115))

```lean
lemma linear_punit : linear PUnit = y
```

`PFunctor.selfMonomial_punit` (lemma, [line 117](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L117))

```lean
lemma selfMonomial_punit : selfMonomial PUnit = y
```

`PFunctor.purePower_punit` (lemma, [line 119](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L119))

```lean
lemma purePower_punit : purePower PUnit = y
```

`PFunctor.add` (definition, [line 128](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L128))

> The sum of two polynomial functors `P` and `Q`, written as `P + Q`,
> defined as the sum of the head types and the dependent sum recursor for the child types.
>
> The child universes must agree. The named spelling `P.add Q` can elaborate in contexts where
> `P + Q` fails to infer universes, such as under `PFunctor.W`; see `CslibTests.PFunctor`.

```lean
def add (P : PFunctor.{uA₁, uB}) (Q : PFunctor.{uA₂, uB}) :
    PFunctor.{max uA₁ uA₂, uB}
```

`PFunctor.instHAddPFunctor` (instance, [line 132](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L132))

```lean
instance instHAddPFunctor :
    HAdd PFunctor.{uA₁, uB} PFunctor.{uA₂, uB} PFunctor.{max uA₁ uA₂, uB}
```

`PFunctor.add_eq_add` (lemma, [line 138](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L138))

```lean
lemma add_eq_add (P : PFunctor.{uA₁, uB}) (Q : PFunctor.{uA₂, uB}) :
    P.add Q = P + Q
```

`PFunctor.prod` (definition, [line 147](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L147))

> The product of two polynomial functors `P` and `Q`, written as `P * Q`,
> defined as the product of the head types and the sum of the child types.

```lean
def prod (P : PFunctor.{uA₁, uB₁}) (Q : PFunctor.{uA₂, uB₂}) :
    PFunctor.{max uA₁ uA₂, max uB₁ uB₂}
```

`PFunctor.instHMulPFunctor` (instance, [line 150](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L150))

```lean
instance instHMulPFunctor :
    HMul PFunctor.{uA₁, uB₁} PFunctor.{uA₂, uB₂} PFunctor.{max uA₁ uA₂, max uB₁ uB₂}
```

`PFunctor.prod_eq_mul` (lemma, [line 154](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L154))

```lean
lemma prod_eq_mul (P : PFunctor.{uA₁, uB₁}) (Q : PFunctor.{uA₂, uB₂}) :
    P.prod Q = P * Q
```

`PFunctor.Unary` (class, [line 162](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L162))

> A polynomial functor is unary if all child types have exactly one element.

```lean
class Unary (P : PFunctor) where
  unary (a : P.A) : Unique (P.B a)
```

`PFunctor.Unary.fun_eq_const` (theorem, [line 167](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L167))

```lean
theorem Unary.fun_eq_const [Unary P]
    (a : P.A) (f : P.B a → α) : f = fun _ => f default
```

`PFunctor.DecidableEqChildren` (class, [line 173](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L173))

> A polynomial functor has children with decidable equality.

```lean
class DecidableEqChildren (P : PFunctor) where
  decidableEq (a : P.A) : DecidableEq (P.B a)
```

`PFunctor.mkUnary` (abbreviation, [line 183](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean#L183))

> Constructs a unary polynomial functor.

```lean
abbrev mkUnary (A : Type*) : PFunctor
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Data/PFunctor/Basic.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/PFunctor/Basic.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Data.PFunctor.Basic.json)
