---
declaration: theorem
origin: cited
lean: Kourovka.«13.53».kourovka_13_53
statement: formalized
---

# Conjecture 13.53

> by A. I. Sozutov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 13.53.

*Quoted from [FormalConjectures/Kourovka/13_53.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/13_53.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«13.53».kourovka_13_53`

Open: stated without proof.

> Let $a,\,b$ be elements of finite order of the infinite group $G=\left\lt a,\,b\right>$. Is it true
> that there are infinitely many elements $g\in G$ such that the subgroup $\left\lt a,\,b^{g}\right>$
> is infinite?
>
> Here $b^{g} = g^{-1}bg$. Since $g$ runs over all of $G$, the other convention $gbg^{-1}$ gives
> the same question.

```lean
theorem kourovka_13_53 :
    ∀ (G : Type) (_ : Group G), Infinite G → ∀ a b : G, IsOfFinOrder a → IsOfFinOrder b →
      Subgroup.closure {a, b} = ⊤ →
        {g : G | Infinite (Subgroup.closure {a, g⁻¹ * b * g})}.Infinite
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/13_53.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/13_53.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/13_53.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/13_53.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
