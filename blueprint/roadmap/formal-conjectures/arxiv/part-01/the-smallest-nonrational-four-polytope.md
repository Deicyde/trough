---
declaration: theorem
origin: cited
lean: NonrationalFourPolytopes.firsching_four, NonrationalFourPolytopes.firsching_four.variants.lower, NonrationalFourPolytopes.firsching_four.variants.upper, NonrationalFourPolytopes.firsching_four.variants.fifteen
statement: formalized
---

# The smallest nonrational four-polytope

> Firsching asks for the least number of vertices of a four-polytope whose face lattice
> has no rational realization. The known interval is $11$ to $15$. The lower bound
> uses rational realizability through ten vertices. With eleven vertices rationality is
> also known in the presence of a simple vertex.
>
> *References:*
> * M. Firsching, [The complete enumeration of 4-polytopes and 3-spheres with
>   nine vertices](https://arxiv.org/abs/1803.05205), Question 4.
> * C. Folkerts, [Small nonrational
>   four-polytopes](https://caiusfolkerts.com/research/papers/nonrational-four-polytopes/),
>   Theorem 2 and Corollary 4. See also the [Lean statements of both results](https://github.com/caiusdfolkerts/research/blob/01f80411c2142b5de06bdc9140a626461b545292/small_nonrational/source/papers/small_nonrational.lean#L46).
> * C. Folkerts, [A nonrational four-polytope with fifteen
>   vertices](https://github.com/caiusdfolkerts/nonrational-four-polytope),
>   Theorem 1.1.

*Quoted from [FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 3 open and 1 solved.

## `NonrationalFourPolytopes.firsching_four`

Open: stated without proof.

> What is the smallest number of vertices of a nonrational four-polytope?

```lean
theorem firsching_four : IsLeast vertexCounts firsching_four.answer
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean#L63).

## `NonrationalFourPolytopes.firsching_four.variants.lower`

Open: stated without proof.

> Can the lower bound be raised from $11$ to $12$?

```lean
theorem firsching_four.variants.lower : 11 ∉ vertexCounts
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean#L68).

## `NonrationalFourPolytopes.firsching_four.variants.upper`

Open: stated without proof.

> Can the upper bound be reduced from $15$ to $14$ or fewer?

```lean
theorem firsching_four.variants.upper : ∃ n ≤ 14, n ∈ vertexCounts
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean#L73).

## `NonrationalFourPolytopes.firsching_four.variants.fifteen`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000039](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000039).

> There is a combinatorial type of four-polytope with exactly fifteen vertices
> and no rational realization.

```lean
theorem firsching_four.variants.fifteen : 15 ∈ vertexCounts
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean#L80).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1803.05205/NonrationalFourPolytopes.lean)
- [The complete enumeration of 4-polytopes and 3-spheres with
  nine vertices](https://arxiv.org/abs/1803.05205)
