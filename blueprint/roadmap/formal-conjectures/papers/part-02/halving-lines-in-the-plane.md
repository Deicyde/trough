---
declaration: theorem
origin: cited
lean: Halving.halving_lines
statement: formalized
---

# Halving lines in the plane

> For even $n$, let $h(n)$ be the maximum number of halving lines determined by $n$ points
> in the plane with no three collinear. In the notation of [ELSS73, Definition 4.4],
> $h(2m) = e_m$.
>
> *Reference:* [ELSS73](https://users.renyi.hu/~p_erdos/1973-07.pdf#page=7)
> P. Erdős, L. Lovász, A. Simmons and E. G. Straus, *Dissection graphs of planar point sets*,
> in *A Survey of Combinatorial Theory* (1973), 139–149, §§4–5.

*Quoted from [FormalConjectures/Paper/HalvingLines.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/HalvingLines.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement and 1 API statement, counted here but not shown.

## `Halving.halving_lines`

Open: stated without proof.

> What is the order of growth, up to constant factors, of the maximum number of halving lines
> determined by $2m$ points in the plane with no three collinear?

```lean
theorem halving_lines :
    (fun m : ℕ ↦ (h (2 * m) : ℝ)) =Θ[atTop] halving_lines.answer
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/HalvingLines.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/HalvingLines.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/HalvingLines.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/HalvingLines.lean)
- [ELSS73](https://users.renyi.hu/~p_erdos/1973-07.pdf#page=7)
