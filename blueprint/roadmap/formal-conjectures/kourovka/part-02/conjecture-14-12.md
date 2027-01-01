---
declaration: theorem
origin: cited
lean: Kourovka.«14.12».kourovka_14_12
statement: formalized
---

# Conjecture 14.12

> by V. G. Bardakov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 14.12.

*Quoted from [FormalConjectures/Kourovka/14_12.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_12.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `Kourovka.«14.12».kourovka_14_12`

Open: stated without proof.

> (Yu. I. Merzlyakov, J. S. Birman). Is it true that all braid groups $B_{n}$, $n\geqslant 3$, are
> conjugacy separable?

```lean
theorem kourovka_14_12 :
    ∀ n : ℕ, 3 ≤ n → IsConjugacySeparable (BraidGroup n)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_12.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_12.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/14_12.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_12.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
