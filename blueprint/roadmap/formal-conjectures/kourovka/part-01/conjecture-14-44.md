---
declaration: theorem
origin: cited
lean: Kourovka.«14.44».kourovka_14_44
statement: formalized
---

# Conjecture 14.44

> by L. S. Kazarin, J. Sangroniz
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 14.44.
>
> - [Ga70] P. X. Gallagher, *The number of conjugacy classes in a finite group*,
>   Math. Z., 118 (1970), 175–179.
> - [Re08] C. Reid, *A problem in the Kourovka notebook concerning the number of conjugacy classes
>   of a finite group*, [arXiv:0810.5494](https://arxiv.org/abs/0810.5494).

*Quoted from [FormalConjectures/Kourovka/14_44.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_44.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«14.44».kourovka_14_44`

Open: stated without proof.

> Let $k(X)$ denote the number of conjugacy classes of a finite group $X$. Suppose that a finite
> group $G=AB$ is a product of two subgroups $A,B$ of coprime orders. Is it true that
> $k(AB)\leqslant k(A)k(B)$? Note that one cannot drop the coprimeness condition and the answer is
> positive if one of the subgroups is normal, see Archive, 11.43.
>
> The hypothesis `(A : Set G) * (B : Set G) = Set.univ` says that $G = AB$: every element of $G$ is
> a product $ab$ with $a \in A$ and $b \in B$.
>
> Problem 11.43 of the Archive gives an example without the coprimeness condition: the dihedral
> group of order $60$ is a product of dihedral subgroups of orders $6$ and $10$, and it has $18$
> conjugacy classes, while the subgroups have $3$ and $4$. It also says that the case of a normal
> subgroup follows from [Ga70]. A minimal soluble counterexample to the problem has Fitting height
> at least $3$ and order at least $2000$ [Re08].

```lean
theorem kourovka_14_44 :
    ∀ (G : Type) (_ : Group G), Finite G → ∀ A B : Subgroup G,
      (A : Set G) * (B : Set G) = Set.univ → (Nat.card A).Coprime (Nat.card B) →
      Nat.card (ConjClasses G) ≤ Nat.card (ConjClasses A) * Nat.card (ConjClasses B)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_44.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_44.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/14_44.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_44.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
