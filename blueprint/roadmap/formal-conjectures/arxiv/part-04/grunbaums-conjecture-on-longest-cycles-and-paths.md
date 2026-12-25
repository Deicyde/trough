---
declaration: theorem
origin: cited
lean: Arxiv.«2602.19669».grunbaum_cycles, Arxiv.«2602.19669».grunbaum_paths
statement: formalized
---

# Grünbaum's conjecture on longest cycles and paths

> Let $\Gamma(n; k)$ be the class of graphs of order $n$ whose longest cycle has $n - k$ vertices, and
> in which every induced subgraph of order $n - k$ is Hamiltonian. For $k = 1$ this is the class of
> hypohamiltonian graphs. Let $\Pi(n; k)$ be the analogous class in which "Hamiltonian" is replaced
> by "traceable" and the longest cycle by the longest path. Grünbaum conjectured in 1974 that both
> classes are empty for all $n > k \ge 2$. Kashima, Ozeki and Zhang show that $\Gamma(n; k)$ is empty
> for $n < k^2 + 2k + 3$ and $\Pi(n; k)$ is empty for $n < k^2 + 2k + 2$.
>
> *Reference:* [arxiv/2602.19669](https://arxiv.org/abs/2602.19669)
> **A Note on Grünbaum's Conjecture about Longest Cycles and Paths**
> by *Masaki Kashima, Kenta Ozeki, Leilei Zhang*

*Quoted from [FormalConjectures/Arxiv/2602.19669/GrunbaumConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2602.19669/GrunbaumConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2602.19669».grunbaum_cycles`

Open: stated without proof.

> **Grünbaum's conjecture** (1974), cycle version: for $n > k \ge 2$ there is no graph on $n$
> vertices with longest cycle of $n - k$ vertices in which every induced subgraph on $n - k$
> vertices is Hamiltonian. The longest cycle has at least $n - k$ vertices as soon as one such
> induced subgraph is Hamiltonian, so the circumference condition is the upper bound.

```lean
theorem grunbaum_cycles (n k : ℕ) (hk : 2 ≤ k) (hkn : k < n) (G : SimpleGraph (Fin n)) :
    ¬ ((∀ S : Finset (Fin n), S.card = n - k → InducedHamiltonian G S) ∧
      NoCycleLongerThan G (n - k))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2602.19669/GrunbaumConjecture.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2602.19669/GrunbaumConjecture.lean#L65).

## `Arxiv.«2602.19669».grunbaum_paths`

Open: stated without proof.

> **Grünbaum's conjecture** (1974), path version: for $n > k \ge 2$ there is no graph on $n$
> vertices with longest path of $n - k$ vertices in which every induced subgraph on $n - k$
> vertices is traceable.
>
> The singleton case $n - k = 1$ is excluded by $2 \le n - k$. For example, for $n = 3$, $k = 2$ and
> the edgeless graph, every one-vertex induced subgraph is traceable by the trivial walk and no path
> has more than one vertex, so the statement would fail. For $n - k \ge 2$, any two vertices lie in a
> common traceable induced subgraph, so connectivity already follows.

```lean
theorem grunbaum_paths (n k : ℕ) (hk : 2 ≤ k) (hkn : k < n) (hnk : 2 ≤ n - k)
    (G : SimpleGraph (Fin n)) :
    ¬ ((∀ S : Finset (Fin n), S.card = n - k → InducedTraceable G S) ∧
      NoPathLongerThan G (n - k))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2602.19669/GrunbaumConjecture.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2602.19669/GrunbaumConjecture.lean#L79).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2602.19669/GrunbaumConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2602.19669/GrunbaumConjecture.lean)
- [arxiv/2602.19669](https://arxiv.org/abs/2602.19669)
