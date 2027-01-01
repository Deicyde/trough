---
declaration: theorem
origin: cited
lean: Kourovka.«2.45».kourovka_2_45
statement: formalized
---

# Problem 2.45

> by Yu. I. Merzlyakov
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 2.45.

*Quoted from [FormalConjectures/Kourovka/2_45.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/2_45.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `Kourovka.«2.45».kourovka_2_45`

Open: stated without proof.

> (b) (P. Hall). If the marginal subgroup $v^*(G)$ has finite index in $G$, is the verbal subgroup
> $v(G)$ finite?
>
> Hall also conjectured that the order of $v(G)$ divides a power of the index. Yu. G. Kleiman
> (1983) gave counterexamples to that divisibility statement, but the question of finiteness
> remains open.

```lean
theorem kourovka_2_45 :
    ∀ (k : ℕ) (v : FreeGroup (Fin k)) (G : Type) [Group G],
      (Group.marginalSubgroup G v).FiniteIndex →
        Finite (Group.verbalSubgroup {FreeGroup.map (Fin.val : Fin k → ℕ) v} G)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/2_45.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/2_45.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/2_45.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/2_45.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
