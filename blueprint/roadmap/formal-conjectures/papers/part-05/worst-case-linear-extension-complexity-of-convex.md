---
declaration: theorem
origin: cited
lean: PolygonExtensionComplexity.polygon_extension_complexity_sqrt
statement: formalized
---

# Worst-Case Linear Extension Complexity of Convex $n$-Gons

> The *linear extension complexity* $\mathrm{xc}(P)$ of a convex polytope $P \subset \mathbb{R}^d$
> is the minimum number of facets of a convex polytope $Q$ (in any dimension) that projects linearly
> onto $P$. By Yannakakis's theorem, $\mathrm{xc}(P)$ equals the nonnegative rank of the slack
> matrix of $P$. For planar polygons, let
>
> $$\mathrm{pc}(n) := \sup\bigl\{\mathrm{xc}(P) : P \subset \mathbb{R}^2 \text{ is a convex } n\text{-gon}\bigr\}.$$
>
> Fiorini, Rothvoß, and Tiwary proved $\mathrm{pc}(n) \ge \sqrt{2n}$, which Padrol (2016,
> Corollary 20) sharpened to $\mathrm{pc}(n) \ge 2\sqrt{2n - 2} - 1$. On the upper-bound side,
> Shitov (2014) and Padrol–Pfeifle (2015) first broke the trivial $n$-facet barrier with
> $\mathrm{pc}(n) \le \lceil 6n/7 \rceil$, and Shitov (*Proc. Lond. Math. Soc.*, 2026) established
> $\mathrm{pc}(n) \le 147 n^{2/3}$. For *cyclic* convex $n$-gons (whose vertices lie on a common
> circle), Kwan, Sauermann, and Zhao (2022, Theorem 1.3) proved $\mathrm{xc}(P) \le 24\sqrt{n}$.
> Whether $\mathrm{pc}(n) = O(\sqrt{n})$ holds for all convex $n$-gons (the planar case of the
> conjecture immediately after Theorem 1.3 in Kwan, Sauermann, and Zhao, 2022) remains open.
>
> *References:*
>
> * M. Yannakakis, [Expressing combinatorial optimization problems by linear programs](https://doi.org/10.1016/0022-0000(91)90024-Y),
>   J. Comput. System Sci. 43 (1991), no. 3, 441–466.
> * S. Fiorini, T. Rothvoß, and H. R. Tiwary, [Extended formulations for polygons](https://doi.org/10.1007/s00454-012-9421-9),
>   Discrete Comput. Geom. 48 (2012), no. 3, 658–668 (arXiv:1107.0371).
> * Y. Shitov, [An upper bound for nonnegative rank](https://doi.org/10.1016/j.jcta.2013.10.004),
>   J. Combin. Theory Ser. A 122 (2014), 126–132.
> * A. Padrol and J. Pfeifle, [Polygons as sections of higher-dimensional polytopes](https://doi.org/10.37236/4315),
>   Electron. J. Combin. 22 (2015), no. 1, Paper P1.24.
> * A. Padrol, [Extension complexity of polytopes with few vertices or facets](https://doi.org/10.1137/16M1063721),
>   SIAM J. Discrete Math. 30 (2016), no. 4, 2162–2176 (arXiv:1602.06894).
> * M. Kwan, L. Sauermann, and Y. Zhao, [Extension complexity of low-dimensional polytopes](https://doi.org/10.1090/tran/8614),
>   Trans. Amer. Math. Soc. 375 (2022), no. 6, 4209–4250 (arXiv:2006.08836).
> * Y. Shitov, [Sublinear extensions of polygons](https://doi.org/10.1112/plms.70137),
>   Proc. Lond. Math. Soc. 132 (2026), no. 4, e70137 (arXiv:1412.0728).

*Quoted from [FormalConjectures/Paper/PolygonExtensionComplexity.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PolygonExtensionComplexity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 API statements, counted here but not shown.

## `PolygonExtensionComplexity.polygon_extension_complexity_sqrt`

Open: stated without proof.

> Planar case of the conjecture stated immediately after Theorem 1.3 in Kwan, Sauermann, and
> Zhao (2022, arXiv:2006.08836): there exists an absolute constant $C > 0$ such that every convex
> $n$-gon $P \subset \mathbb{R}^2$ ($n \ge 3$) has linear extension complexity
> $\mathrm{xc}(P) \le C \sqrt{n}$.

```lean
theorem polygon_extension_complexity_sqrt :
    ∃ C : ℝ, 0 < C ∧ ∀ (n : ℕ), 3 ≤ n → ∀ (p : Fin n → ℝ²),
      IsConvexPolygon p →
      (extensionComplexity (convexHull ℝ (Set.range p)) : ℝ) ≤
        C * Real.sqrt (n : ℝ)
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/PolygonExtensionComplexity.lean, line 148](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PolygonExtensionComplexity.lean#L148).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/PolygonExtensionComplexity.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PolygonExtensionComplexity.lean)
- [Expressing combinatorial optimization problems by linear programs](https://doi.org/10.1016/0022-0000%2891%2990024-Y)
