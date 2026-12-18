---
declaration: theorem
origin: cited
lean: Arxiv.«2407.01198».exists_cycle_weight_dvd
statement: formalized
---

# Cycles of weight divisible by $k$

> Give a simple graph integer weights on its vertices and its edges. The weight of a subgraph is
> the sum of the weights of its vertices and edges. Every weighted graph with minimum degree at
> least $2k - 1$ has a cycle of weight divisible by $k$, and the paper conjectures that minimum
> degree $k + 1$ already suffices. Weighted graphs with minimum degree $k$ and no such cycle
> exist.
>
> *Reference:* [Cycles of weight divisible by $k$](https://arxiv.org/abs/2407.01198)
>
> **Cycles of weight divisible by $k$**
> by *Ajit A. Diwan*

*Quoted from [FormalConjectures/Arxiv/2407.01198/CyclesOfWeightDivisibleByK.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2407.01198/CyclesOfWeightDivisibleByK.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2407.01198».exists_cycle_weight_dvd`

Open: stated without proof.

> **Conjecture.** For $k \ge 2$, every finite simple graph with minimum degree at least
> $k + 1$ and any integer weights on its vertices and edges has a cycle whose weight is divisible
> by $k$.

```lean
theorem exists_cycle_weight_dvd (k : ℕ) (hk : 2 ≤ k) {V : Type*} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hG : k + 1 ≤ G.minDegree) (wv : V → ℤ) (we : Sym2 V → ℤ) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ (k : ℤ) ∣ cycleWeight wv we c
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2407.01198/CyclesOfWeightDivisibleByK.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2407.01198/CyclesOfWeightDivisibleByK.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2407.01198/CyclesOfWeightDivisibleByK.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2407.01198/CyclesOfWeightDivisibleByK.lean)
- [Cycles of weight divisible by $k$](https://arxiv.org/abs/2407.01198)
