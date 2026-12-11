---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture380.conjecture380
statement: formalized
---

# Written on the Wall II - Conjecture 380

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a proof submitted on 27
> November 2026 that has not been reviewed. Ari Gilchrist's formal proof is registered on Palomar
> (PALOMAR-2026-11-27-000089).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture380.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture380.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture380.conjecture380`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000089](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000089).

> WOWII [Conjecture 380](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a tree $T$ on $n > 2$ vertices,
>
> $$\gamma_t(T) \ge \frac{|D_{\mathrm{even}}(T)|}{\mathrm{ecc}(C) - 1},$$
>
> where $\gamma_t(T)$ is the total domination number, $D_{\mathrm{even}}(T)$ is the set of vertices
> of even degree, $C$ is the center of $T$, and $\mathrm{ecc}(C)$ is the largest distance from a
> vertex outside $C$ to $C$.
>
> When $\mathrm{ecc}(C) \le 1$ (stars and double stars), the denominator is $0$ or negative, so the
> right side is $0$ or negative and the bound holds trivially.

```lean
theorem conjecture380 (T : SimpleGraph α) [DecidableRel T.Adj] (hT : T.IsTree)
    (hn : 2 < Fintype.card α) :
    let Deven := Finset.univ.filter fun v => Even (T.degree v)
    (Deven.card : ℝ) / ((ecc T T.center : ℝ) - 1) ≤ T.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture380.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture380.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture380.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture380.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
