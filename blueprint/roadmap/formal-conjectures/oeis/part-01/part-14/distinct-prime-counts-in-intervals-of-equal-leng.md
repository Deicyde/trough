---
declaration: theorem
origin: cited
lean: OeisA230022.conjecture_1, OeisA230022.conjecture_2
statement: formalized
---

# Distinct prime counts in intervals of equal length

> For $0 \le k < n$, count the primes in $(kn,(k+1)n]$. The term $a(n)$ is the number of
> distinct counts. For instance, the counts $2,1,1$ for $n = 3$ give $a(3) = 2$.
>
> *References:*
> - [A230022](https://oeis.org/A230022)
> - [A000720](https://oeis.org/A000720)
> - Z.-W. Sun, [Problems on combinatorial properties of primes](https://arxiv.org/abs/1402.6641),
>   Conjecture 2.10 for part (i).

*Quoted from [FormalConjectures/OEIS/230022.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/230022.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 8 test statements and 1 API statement, counted here but not shown.

## `OeisA230022.conjecture_1`

Open: stated without proof.

> "Conjecture: (i) a(n) is at least sqrt(n-1) for each n > 0, and equality holds only when
> n is 2 or 26."
>
> We square both sides of $a(n) \ge \sqrt{n-1}$, which are nonnegative.

```lean
theorem conjecture_1 (n : ℕ) (hn : 0 < n) :
    n - 1 ≤ a n ^ 2 ∧ (a n ^ 2 = n - 1 → n = 2 ∨ n = 26)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/230022.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/230022.lean#L82).

## `OeisA230022.conjecture_2`

Open: stated without proof.

> "(ii) The sequence contains all positive integers."

```lean
theorem conjecture_2 (m : ℕ) (hm : 0 < m) : ∃ n : ℕ, 0 < n ∧ a n = m
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/230022.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/230022.lean#L90).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/230022.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/230022.lean)
- [A230022](https://oeis.org/A230022)
