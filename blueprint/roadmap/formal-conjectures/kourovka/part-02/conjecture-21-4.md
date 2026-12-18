---
declaration: theorem
origin: cited
lean: Kourovka.«21.4».kourovka_21_4
statement: formalized
---

# Conjecture 21.4

> by M. Anagnostopoulou-Merkouri, T. C. Burness
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.4.
>
> - [AB24] M. Anagnostopoulou-Merkouri and T. C. Burness, *On the regularity number of a finite
>   group and other base-related invariants*, J. Lond. Math. Soc. (2), 110, no. 6 (2024),
>   Paper No. e70035, [arXiv:2405.15300](https://arxiv.org/abs/2405.15300).
>
> See also Problem 17.41(b) of the notebook, which is the case $H_1 = \cdots = H_5$.

*Quoted from [FormalConjectures/Kourovka/21_4.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_4.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.4».kourovka_21_4`

Open: stated without proof.

> Let $G$ be a finite group with trivial solvable radical and let $H_{1},\ldots,H_{5}$ be solvable
> subgroups of $G$. Then do there always exist elements $x_{i}\in G$ such that
> $\bigcap_{i}H_{i}^{x_{i}}=1$? Cf. 17.41(b).
>
> The solvable radical of $G$ is its largest solvable normal subgroup. It is trivial exactly when
> $G$ has no nontrivial solvable normal subgroup. The subgroups $H_1, \ldots, H_5$ need not be
> distinct. The statement writes the conjugate of $H_i$ by $x_i$ as the image of $H_i$ under the
> inner automorphism $h \mapsto x_i h x_i^{-1}$; the other convention gives an equivalent
> statement, with $x_i^{-1}$ in place of $x_i$.
>
> This is Conjecture 1(iii) of [AB24].

```lean
theorem kourovka_21_4 :
    ∀ (G : Type) (_ : Group G), Finite G →
      (∀ N : Subgroup G, N.Normal → Group.IsSolvable N → N = ⊥) →
      ∀ H : Fin 5 → Subgroup G, (∀ i, Group.IsSolvable (H i)) →
        ∃ x : Fin 5 → G, (⨅ i, (H i).map (MulAut.conj (x i)).toMonoidHom) = ⊥
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_4.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_4.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_4.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_4.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
