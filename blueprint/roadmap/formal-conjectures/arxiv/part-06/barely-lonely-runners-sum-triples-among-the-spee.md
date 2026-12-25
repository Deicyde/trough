---
declaration: theorem
origin: cited
lean: Arxiv.«2610.40694».barely_lonely_sum_triple
statement: formalized
---

# Barely lonely runners: sum triples among the speeds

> For a finite set $V$ of positive integers, the *maximal loneliness* is
>
> $$\mathrm{ML}(V) = \sup_{t \in \mathbb{R}} \min_{v \in V} \lVert v t \rVert,$$
>
> where $\lVert x \rVert$ is the distance from $x$ to the nearest integer. The lonely runner
> conjecture says that $\mathrm{ML}(V) \ge \frac{1}{n + 1}$ for $|V| = n$. Yi, Gill, Kim and Bu
> study sets with $\mathrm{ML}(V) < \frac 1 n$ and conjecture that such a set contains a sum
> triple. They prove this for $4 \le n \le 7$.
>
> *Reference:* [arxiv/2610.40694](https://arxiv.org/abs/2610.40694)
> **Barely lonely runners: four to seven speeds and short odd relations**
> by *Hyunjun Yi, Karam Gill, Rayoon Kim, Bryan Bu*

*Quoted from [FormalConjectures/Arxiv/2610.40694/BarelyLonelyRunners.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.40694/BarelyLonelyRunners.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2610.40694».barely_lonely_sum_triple`

Open: stated without proof.

> **Conjecture 1.20.** Let $n \ge 4$. Every set of $n$ positive integers with
> $\mathrm{ML} < \frac 1 n$ contains three distinct elements $a, b, c$ with $a + b = c$.

```lean
theorem barely_lonely_sum_triple (n : ℕ) (hn : 4 ≤ n) (V : Finset ℕ) (hV : V.card = n)
    (hpos : ∀ v ∈ V, 0 < v) (hML : maxLoneliness V < 1 / (n : ℝ)) :
    ∃ a ∈ V, ∃ b ∈ V, ∃ c ∈ V, a ≠ b ∧ a + b = c
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2610.40694/BarelyLonelyRunners.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.40694/BarelyLonelyRunners.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.40694/BarelyLonelyRunners.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.40694/BarelyLonelyRunners.lean)
- [arxiv/2610.40694](https://arxiv.org/abs/2610.40694)
