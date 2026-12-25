---
declaration: theorem
origin: cited
lean: Kourovka.«16.4».kourovka_16_4
statement: formalized
---

# Conjecture 16.4

> by Z. Arad
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 16.4.
>
> - [BFM24] A. Beltrán, M. J. Felipe and C. Melchor, *Some problems about products of conjugacy
>   classes in finite groups*, [arXiv:2402.08131](https://arxiv.org/abs/2402.08131) (2024).

*Quoted from [FormalConjectures/Kourovka/16_4.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/16_4.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«16.4».kourovka_16_4`

Open: stated without proof.

> Let $G$ be a finite group with $C,D$ two nontrivial conjugacy classes such that $CD$ is also a
> conjugacy class. Can $G$ be a non-abelian simple group?
>
> A conjugacy class is nontrivial if it is not the class of the identity element. The hypothesis
> `∃ x y : G, x * y ≠ y * x` says that $G$ is non-abelian.
>
> Arad and Herzog conjectured that the answer is "no". See [BFM24] for a survey of results on
> products of conjugacy classes.

```lean
theorem kourovka_16_4 :
    ∃ (G : Type) (_ : Group G), Finite G ∧ IsSimpleGroup G ∧ (∃ x y : G, x * y ≠ y * x) ∧
      ∃ C D E : ConjClasses G, C ≠ ConjClasses.mk 1 ∧ D ≠ ConjClasses.mk 1 ∧
        C.carrier * D.carrier = E.carrier
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/16_4.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/16_4.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/16_4.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/16_4.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
