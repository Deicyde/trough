---
declaration: theorem
origin: cited
lean: Arxiv.«2610.39116».kalai_triangulations
statement: formalized
---

# Intersecting families of triangulations

> A family of triangulations of an $n$-gon is *intersecting* if any two of its triangulations share a
> chord. Kalai conjectured that the largest intersecting family has size $T_{n-1}$, the number of
> triangulations of an $(n - 1)$-gon, attained by all triangulations that contain a fixed ear (a
> chord between two vertices at distance $2$). The paper below verifies the conjecture for families
> in which any two triangulations share a chord from some fixed vertex, and shows that an
> ear-intersecting family has size at most $T_{n-1} + T_{n-3}$.
>
> *Reference:* [arxiv/2610.39116](https://arxiv.org/abs/2610.39116)
> **Some results on intersecting families of triangulations**

*Quoted from [FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2610.39116».kalai_triangulations`

Open: stated without proof.

> Kalai's conjecture: an intersecting family of triangulations of an $n$-gon has at most $T_{n-1}$
> members, where $T_{n-1} = C_{n-3}$ is the number of triangulations of an $(n - 1)$-gon, and
> $C_k$ is the $k$-th Catalan number.

```lean
theorem kalai_triangulations (n : ℕ) (hn : 4 ≤ n) (𝒯 : Finset (Finset (ℕ × ℕ)))
    (h𝒯 : ∀ T ∈ 𝒯, IsTriangulation n T) (hint : ∀ T ∈ 𝒯, ∀ S ∈ 𝒯, (T ∩ S).Nonempty) :
    𝒯.card ≤ catalan (n - 3)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean)
- [arxiv/2610.39116](https://arxiv.org/abs/2610.39116)
