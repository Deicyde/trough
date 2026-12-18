---
declaration: theorem
origin: cited
lean: Kourovka.«19.78».kourovka_19_78
statement: formalized
---

# Conjecture 19.78

> by J.-P. Serre
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 19.78.

*Quoted from [FormalConjectures/Kourovka/19_78.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/19_78.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«19.78».kourovka_19_78`

Open: stated without proof.

> Does there exist an infinite simple subgroup of $SL(2,{\mathbb{Q}})$?
>
> This is a special case of a question which Serge Cantat asked me about “non-algebraic” simple
> subgroups of $GL(n,{\mathbb{C}})$. It is also a special case of 15.57.

```lean
theorem kourovka_19_78 :
    ∃ H : Subgroup (Matrix.SpecialLinearGroup (Fin 2) ℚ), Infinite H ∧ IsSimpleGroup H
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/19_78.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/19_78.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/19_78.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/19_78.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
