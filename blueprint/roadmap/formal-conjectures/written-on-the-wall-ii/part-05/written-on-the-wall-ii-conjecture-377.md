---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture377.conjecture377
statement: formalized
---

# Written on the Wall II - Conjecture 377

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a proof submitted on 25
> November 2026 that has not been reviewed. Ari Gilchrist's formal proof is registered on Palomar
> (PALOMAR-2026-11-27-000090).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture377.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture377.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture377.conjecture377`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000090](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000090).

> WOWII [Conjecture 377](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a tree $T$ on $n > 2$ vertices,
>
> $$\gamma_t(T) \ge \mathrm{isolates}(\langle M \rangle) + \text{upper median}(T),$$
>
> where $\gamma_t(T)$ is the total domination number, $M$ is the set of vertices of maximum
> degree, $\mathrm{isolates}(\langle M \rangle)$ is the number of vertices of $M$ with no neighbour
> in $M$, and the upper median is the entry $d_{\lfloor n/2 \rfloor + 1}$ of the degree sequence
> $d_1 \le \dots \le d_n$ (the median when $n$ is odd).

```lean
theorem conjecture377 (T : SimpleGraph α) [DecidableRel T.Adj] (hT : T.IsTree)
    (hn : 2 < Fintype.card α) :
    let M := Finset.univ.filter fun v => T.degree v = T.maxDegree
    let upperMedian :=
      ((Finset.univ.val.map fun v => T.degree v).sort (· ≤ ·)).getD (Fintype.card α / 2) 0
    (M.filter fun v => ∀ u ∈ M, ¬ T.Adj v u).card + upperMedian ≤
      T.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture377.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture377.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture377.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture377.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
