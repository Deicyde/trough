---
declaration: theorem
origin: cited
lean: Kourovka.«19.79».kourovka_19_79
statement: formalized
---

# Conjecture 19.79

> by J.-P. Serre
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 19.79.

*Quoted from [FormalConjectures/Kourovka/19_79.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_79.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«19.79».kourovka_19_79`

Open: stated without proof.

> (T. Springer). Let $G$ be a group. Suppose that for every integer $n>0$ the group $G$ has a unique
> (up to isomorphism) irreducible complex linear representation of dimension $n$. (Note that
> $G=SL(2,{\mathbb{Q}})$ has these properties, by a theorem of Borel–Tits (Ann. Math., 97 (1973),
> 499–571).) Is it true that $G$ has a normal subgroup $N$ such that $G/N$ is isomorphic to
> $SL(2,{\mathbb{Q}})$?

```lean
theorem kourovka_19_79 :
    ∀ (G : Type) (_ : Group G),
      (∀ n : ℕ, 0 < n → ∃ ρ : Representation ℂ G (Fin n → ℂ), ρ.IsIrreducible ∧
        ∀ σ : Representation ℂ G (Fin n → ℂ), σ.IsIrreducible →
          ∃ T : (Fin n → ℂ) ≃ₗ[ℂ] (Fin n → ℂ), ∀ g v, T (σ g v) = ρ g (T v)) →
        ∃ (N : Subgroup G) (_ : N.Normal),
          Nonempty (G ⧸ N ≃* Matrix.SpecialLinearGroup (Fin 2) ℚ)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/19_79.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_79.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/19_79.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_79.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
