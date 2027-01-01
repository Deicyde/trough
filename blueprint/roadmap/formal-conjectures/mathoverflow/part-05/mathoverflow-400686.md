---
declaration: theorem
origin: cited
lean: Mathoverflow400686.mathoverflow_400686
statement: formalized
---

# Mathoverflow 400686

> For an odd prime $p$, let $\operatorname{ord}_p(2)$ be the multiplicative order of $2$ modulo
> $p$. Does the series $\sum_p 1 / \operatorname{ord}_p(2)^2$ over the odd primes converge?
> This is a weakened form of the expectation behind Artin's conjecture that these orders are
> often large.
>
> *References:*
> - [mathoverflow/400686](https://mathoverflow.net/questions/400686), asked by user
>   [*Daniel Loughran*](https://mathoverflow.net/users/5101/daniel-loughran).

*Quoted from [FormalConjectures/Mathoverflow/400686.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/400686.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow400686.mathoverflow_400686`

Open: stated without proof.

> Does $\sum_p 1 / \operatorname{ord}_p(2)^2$, summed over the odd primes $p$, converge?

```lean
theorem mathoverflow_400686 :
    Summable (fun p : {p : ℕ // p.Prime ∧ p ≠ 2} =>
      1 / (orderOf (2 : ZMod p.1) : ℝ) ^ 2)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/400686.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/400686.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/400686.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/400686.lean)
- [mathoverflow/400686](https://mathoverflow.net/questions/400686)
