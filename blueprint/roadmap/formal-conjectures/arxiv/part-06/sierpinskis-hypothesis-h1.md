---
declaration: theorem
origin: cited
lean: Arxiv.«2512.22413».sierpinski_hypothesis_H1
statement: formalized
---

# Sierpiński's Hypothesis H1

> Arrange the first $n^2$ positive integers in an $n \times n$ square, row by row. Sierpiński's
> Hypothesis H1 (1958) states that for every $n \ge 2$ each row of this square contains a prime. The
> hypothesis implies both Legendre's and Oppermann's conjectures. The paper verifies it for all
> $n \le 10\,070\,368\,414$ and shows that for larger $n$ at least a quarter of the rows contain a
> prime.
>
> *Reference:* [arxiv/2512.22413](https://arxiv.org/abs/2512.22413)
> **Sierpiński's Hypothesis H1**
> by *Matt Visser*

*Quoted from [FormalConjectures/Arxiv/2512.22413/SierpinskiH1.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2512.22413/SierpinskiH1.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2512.22413».sierpinski_hypothesis_H1`

Open: stated without proof.

> **Sierpiński's Hypothesis H1**: for every $n \ge 2$, each row $k$ of the $n \times n$ square,
> which consists of the integers $(k - 1) \cdot n + 1, \dots, k \cdot n$, contains a prime.

```lean
theorem sierpinski_hypothesis_H1 (n : ℕ) (hn : 2 ≤ n) (k : ℕ) (hk : k ∈ Finset.Icc 1 n) :
    ∃ p, p.Prime ∧ (k - 1) * n < p ∧ p ≤ k * n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2512.22413/SierpinskiH1.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2512.22413/SierpinskiH1.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2512.22413/SierpinskiH1.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2512.22413/SierpinskiH1.lean)
- [arxiv/2512.22413](https://arxiv.org/abs/2512.22413)
