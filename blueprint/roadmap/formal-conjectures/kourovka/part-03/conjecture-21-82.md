---
declaration: theorem
origin: cited
lean: Kourovka.«21.82».kourovka_21_82
statement: formalized
---

# Conjecture 21.82

> by A. Lubotzky
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.82.
>
> - [CLT26] W. Y. Chen, A. Lubotzky and Pham Huu Tiep, *Finite simple characteristic quotients of
>   the free group of rank 2*, Comment. Math. Helv., 101, no. 2 (2026), 305–344,
>   [arXiv:2308.14302](https://arxiv.org/abs/2308.14302).
>
> See also Problem 21.81 of the notebook, Wiegold's conjecture. It implies this conjecture, because
> for $n \geqslant 3$ a finite simple group is a quotient of $F_n$ by more than one normal subgroup.

*Quoted from [FormalConjectures/Kourovka/21_82.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_82.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.82».kourovka_21_82`

Open: stated without proof.

> Conjecture: For $n\geqslant 3$, there are no finite simple characteristic quotients of the free
> group $F_{n}$.
>
> A characteristic quotient of $F_n$ is a quotient of $F_n$ by a characteristic subgroup, that is,
> a subgroup that every automorphism of $F_n$ maps to itself. The quotients of $F_n$ isomorphic to
> a group $\Gamma$ are given by the kernels of the surjective homomorphisms $F_n \to \Gamma$.
>
> The notebook does not say that the simple group is non-abelian, so the statement allows cyclic
> groups of prime order. For these groups the conjecture is true by a direct argument.
>
> This is not true for $n=2$ [CLT26].

```lean
theorem kourovka_21_82 :
    ∀ n : ℕ, 3 ≤ n →
      ∀ (Γ : Type) (_ : Group Γ), Finite Γ → IsSimpleGroup Γ →
        ∀ f : FreeGroup (Fin n) →* Γ, Function.Surjective f → ¬ f.ker.Characteristic
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_82.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_82.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_82.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_82.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
