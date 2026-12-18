---
declaration: theorem
origin: cited
lean: Kourovka.«17.41».kourovka_17_41a, Kourovka.«17.41».kourovka_17_41b, Kourovka.«17.41».kourovka_17_41.variants.maximal
statement: formalized
---

# Conjecture 17.41

> by E. P. Vdovin
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 17.41.
>
> - [Bur21] T. C. Burness, *Base sizes for primitive groups with soluble stabilisers*,
>   Algebra Number Theory, 15, no. 7 (2021), 1755–1807.
>
> See also Problem 21.4 of the notebook, which asks the same question for five possibly different
> solvable subgroups $H_1, \ldots, H_5$.

*Quoted from [FormalConjectures/Kourovka/17_41.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_41.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved.

## `Kourovka.«17.41».kourovka_17_41a`

Open: stated without proof.

> Let $S$ be a solvable subgroup of a finite group $G$ that has no nontrivial solvable normal
> subgroups. (a) (L. Babai, A. J. Goodman, L. Pyber). Do there always exist seven conjugates of $S$
> whose intersection is trivial?
>
> The conjugates need not be distinct, so "seven conjugates" means at most seven conjugates.
> A positive answer to part (b) gives a positive answer to this part.

```lean
theorem kourovka_17_41a :
    ∀ (G : Type) (_ : Group G), Finite G →
      (∀ N : Subgroup G, N.Normal → Group.IsSolvable N → N = ⊥) →
      ∀ S : Subgroup G, Group.IsSolvable S →
        ∃ x : Fin 7 → G, (⨅ i, S.map (MulAut.conj (x i)).toMonoidHom) = ⊥
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_41.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_41.lean#L47).

## `Kourovka.«17.41».kourovka_17_41b`

Open: stated without proof.

> Let $S$ be a solvable subgroup of a finite group $G$ that has no nontrivial solvable normal
> subgroups. (b) Do there always exist five conjugates of $S$ whose intersection is trivial?
>
> The conjugates need not be distinct, so "five conjugates" means at most five conjugates.

```lean
theorem kourovka_17_41b :
    ∀ (G : Type) (_ : Group G), Finite G →
      (∀ N : Subgroup G, N.Normal → Group.IsSolvable N → N = ⊥) →
      ∀ S : Subgroup G, Group.IsSolvable S →
        ∃ x : Fin 5 → G, (⨅ i, S.map (MulAut.conj (x i)).toMonoidHom) = ⊥
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_41.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_41.lean#L61).

## `Kourovka.«17.41».kourovka_17_41.variants.maximal`

Solved: stated here without proof.

> Part (b) has a positive answer if $S$ is a maximal subgroup of $G$ [Bur21].

```lean
theorem kourovka_17_41.variants.maximal :
    ∀ (G : Type) (_ : Group G), Finite G →
      (∀ N : Subgroup G, N.Normal → Group.IsSolvable N → N = ⊥) →
      ∀ S : Subgroup G, IsCoatom S → Group.IsSolvable S →
        ∃ x : Fin 5 → G, (⨅ i, S.map (MulAut.conj (x i)).toMonoidHom) = ⊥
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_41.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_41.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/17_41.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_41.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
