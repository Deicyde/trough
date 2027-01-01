---
declaration: theorem
origin: cited
lean: Arxiv.«2611.00868».half_stability_conjecture
statement: formalized
---

# Alpha-stability of Boolean functions

> For $0 \le \rho \le 1$ the noise operator $T_\rho$ sends a Boolean indicator `f` on the hypercube
> to the function $T_\rho f(x) = \mathbb{E}[f(Y) \mid X = x]$, where $Y$ flips each coordinate of $X$
> independently with probability $(1 - \rho) / 2$. The $\alpha$-stability of `f` is
> $\mathbb{E}[(T_\rho f)^\alpha]$. A dictator attains
> $M_\alpha(\rho) = (((1 + \rho) / 2)^\alpha + ((1 - \rho) / 2)^\alpha) / 2$.
>
> The $1/2$-stability conjecture says that for $1/2 \le \alpha < 1$ every balanced Boolean function
> has $\alpha$-stability at least $M_\alpha(\rho)$; it strengthens a conjecture of Li and Médard. The
> paper's Theorem 1 proves it for $7/8 \le \alpha < 1$. The $\alpha$-stability conjecture of Li and
> Médard says that for $1 < \alpha < 2$ the reverse inequality holds, and Theorem 1 also reports it
> as a consequence. Both the result for $7/8 \le \alpha < 1$ and this consequence use Proposition 2
> of the paper, which cites Proposition 3.5 of an OpenAI report. Neither result has been formally
> checked, and the statement for $1 < \alpha < 2$ is left out of this file.
>
> *Reference:* [arxiv/2611.00868](https://arxiv.org/abs/2611.00868)
> **Noise Stability on the Hypercube: Order $7/8$**
> by *Lei Yu*

*Quoted from [FormalConjectures/Arxiv/2611.00868/AlphaStability.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2611.00868/AlphaStability.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2611.00868».half_stability_conjecture`

Open: stated without proof.

> **The $1/2$-stability conjecture.** For $1/2 \le \alpha < 1$, every balanced Boolean function
> has $\alpha$-stability at least that of a dictator.

```lean
theorem half_stability_conjecture (n : ℕ) (f : (Fin n → Bool) → Bool) (hf : Balanced f)
    (α ρ : ℝ) (hα : 1 / 2 ≤ α ∧ α < 1) (hρ : 0 ≤ ρ ∧ ρ ≤ 1) :
    dictatorStability α ρ ≤ stability α ρ f
```

Category `research open`; AMS [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/2611.00868/AlphaStability.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2611.00868/AlphaStability.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.00868/AlphaStability.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2611.00868/AlphaStability.lean)
- [arxiv/2611.00868](https://arxiv.org/abs/2611.00868)
