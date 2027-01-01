---
declaration: theorem
origin: cited
lean: Mathoverflow515749.mathoverflow_515749
statement: formalized
---

# Mathoverflow 515749: Finiteness of Heron beanstalks

> Start with $\{1,\ldots,n\}$ and repeatedly adjoin the area of any triangle whose side lengths
> are already present, whenever that area is a positive integer. Side lengths may be repeated.
> The resulting closure $H_n$ is called the Heron beanstalk. For example,
> $H_5=\{1,2,3,4,5,6,12\}$, and the closure was computed to be finite for every $n\le64$.
>
> *References:*
> - [mathoverflow/515749](https://mathoverflow.net/questions/515749).
> - Asked by [*Philip Weiss*](https://mathoverflow.net/users/477593/philip-weiss).

*Quoted from [FormalConjectures/Mathoverflow/515749.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515749.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow515749.mathoverflow_515749`

Open: stated without proof.

> Is the Heron beanstalk $H_n$ finite for every $n\ge1$?

```lean
theorem mathoverflow_515749 :
    ∀ n : ℕ, 1 ≤ n → {k : ℕ | HeronBeanstalk n k}.Finite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515749.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515749.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515749.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515749.lean)
- [mathoverflow/515749](https://mathoverflow.net/questions/515749)
