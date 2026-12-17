---
declaration: module
origin: cited
lean: Finset.sum4_comm12, Finset.sum4_comm23, Finset.sum4_comm34, Finset.sum3_comm12, Finset.sum3_comm23, Finset.sum_ite_mul, Finset.sum_mul_ite, Finset.sum_ite_mul'
statement: formalized
proof: formalized
---

# Permutations and collapses of finite sums

The module `PhyslibAlpha.Mathematics.ForMathlib.Finset`, [PhyslibAlpha/Mathematics/ForMathlib/Finset.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean): 8 declarations, 8 with a docstring.

> Exchanging adjacent sums in a threefold or fourfold iterated sum, and collapsing a sum to its one
> surviving term.

## i. Overview

> A tensor computation contracts over several indices at once, and the order in which the results
> suggest carrying them out is rarely the order in which the indices appear in the expressions.
> `Finset.sum_comm` exchanges the two innermost sums of a nested sum; the results here record the
> exchanges between the other adjacent pairs, so that each contraction can be rearranged without a
> bespoke chain of rewrites. A contraction with the Kronecker delta produces a sum in which a single
> term survives, and the results of Section B likewise move the surviving factor out of the sum
> without an `if`-laden case split at the call site.

## ii. Key results

> - `Finset.sum4_comm12`, `Finset.sum4_comm23`, `Finset.sum4_comm34` : exchange an adjacent pair of
>   the four sums in `∑ a, ∑ b, ∑ c, ∑ d, f a b c d`.
> - `Finset.sum3_comm12`, `Finset.sum3_comm23` : the same for three nested sums.
> - `Finset.sum_ite_mul`, `Finset.sum_mul_ite`, `Finset.sum_ite_mul'` : the sum of a single switched
>   on term, with the factor on either side of the summand, equals that factor times the surviving
>   summand.

## iv. References

> None: this file collects elementary reorderings of finite sums.

## A. Interchanges of adjacent sums

> Each result is one or two applications of `Finset.sum_comm` under the agreed binders.

**`Finset.sum4_comm12`**, a lemma, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean#L60).

> Exchange the first two of four nested sums.

```lean
lemma sum4_comm12 {ι M : Type*} [Fintype ι] [AddCommMonoid M] (f : ι → ι → ι → ι → M) :
    (∑ a, ∑ b, ∑ c, ∑ d, f a b c d) = ∑ b, ∑ a, ∑ c, ∑ d, f a b c d
```

**`Finset.sum4_comm23`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean#L65).

> Exchange the second and third of four nested sums.

```lean
lemma sum4_comm23 {ι M : Type*} [Fintype ι] [AddCommMonoid M] (f : ι → ι → ι → ι → M) :
    (∑ a, ∑ b, ∑ c, ∑ d, f a b c d) = ∑ a, ∑ c, ∑ b, ∑ d, f a b c d
```

**`Finset.sum4_comm34`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean#L70).

> Exchange the third and fourth of four nested sums.

```lean
lemma sum4_comm34 {ι M : Type*} [Fintype ι] [AddCommMonoid M] (f : ι → ι → ι → ι → M) :
    (∑ a, ∑ b, ∑ c, ∑ d, f a b c d) = ∑ a, ∑ b, ∑ d, ∑ c, f a b c d
```

**`Finset.sum3_comm12`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean#L75).

> Exchange the first two of three nested sums.

```lean
lemma sum3_comm12 {ι M : Type*} [Fintype ι] [AddCommMonoid M] (f : ι → ι → ι → M) :
    (∑ a, ∑ b, ∑ c, f a b c) = ∑ b, ∑ a, ∑ c, f a b c
```

**`Finset.sum3_comm23`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean#L80).

> Exchange the second and third of three nested sums.

```lean
lemma sum3_comm23 {ι M : Type*} [Fintype ι] [AddCommMonoid M] (f : ι → ι → ι → M) :
    (∑ a, ∑ b, ∑ c, f a b c) = ∑ a, ∑ c, ∑ b, f a b c
```

## B. Sums with a single surviving term

> An index equality inside a summand switches all but one term off. The three results below move a
> factor through such a sum, and differ only in where the factor stands and in the direction the
> equality is written: the unprimed ones read `b = l` as Mathlib's `Finset.sum_ite_eq` does, and the
> primed one reads `l = b` as `Finset.sum_ite_eq'` does.

**`Finset.sum_ite_mul`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean#L97).

> A sum in which a single term survives, with the factor on the left and the index equality read
> `b = l`: `∑_l (if b = l then a else 0) * Y l = a * Y b`.

```lean
lemma sum_ite_mul {ι M : Type*} [Fintype ι] [DecidableEq ι] [Semiring M]
    (b : ι) (a : M) (Y : ι → M) :
    (∑ l, (if b = l then a else 0) * Y l) = a * Y b
```

**`Finset.sum_mul_ite`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean#L113).

> A sum in which a single term survives, with the factor on the right: the mirror image of
> `Finset.sum_ite_mul` under commutativity of multiplication,
> `∑_l Y l * (if l = b then a else 0) = Y b * a`.

```lean
lemma sum_mul_ite {ι M : Type*} [Fintype ι] [DecidableEq ι] [Semiring M]
    (b : ι) (a : M) (Y : ι → M) :
    (∑ l, Y l * (if l = b then a else 0)) = Y b * a
```

**`Finset.sum_ite_mul'`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean#L128).

> A sum in which a single term survives, with the factor on the left and the index equality read
> `l = b` as in Mathlib's `Finset.sum_ite_eq'`; the primed version of `Finset.sum_ite_mul`.

```lean
lemma sum_ite_mul' {ι M : Type*} [Fintype ι] [DecidableEq ι] [Semiring M]
    (b : ι) (a : M) (Y : ι → M) :
    (∑ l, (if l = b then a else 0) * Y l) = a * Y b
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Mathematics/ForMathlib/Finset.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Mathematics/ForMathlib/Finset.lean)
