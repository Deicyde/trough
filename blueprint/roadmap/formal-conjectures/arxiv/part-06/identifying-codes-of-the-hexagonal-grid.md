---
declaration: theorem
origin: cited
lean: Arxiv.«2610.32192».hex_grid_identifying_code_density
statement: formalized
---

# Identifying codes of the hexagonal grid

> An *identifying code* of a graph is a dominating set $C$ such that the sets $N[v] \cap C$, with
> $N[v]$ the closed neighborhood of $v$, are pairwise distinct. The minimum density of an identifying
> code is known to be $1/4$ for the triangular grid and $7/20$ for the square grid. For the hexagonal
> grid it is open, and lies between $5/12$ and $53/126$.
>
> The hexagonal grid is modelled as the brick wall on $\mathbb{Z} \times \mathbb{Z}$: each vertex is
> adjacent to its two horizontal neighbors, and $(i, j)$ is adjacent to $(i, j + 1)$ when $i + j$ is
> even. The density of a code is the upper limit of its density in the square boxes $[-n, n]^2$.
>
> *Reference:* [arxiv/2610.32192](https://arxiv.org/abs/2610.32192)
> **Identifying codes of Archimedean grids**
> by *Rudini Sampaio*

*Quoted from [FormalConjectures/Arxiv/2610.32192/HexagonalIdentifyingCodes.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.32192/HexagonalIdentifyingCodes.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2610.32192».hex_grid_identifying_code_density`

Open: stated without proof.

> **Minimum density of an identifying code of the hexagonal grid.** What is the infimum of the
> densities of identifying codes of the hexagonal grid? It is at least $5/12$ and at most $53/126$.

```lean
theorem hex_grid_identifying_code_density :
    sInf {d : ℝ | ∃ C, IsIdentifyingCode C ∧ d = upperDensity C} =
      hex_grid_identifying_code_density.answer
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2610.32192/HexagonalIdentifyingCodes.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.32192/HexagonalIdentifyingCodes.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.32192/HexagonalIdentifyingCodes.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.32192/HexagonalIdentifyingCodes.lean)
- [arxiv/2610.32192](https://arxiv.org/abs/2610.32192)
