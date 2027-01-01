---
declaration: theorem
origin: cited
lean: Mathoverflow515053.mathoverflow_515053
statement: formalized
---

# Mathoverflow 515053

> Does the equation $w^5 + x^5 + y^5 + z^5 = 1$ have a nontrivial integer solution?
>
> Following the source, a solution is nontrivial when $\lvert wxyz\rvert > 1$. This excludes, for
> example, the solutions with $w = 1$, $x = -y$ and $z = 0$, and their permutations.
>
> *References:*
> - [mathoverflow/515053](https://mathoverflow.net/questions/515053), asked by user
>   [*Guruprasad*](https://mathoverflow.net/users/494406/guruprasad).
> - [Bra26] J. M. Braun, *The fourth known primitive solution to
>   $a^5+b^5+c^5+d^5=e^5$*. [arXiv:2603.05549](https://arxiv.org/abs/2603.05549).

*Quoted from [FormalConjectures/Mathoverflow/515053.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515053.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow515053.mathoverflow_515053`

Open: stated without proof.

> Are there integers $w, x, y, z$ with $w^5 + x^5 + y^5 + z^5 = 1$ and
> $\lvert wxyz\rvert > 1$?

```lean
theorem mathoverflow_515053 :
    ∃ w x y z : ℤ, w ^ 5 + x ^ 5 + y ^ 5 + z ^ 5 = 1 ∧ 1 < |w * x * y * z|
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515053.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515053.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515053.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515053.lean)
- [mathoverflow/515053](https://mathoverflow.net/questions/515053)
