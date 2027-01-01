---
declaration: theorem
origin: cited
lean: Mathoverflow519996.mathoverflow_519996
statement: formalized
---

# Mathoverflow 519996

> Let $A$ be a finite set of integers greater than $1$, and let $T(A)$ be the set of elements
> $a \in A$ that divide the least common multiple of $A \setminus \{a\}$. For consecutive primes
> $p < q$, applying $T$ twice to the integers strictly between $p$ and $q$ is conjectured to give
> the empty set.
>
> *References:*
> - [mathoverflow/519996](https://mathoverflow.net/questions/519996), asked by user
>   [*MaximkaRpeka123*](https://mathoverflow.net/users/561042/maximkarpeka123).

*Quoted from [FormalConjectures/Mathoverflow/519996.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519996.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow519996.mathoverflow_519996`

Open: stated without proof.

> For consecutive primes $p < q$, applying $T$ twice to the integers strictly between them
> leaves the empty set.

```lean
theorem mathoverflow_519996 :
    ∀ p q : ℕ, p.Prime → q.Prime → p < q →
      (∀ r : ℕ, p < r → r < q → ¬ r.Prime) →
      T (T (Finset.Ioo p q)) = ∅
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519996.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519996.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519996.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519996.lean)
- [mathoverflow/519996](https://mathoverflow.net/questions/519996)
