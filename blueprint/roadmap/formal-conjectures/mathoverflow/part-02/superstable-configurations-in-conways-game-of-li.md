---
declaration: theorem
origin: cited
lean: Mathoverflow132687.mathoverflow_132687
statement: formalized
---

# Superstable configurations in Conway's Game of Life

> In [MathOverflow question 132687](https://mathoverflow.net/questions/132687#question),
> Joel David Hamkins asks (Question 1) whether there exists a superstable pattern in Conway's Game
> of Life: a finite pattern containing a live cell that must eventually return at the same
> coordinates under every possible choice of the initial exterior. The post leaves the answer open;
> here we formalize Question 1 as an open existence question. Exterior boards may have infinitely
> many live cells.
>
> In an answer on the same thread, Noam D. Elkies discusses the related question of keeping a
> particular cell alive at every tick regardless of the initial exterior.

*Quoted from [FormalConjectures/Mathoverflow/132687.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/132687.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements and 3 API statements, counted here but not shown.

## `Mathoverflow132687.mathoverflow_132687`

Open: stated without proof.

> Does there exist a finite superstable pattern containing a live cell (Question 1), i.e., a
> pattern on a finite window that must eventually return at the same coordinates under every
> possible choice of the initial exterior?

```lean
theorem mathoverflow_132687 : ∃ window live : Finset Cell, IsSuperstable window live
```

Category `research open`; AMS [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Mathoverflow/132687.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/132687.lean#L112).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/132687.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/132687.lean)
