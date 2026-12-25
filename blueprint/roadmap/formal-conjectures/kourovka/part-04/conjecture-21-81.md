---
declaration: theorem
origin: cited
lean: Kourovka.«21.81».kourovka_21_81, Kourovka.«21.81».kourovka_21_81.variants.rank_two
statement: formalized
---

# Conjecture 21.81

> by A. Lubotzky
>
> The conjecture is due to J. Wiegold. See also Problem 21.82 of the notebook, Lubotzky's
> conjecture on finite simple characteristic quotients of the free group $F_n$.
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 21.81.
>
> - [NN51] B. H. Neumann and H. Neumann, *Zwei Klassen charakteristischer Untergruppen und ihre
>   Faktorgruppen*, Math. Nachr., 4 (1951), 106–125.
> - [CLT23] W. Y. Chen, A. Lubotzky and Pham Huu Tiep, *Finite simple characteristic quotients of
>   the free group of rank 2*, [arXiv:2308.14302](https://arxiv.org/abs/2308.14302)

*Quoted from [FormalConjectures/Kourovka/21_81.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_81.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Kourovka.«21.81».kourovka_21_81`

Open: stated without proof.

> Let $\Gamma$ be a finite simple group and let $\mathcal{N}_{n}(\Gamma)$ denote the set of normal
> subgroups of the free group $F_{n}$ of rank $n$ whose quotient is isomorphic to $\Gamma$.
> Conjecture: $\mathrm{Aut}(F_{n})$ acts transitively on $\mathcal{N}_{n}(\Gamma)$ for
> $n \geqslant 3$.
>
> The notebook does not say that $\Gamma$ is non-abelian, so the statement allows cyclic
> groups of prime order. For these groups the conjecture is true by a direct argument.

```lean
theorem kourovka_21_81 :
    ∀ (Γ : Type) (_ : Group Γ), Finite Γ → IsSimpleGroup Γ →
      ∀ n : ℕ, 3 ≤ n →
        ∀ N₁ ∈ NormalSubgroupsWithQuotient n Γ, ∀ N₂ ∈ NormalSubgroupsWithQuotient n Γ,
          ∃ φ : MulAut (FreeGroup (Fin n)), N₁.map φ.toMonoidHom = N₂
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_81.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_81.lean#L61).

## `Kourovka.«21.81».kourovka_21_81.variants.rank_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000086](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000086).

> The conjecture fails for $n = 2$ [NN51]. For $\Gamma = A_5$, the group
> $\mathrm{Aut}(F_2)$ acts on $\mathcal{N}_2(A_5)$ with two orbits, as recalled in [CLT23].

```lean
theorem kourovka_21_81.variants.rank_two :
    ∃ N₁ ∈ NormalSubgroupsWithQuotient 2 (alternatingGroup (Fin 5)),
      ∃ N₂ ∈ NormalSubgroupsWithQuotient 2 (alternatingGroup (Fin 5)),
        ∀ φ : MulAut (FreeGroup (Fin 2)), N₁.map φ.toMonoidHom ≠ N₂
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_81.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_81.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_81.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_81.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
