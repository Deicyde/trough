---
declaration: theorem
origin: cited
lean: Arxiv.«2505.13639».exists_subgroup_z2_free_z_sl3z
statement: formalized
---

# A subgroup $\mathbb{Z}^2 * \mathbb{Z}$ in $\mathrm{SL}_3(\mathbb{Z})$

> Douba, Kubrak and Tsouvalas show that every lattice in $\mathrm{SL}_3(k)$, for $k$ a nonarchimedean
> local field, contains an undistorted subgroup isomorphic to the free product
> $\mathbb{Z}^2 * \mathbb{Z}$. They note that for $\mathrm{SL}_3(\mathbb{Z})$ the existence of such a
> subgroup remains open.
>
> *Reference:* [arxiv/2505.13639](https://arxiv.org/abs/2505.13639)
> **Ping-pong in the projective plane over a nonarchimedean field**
> by *Sami Douba, Dmitry Kubrak, Konstantinos Tsouvalas*

*Quoted from [FormalConjectures/Arxiv/2505.13639/Z2FreeZInSL3Z.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.13639/Z2FreeZInSL3Z.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2505.13639».exists_subgroup_z2_free_z_sl3z`

Open: stated without proof.

> Open question: does $\mathrm{SL}_3(\mathbb{Z})$ contain a subgroup isomorphic to the free
> product $\mathbb{Z}^2 * \mathbb{Z}$?

```lean
theorem exists_subgroup_z2_free_z_sl3z :
    ∃ H : Subgroup (Matrix.SpecialLinearGroup (Fin 3) ℤ),
      Nonempty (H ≃* (Monoid.Coprod (Multiplicative (ℤ × ℤ)) (Multiplicative ℤ)))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2505.13639/Z2FreeZInSL3Z.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.13639/Z2FreeZInSL3Z.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2505.13639/Z2FreeZInSL3Z.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.13639/Z2FreeZInSL3Z.lean)
- [arxiv/2505.13639](https://arxiv.org/abs/2505.13639)
