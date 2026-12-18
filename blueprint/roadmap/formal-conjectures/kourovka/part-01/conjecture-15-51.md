---
declaration: theorem
origin: cited
lean: Kourovka.«15.51».kourovka_15_51
statement: formalized
---

# Conjecture 15.51

> by V. D. Mazurov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 15.51.

*Quoted from [FormalConjectures/Kourovka/15_51.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_51.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«15.51».kourovka_15_51`

Open: stated without proof.

> Suppose that $G$ is a periodic group satisfying the identity $[x,y]^{5}=1$. Is then the derived
> subgroup $[G,G]$ a $5$-group?
>
> A group is periodic if every element has finite order, and it is a $5$-group if the order of
> every element is a power of $5$. The identity does not depend on the convention for commutators,
> because $x^{-1}y^{-1}xy$ is the commutator $aba^{-1}b^{-1}$ of $a = x^{-1}$ and $b = y^{-1}$.

```lean
theorem kourovka_15_51 :
    ∀ (G : Type) (_ : Group G), IsMulTorsion G → (∀ x y : G, ⁅x, y⁆ ^ 5 = 1) →
      IsPGroup 5 (commutator G)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/15_51.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_51.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/15_51.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_51.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
