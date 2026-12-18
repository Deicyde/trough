---
declaration: theorem
origin: cited
lean: OeisA394752.largest_losing_pile
statement: formalized
---

# Losing pile sizes in the octal game .404

> A move removes one or three stones from a pile and splits the remainder into two
> nonempty piles. The player who cannot move loses. The sequence lists the starting
> pile sizes $n$ with Sprague–Grundy value $G(n)=0$, including the empty position.
>
> *References:*
> - [A394752](https://oeis.org/A394752)
> - [Table of losing pile sizes](https://oeis.org/A394752/b394752.txt)

*Quoted from [FormalConjectures/OEIS/394752.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/394752.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements and 2 API statements, counted here but not shown.

## `OeisA394752.largest_losing_pile`

Open: stated without proof.

> "Conjecture: a(7) = 286 is the largest P-position; equivalently, every n >= 287 is an
> N-position (first player wins)."
> – [A394752](https://oeis.org/A394752)

```lean
theorem largest_losing_pile : IsGreatest {n : ℕ | A n} 286
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/OEIS/394752.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/394752.lean#L113).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/394752.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/394752.lean)
- [A394752](https://oeis.org/A394752)
