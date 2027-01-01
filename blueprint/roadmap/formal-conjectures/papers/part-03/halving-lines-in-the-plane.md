---
declaration: theorem
origin: cited
lean: Halving.halving_lines, Halving.h_exponent
statement: formalized
---

# Halving lines in the plane

> For even $n$, let $h(n)$ be the maximum number of halving lines determined by $n$ points
> in the plane with no three collinear. In the notation of [ELSS73, Definition 4.4],
> $h(2m) = e_m$.
>
> *References:*
> - [ELSS73](https://users.renyi.hu/~p_erdos/1973-07.pdf#page=7)
>   P. Erdős, L. Lovász, A. Simmons and E. G. Straus, *Dissection graphs of planar point sets*,
>   in *A Survey of Combinatorial Theory* (1973), 139–149, §§4–5.
> - [Gu26](https://hexagonmath.org/2612.02442) Q. Gu, *Almost-linear upper bounds for halving
>   lines and planar $k$-sets*, Hexagon 2612.02442 (2026).

*Quoted from [FormalConjectures/Paper/HalvingLines.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/HalvingLines.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 1 test statement and 1 API statement, counted here but not shown.

## `Halving.halving_lines`

Open: stated without proof.

> What is the order of growth, up to constant factors, of the maximum number of halving lines
> determined by $2m$ points in the plane with no three collinear?

```lean
theorem halving_lines :
    (fun m : ℕ ↦ (h (2 * m) : ℝ)) =Θ[atTop] halving_lines.answer
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/HalvingLines.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/HalvingLines.lean#L96).

## `Halving.h_exponent`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000083&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000083&version=1).

> The maximum number of halving lines satisfies $h(n) = n^{1+o(1)}$ along even $n$
> [Gu26, Theorem 1.2]. In particular, $h(2m) = o(m^{1+\varepsilon})$ for every
> $\varepsilon > 0$, as conjectured in [ELSS73, Conjecture 5.2].

```lean
theorem h_exponent :
    Tendsto (fun k : ℕ => Real.log (h (2 * k)) / Real.log (2 * k)) atTop (𝓝 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/HalvingLines.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/HalvingLines.lean#L107).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/HalvingLines.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/HalvingLines.lean)
- [ELSS73](https://users.renyi.hu/~p_erdos/1973-07.pdf#page=7)
