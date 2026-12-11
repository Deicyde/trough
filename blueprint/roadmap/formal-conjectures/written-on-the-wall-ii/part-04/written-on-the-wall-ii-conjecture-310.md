---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture310.conjecture310
statement: formalized
---

# Written on the Wall II - Conjecture 310

> *Reference:* [Ermelinda DeLaVina, Written on the Wall II](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
>
> The proof and its formalization were developed with OpenAI Codex.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture310.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture310.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture310.conjecture310`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000060&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000060&version=1).

> For a finite connected graph on more than two vertices, the total domination
> number is at most the ceiling of one plus one third of the smallest total distance
> from a vertex to all vertices.

```lean
theorem conjecture310 (G : SimpleGraph V) (hG : G.Connected) (hn : 2 < Fintype.card V) :
    G.totalDominationNumber ≤ ⌈1 + (G.minTotalDistance : ℝ) / 3⌉₊
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture310.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture310.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture310.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture310.lean)
- [Ermelinda DeLaVina, Written on the Wall II](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
