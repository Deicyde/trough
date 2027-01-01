---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture368.conjecture368
statement: formalized
---

# Written on the Wall II - Conjecture 368

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture368.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture368.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture368.conjecture368`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 368](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a tree $T$ on $n > 2$ vertices,
>
> $$\gamma_t(T) \ge 1 + k,$$
>
> where $\gamma_t(T)$ is the total domination number and $k$ is the first step of the Havel–Hakimi
> process at which a zero appears: start from the degree sequence in non-increasing order, and at each
> step remove the largest entry $d$ and subtract one from each of the next $d$ entries.
>
> The claim is false. Take a path $b_1 b_2 b_3$ and attach to each $b_i$ a path $b_i c_i t_i$. Give
> $c_1$ two leaves, $c_2$ and $c_3$ three leaves each, and each $t_i$ four leaves ($29$ vertices).
> Here $\gamma_t = 6$, attained by $\{c_1, t_1, c_2, t_2, c_3, t_3\}$, and the first zero appears at
> step $k = 6$, so the right side is $7$. The register's own counterexample has the same shape.

```lean
theorem conjecture368 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.IsTree → 2 < Fintype.card α →
      let s : List ℕ := (Finset.univ.val.map fun v => G.degree v).sort (· ≥ ·)
      let k := sInf {i | 0 ∈ havelHakimiStep^[i] s ∨ havelHakimiStep^[i] s = []}
      1 + k ≤ G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture368.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture368.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture368.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture368.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
