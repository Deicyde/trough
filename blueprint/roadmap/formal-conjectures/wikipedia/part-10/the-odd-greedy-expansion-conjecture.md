---
declaration: theorem
origin: cited
lean: OddGreedyExpansion.odd_greedy_expansion_conjecture
statement: formalized
---

# The Odd Greedy Expansion Conjecture

> For a rational number $q \in (0, 1)$ with odd denominator, the *odd greedy algorithm*
> constructs a representation of $q$ as a sum of distinct unit fractions with odd denominators:
> starting from $(q_0, m_0) = (q, 1)$, as long as $q_k > 0$, choose the smallest odd integer
> $m_{k+1} > m_k$ such that $1 / m_{k+1} \le q_k$, and set $q_{k+1} = q_k - 1 / m_{k+1}$.
>
> Unlike the ordinary Sylvester–Fibonacci greedy algorithm (which always terminates because the
> numerator strictly decreases), the odd greedy algorithm can increase the numerator, and it is an
> open problem—posed by Sherman Stein and popularized by Erdős, Graham, and Wagon—whether the odd
> greedy expansion terminates in finitely many steps for every rational $q \in (0, 1)$ with odd
> denominator.
>
> *References:*
> - [Wikipedia: Greedy algorithm for Egyptian fractions](https://en.wikipedia.org/wiki/Greedy_algorithm_for_Egyptian_fractions)

*Quoted from [FormalConjectures/Wikipedia/OddGreedyExpansion.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OddGreedyExpansion.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `OddGreedyExpansion.odd_greedy_expansion_conjecture`

Open: stated without proof.

> **The Odd Greedy Expansion Conjecture** (Stein; Erdős–Graham; Wagon).
>
> For every rational number $q \in (0, 1)$ with odd denominator `q.den`, the odd greedy algorithm
> terminates in finitely many steps (reaches remainder $0$).

```lean
theorem odd_greedy_expansion_conjecture (q : ℚ) (hq0 : 0 < q) (hq1 : q < 1)
    (hodd : Odd q.den) :
    ∃ k : ℕ, (oddGreedyIter q k).1 = 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/OddGreedyExpansion.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OddGreedyExpansion.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/OddGreedyExpansion.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OddGreedyExpansion.lean)
- [Wikipedia: Greedy algorithm for Egyptian fractions](https://en.wikipedia.org/wiki/Greedy_algorithm_for_Egyptian_fractions)
