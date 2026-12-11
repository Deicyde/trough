---
declaration: theorem
origin: cited
lean: Green73.green_73
statement: formalized
---

# Ben Green's Open Problem 73

> *References:*
> - [Gr24] [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.73)
> - [Th69] Thom, R., *Sur les variétés d'ordre fini*. Global Analysis (Papers in Honor of K. Kodaira),
>   Univ. Tokyo Press, Tokyo (1969), 397-401.
> - [CM09] Chaperon, M. and Meyer, D., *On a theorem of René Thom in "géométrie finie"*.
>   Enseign. Math. (2) 55 (2009), no. 3-4, 329-357.
>   [doi:10.5169/seals-110107](https://doi.org/10.5169/seals-110107)
> - [DL12] Dvir, Z. and Lovett, S., *Subspace evasive sets*. STOC '12, ACM (2012), 351-358.
>   [arXiv:1110.5696](https://arxiv.org/abs/1110.5696)

*Quoted from [FormalConjectures/GreensOpenProblems/73.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/73.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Green73.green_73`

Open: stated without proof.

> Let $\Gamma$ be a smooth codimension 2 surface in $\mathbb{R}^n$. Must $\Gamma$ intersect some
> 2-dimensional plane in 5 points, if $n$ is sufficiently large?
>
> [Gr24] intends the question to be local: "for the purposes of this problem one can take
> $\Gamma = \{(x, f(x)) : x \in (-1, 1)^{n-2}\}$ for some smooth function
> $f : (-2, 2)^{n-2} \to \mathbb{R}^2$ with $f(0) = 0$, say." We state this local form, with
> $m = n - 2$ and $n = m + 2$. "Smooth" is `ContDiffOn ℝ ∞` on the open cube, a "2-dimensional
> plane" is an affine subspace whose direction has dimension $2$, and "in $5$ points" is read as
> "in at least $5$ points" (the intersection may be infinite, `encard = ⊤`).
>
> More generally, [Gr24] writes $f(n, d)$ for the largest $k$ such that every smooth surface of
> codimension $d$ in $\mathbb{R}^n$ meets some $d$-dimensional plane in at least $k$ points. He
> remarks that $f(n, d)$ is finite for all $n, d$: for each $n$ and $d$ there are surfaces of
> codimension $d$ that meet every $d$-dimensional plane in at most $N$ points, for some finite $N$
> (a proof was sketched by Thom [Th69], with details in [CM09] and explicit constructions in
> [DL12]). It is not known whether $f(n, 2)$ is bounded independently of $n$.

```lean
theorem green_73 :
    ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ f : (Fin m → ℝ) → (Fin 2 → ℝ),
      ContDiffOn ℝ ∞ f (cube m 2) → f 0 = 0 →
        ∃ P : AffineSubspace ℝ (Ambient m), Module.finrank ℝ P.direction = 2 ∧
          5 ≤ (graphPiece f ∩ (P : Set (Ambient m))).encard
```

Category `research open`; AMS [53 Differential geometry](../../by-subject/part-02/53-differential-geometry/README.md), [57 Manifolds and cell complexes](../../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/GreensOpenProblems/73.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/73.lean#L73).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/73.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/73.lean)
- [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.73)
