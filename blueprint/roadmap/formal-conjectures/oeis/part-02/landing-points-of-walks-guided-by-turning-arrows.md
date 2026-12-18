---
declaration: theorem
origin: cited
lean: OeisA402155.opposite_landing_counts
statement: formalized
---

# Landing points of walks guided by turning arrows

> Every lattice point above the horizontal axis starts with an arrow pointing south.
> Each walker starts at $(0,1)$, follows each arrow one step and then turns it $90^\circ$
> counterclockwise. A walker stops at the first point $(x,0)$ it reaches. The next walker
> inherits the resulting arrows. The term $a(n)$ is the landing coordinate $x$ of walker $n$,
> starting with $n=1$.
>
> *References:*
> - [A402155](https://oeis.org/A402155)
> - Alper Ferudun, [Notes, proofs and sources](https://oeis.org/A402155/a402155.txt)

*Quoted from [FormalConjectures/OEIS/402155.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/402155.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 10 test statements, counted here but not shown.

## `OeisA402155.opposite_landing_counts`

Open: stated without proof.

> "(1) c(N,m) and c(N,-m) never differ by more than 1"
> — Alper Ferudun, [A402155](https://oeis.org/A402155), conjectures on the counts.
>
> Here $c(N,m)$ counts walkers among the first $N$ whose landing coordinate is $m$.

```lean
theorem opposite_landing_counts (N : ℕ) (m : ℤ) :
    ∃ xs : List ℤ, landings N = some xs ∧
      |(xs.count m : ℤ) - (xs.count (-m) : ℤ)| ≤ 1
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/OEIS/402155.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/402155.lean#L114).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/402155.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/402155.lean)
- [A402155](https://oeis.org/A402155)
