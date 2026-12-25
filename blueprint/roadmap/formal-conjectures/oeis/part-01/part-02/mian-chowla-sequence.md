---
declaration: theorem
origin: cited
lean: OeisA5282.conjecture
statement: formalized
---

# Mian–Chowla sequence

> The Mian–Chowla sequence is the greedy Sidon sequence (`greedySidon` from
> `FormalConjecturesForMathlib.Combinatorics.Basic`): $a(1) = 1$, and $a(n)$ is the smallest
> integer larger than $a(n-1)$ such that the pairwise sums $a(i) + a(j)$ with $1 \le i \le j \le n$
> are all distinct.
>
> We index the sequence from $0$, so that $a(0) = 1$ is the first term; the OEIS entry lists its
> terms starting at $n = 1$.  This is a different question from Erdős Problem 340
> (`FormalConjectures/ErdosProblems/340.lean`), which asks about the order of growth of the
> counting function.
>
> *References:*
> - [A005282](https://oeis.org/A005282)
> - [Erdős Problem 340\](../ErdosProblems/340.lean)

*Quoted from [FormalConjectures/OEIS/5282.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/5282.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements, counted here but not shown.

## `OeisA5282.conjecture`

Open: stated without proof.

> Conjecture (Thomas Ordowski, 2014): $a(n) \sim n^3 / \log(n)^2$.
>
> - [A005282](https://oeis.org/A005282)

```lean
theorem conjecture :
    Asymptotics.IsEquivalent Filter.atTop (fun n : ℕ => (a n : ℝ))
      (fun n : ℕ => ((n : ℝ) + 1) ^ 3 / (Real.log ((n : ℝ) + 1)) ^ 2)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/5282.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/5282.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/5282.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/5282.lean)
- [A005282](https://oeis.org/A005282)
