---
declaration: theorem
origin: cited
lean: Kourovka.«21.2».kourovka_21_2
statement: formalized
---

# Conjecture 21.2

> by M. Amiri
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 21.2.

*Quoted from [FormalConjectures/Kourovka/21_2.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_2.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.2».kourovka_21_2`

Open: stated without proof.

> Let $S$ be a finite simple group, and let $G$ be a finite group for which there exists a
> bijection $f:G\to S$ such that $|x|$ divides $|f(x)|$ for all $x\in G$. Must $G$ necessarily be
> simple?
>
> Here $|x|$ is the order of the element $x$. A cyclic group of prime order is a finite simple
> group. If $S$ is such a group then $|G| = |S|$ is prime, so $G$ is simple.

```lean
theorem kourovka_21_2 :
    ∀ (S : Type) (_ : Group S), Finite S → IsSimpleGroup S →
      ∀ (G : Type) (_ : Group G), Finite G →
        (∃ f : G ≃ S, ∀ x : G, orderOf x ∣ orderOf (f x)) → IsSimpleGroup G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_2.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_2.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_2.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_2.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
