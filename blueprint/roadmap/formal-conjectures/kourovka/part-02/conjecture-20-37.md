---
declaration: theorem
origin: cited
lean: Kourovka.«20.37».kourovka_20_37
statement: formalized
---

# Conjecture 20.37

> by M. H. Hooshmand
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50), Problem 20.37.
> See also Problem 19.35 in the Archive of solved problems of the notebook.
>
> The notebook records that any minimal counterexample must be a simple group without prime-index
> subgroups [BGV20], [Ho21].
>
> - [BGV20] R. R. Bildanov, V. A. Goryachenko and A. V. Vasil'ev, Siberian Electron. Math. Rep.,
>   17 (2020), 683–689.
> - [Ho21] M. H. Hooshmand, Commun. Algebra, 49, no. 7 (2021), 2927–2933.

*Quoted from [FormalConjectures/Kourovka/20_37.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_37.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«20.37».kourovka_20_37`

Open: stated without proof.

> Is it true that for every finite group $G$ and every factorization $|G| = ab$ there exist
> subsets $A, B \subseteq G$ with $|A| = a$ and $|B| = b$ such that $G = AB$?

```lean
theorem kourovka_20_37 :
    ∀ (G : Type) (_ : Group G), Finite G → ∀ a b : ℕ, Nat.card G = a * b →
      ∃ A B : Set G, A.ncard = a ∧ B.ncard = b ∧ A * B = Set.univ
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_37.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_37.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_37.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_37.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50)
