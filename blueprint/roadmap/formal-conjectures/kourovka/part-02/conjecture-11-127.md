---
declaration: theorem
origin: cited
lean: Kourovka.«11.127».kourovka_11_127
statement: formalized
---

# Conjecture 11.127

> by V. P. Shunkov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 11.127.

*Quoted from [FormalConjectures/Kourovka/11_127.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_127.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«11.127».kourovka_11_127`

Open: stated without proof.

> Is every group of exponent 12 locally finite?
>
> A group is locally finite if every finitely generated subgroup is finite. The hypothesis
> $g^{12} = 1$ for all $g$ allows exponents that divide $12$; this gives the same question, since
> $G$ is locally finite exactly when $G \times \mathbb{Z}/12$ is, and $G \times \mathbb{Z}/12$ has
> exponent exactly $12$.

```lean
theorem kourovka_11_127 :
    ∀ (G : Type) (_ : Group G), (∀ g : G, g ^ 12 = 1) →
      ∀ s : Finset G, Finite (Subgroup.closure (s : Set G))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_127.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_127.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/11_127.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_127.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
