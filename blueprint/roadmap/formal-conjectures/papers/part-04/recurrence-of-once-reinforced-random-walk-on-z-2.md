---
declaration: theorem
origin: cited
lean: OnceReinforcedRandomWalkZ2.sidoravicius_orrw_z2_recurrence_conjecture
statement: formalized
---

# Recurrence of once-reinforced random walk on $\mathbb{Z}^2$

> Once-reinforced random walk remembers which edges it has already crossed. An untraversed edge has
> weight $1$, and a traversed edge has weight $1 + \delta$ with $\delta > 0$. From the current vertex
> the walk chooses a nearest neighbour with probability proportional to the current edge weight.
> Davis introduced the model in 1990 and proved that it is recurrent on $\mathbb{Z}$.
>
> Sidoravicius conjectured that the walk is recurrent on $\mathbb{Z}^2$ for every $\delta > 0$, and
> that for $d \ge 3$ it has a phase transition: transient for small reinforcement and recurrent for
> large reinforcement. Elboim and Kozma proved transience for small reinforcement in dimension
> $d \ge 6$. Collevecchio and Tarrès extended the small-reinforcement transience theorem to
> $d \ge 4$. On $\mathbb{Z}^2$, recurrence for every $\delta > 0$ remains open.
>
> The law of the walk is determined by its finite-dimensional distributions. A measure is the law of
> once-reinforced random walk when every nearest-neighbour cylinder starting at the origin has mass
> equal to the product of the successive transition probabilities.
>
> *References:*
> - [Da90] B. Davis, *Reinforced random walk*, Probab. Theory Related Fields 84 (1990), 203–229.
> - [KSS21] D. Kious, B. Schapira and A. Singh, *Once reinforced random walk on
>   $\mathbb{Z} \times \Gamma$*, Ann. Inst. Henri Poincaré Probab. Stat. 57 (2021), 2219–2242.
> - [EK26] D. Elboim and G. Kozma, *Once-reinforced random walk in high dimensions*, 2026.
>   arXiv:2601.17972.
> - [CT26] A. Collevecchio and P. Tarrès, *Transience and diffusion for once-reinforced random walk
>   on periodic lattices*, 2026. arXiv:2612.32408.

*Quoted from [FormalConjectures/Paper/OnceReinforcedRandomWalkZ2Conjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/OnceReinforcedRandomWalkZ2Conjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 4 API statements, counted here but not shown.

## `OnceReinforcedRandomWalkZ2.sidoravicius_orrw_z2_recurrence_conjecture`

Open: stated without proof.

> **Sidoravicius's conjecture.** For every reinforcement parameter $\delta > 0$, once-reinforced
> random walk on $\mathbb{Z}^2$ returns to the origin infinitely often, almost surely.

```lean
theorem sidoravicius_orrw_z2_recurrence_conjecture (δ : ℝ) (hδ : 0 < δ)
    (μ : Measure (ℕ → ℤ × ℤ)) (hμ : IsOrrwLaw δ μ) :
    ∀ᵐ X ∂μ, Set.Infinite {n : ℕ | X n = (0, 0)}
```

Category `research open`; AMS [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Paper/OnceReinforcedRandomWalkZ2Conjecture.lean, line 227](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/OnceReinforcedRandomWalkZ2Conjecture.lean#L227).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/OnceReinforcedRandomWalkZ2Conjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/OnceReinforcedRandomWalkZ2Conjecture.lean)
