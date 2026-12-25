---
declaration: theorem
origin: cited
lean: Arxiv.«2201.04225».algebraic_connectivity_lower_bound
statement: formalized
---

# New conjectures on algebraic connectivity and the Laplacian spread of graphs

> *Reference:* [arXiv:2201.04225](https://arxiv.org/abs/2201.04225)
> **New conjectures on algebraic connectivity and the Laplacian spread of graphs**
> by *Wayne Barrett, Emily Evans, H. Tracy Hall, Mark Kempton*

*Quoted from [FormalConjectures/Arxiv/2201.04225/AlgebraicConnectivityEccentricity.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2201.04225/AlgebraicConnectivityEccentricity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2201.04225».algebraic_connectivity_lower_bound`

Open: stated without proof.

> **Conjecture 1.** For a graph $G$ on $n \ge 2$ vertices, with $D(G)$ the set of
> vertices of eccentricity at least $3$ and $k = |D(G)| / 2$, we have
> $\lambda_2(G) \ge \frac{n - k + 1 - \sqrt{(n - k + 1)^2 - 4(n - 2k)}}{2}$.

```lean
theorem algebraic_connectivity_lower_bound {n : ℕ} (hn : 2 ≤ n) (G : SimpleGraph (Fin n)) :
    lowerBound n ((farVertices G).ncard / 2 : ℝ) ≤ algebraicConnectivity G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2201.04225/AlgebraicConnectivityEccentricity.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2201.04225/AlgebraicConnectivityEccentricity.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2201.04225/AlgebraicConnectivityEccentricity.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2201.04225/AlgebraicConnectivityEccentricity.lean)
- [arXiv:2201.04225](https://arxiv.org/abs/2201.04225)
