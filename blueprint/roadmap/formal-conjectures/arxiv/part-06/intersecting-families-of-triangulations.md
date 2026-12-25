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

*Quoted from [FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Arxiv.«2610.39116».kalai_triangulations`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000246&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000246&version=1).

> Kalai's conjecture: an intersecting family of triangulations of an $n$-gon has at most $T_{n-1}$
> members, where $T_{n-1} = C_{n-3}$ is the number of triangulations of an $(n - 1)$-gon, and
> $C_k$ is the $k$-th Catalan number.
>
> Proved (together with ear-star uniqueness) in a Lean 4 formalization registered as
> `PALOMAR-2026-12-19-000246`.

```lean
theorem kalai_triangulations (n : ℕ) (hn : 4 ≤ n) (𝒯 : Finset (Finset (ℕ × ℕ)))
    (h𝒯 : ∀ T ∈ 𝒯, IsTriangulation n T) (hint : ∀ T ∈ 𝒯, ∀ S ∈ 𝒯, (T ∩ S).Nonempty) :
    𝒯.card ≤ catalan (n - 3)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.39116/IntersectingTriangulations.lean)
- [arxiv/2610.39116](https://arxiv.org/abs/2610.39116)
