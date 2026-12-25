---
declaration: theorem
origin: cited
lean: Kourovka.«11.56a».kourovka_11_56a
statement: formalized
---

# Conjecture 11.56(a)

> by A. Mann
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 11.56.

*Quoted from [FormalConjectures/Kourovka/11_56a.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/11_56a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«11.56a».kourovka_11_56a`

Open: stated without proof.

> Does every infinite residually finite group contain an infinite abelian subgroup?
>
> This is equivalent to the following: does every infinite residually finite group contain a
> non-identity element with an infinite centralizer? Part (b), about residually $p$-groups, is not
> stated here.

```lean
theorem kourovka_11_56a :
    ∀ (G : Type) (_ : Group G), Infinite G → Group.ResiduallyFinite G →
      ∃ H : Subgroup G, Infinite H ∧ ∀ x ∈ H, ∀ y ∈ H, x * y = y * x
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_56a.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/11_56a.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/11_56a.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/11_56a.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
