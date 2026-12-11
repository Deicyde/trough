---
declaration: theorem
origin: cited
lean: StableFieldConjecture.isStableRing_of_isAlgClosed, StableFieldConjecture.stable_field_conjecture
statement: formalized
---

# Stable field conjecture

> A structure's first-order theory is model-theoretically stable when no partitioned formula defines
> arbitrarily long finite half-graphs (Shelah's order property; see
> `FirstOrder.Ring.IsStableRing`). Every algebraically closed field is stable in `Language.ring`
> ([Ma02, Example 4.1.14]; [Wikipedia: Stable theory](https://en.wikipedia.org/wiki/Stable_theory)).
> Motivated by the classification of superstable fields [CS80], the **stable field conjecture**
> (listed on [Wikipedia's unsolved problems list](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Model_theory_and_formal_languages))
> states that any infinite field $K$ whose
> theory in `Language.ring` is stable must be separably closed (`IsSepClosed K`). Finite fields are
> excluded because every finite ring is automatically stable while no finite field is separably
> closed.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Model_theory_and_formal_languages)
>   (model-theory section, stating the stable field conjecture)
> - [Wikipedia: Stable theory](https://en.wikipedia.org/wiki/Stable_theory)
>   (order-property characterization and stability of algebraically closed fields)
> - [CS80] G. Cherlin and S. Shelah, *Superstable fields and groups*, Ann. Math. Logic **18**
>   (1980), no. 3, 227–270.
> - [Ma02] D. Marker, *Model Theory: An Introduction*, Graduate Texts in Mathematics **217**,
>   Springer, 2002, Example 4.1.14.

*Quoted from [FormalConjectures/Wikipedia/StableFieldConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/StableFieldConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 textbook result. It also has 4 test statements, counted here but not shown.

## `StableFieldConjecture.isStableRing_of_isAlgClosed`

Textbook result, stated without proof.

> Every algebraically closed field is model-theoretically stable in `Language.ring`
> ([Ma02, Example 4.1.14]; see [Wikipedia: Stable theory](https://en.wikipedia.org/wiki/Stable_theory)).

```lean
theorem isStableRing_of_isAlgClosed (K : Type*) [Field K] [IsAlgClosed K] :
    FirstOrder.Ring.IsStableRing K
```

Category `textbook`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Wikipedia/StableFieldConjecture.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/StableFieldConjecture.lean#L99).

## `StableFieldConjecture.stable_field_conjecture`

Open: stated without proof.

> **Stable field conjecture** ([CS80];
> [Wikipedia](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Model_theory_and_formal_languages)).
> Any infinite field $K$ that is stable in `Language.ring` is separably closed (`IsSepClosed K`).

```lean
theorem stable_field_conjecture (K : Type*) [Field K] [Infinite K]
    (hK : FirstOrder.Ring.IsStableRing K) :
    IsSepClosed K
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Wikipedia/StableFieldConjecture.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/StableFieldConjecture.lean#L107).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/StableFieldConjecture.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/StableFieldConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Model_theory_and_formal_languages)
