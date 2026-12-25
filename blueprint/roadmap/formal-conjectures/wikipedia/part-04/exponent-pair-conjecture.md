---
declaration: theorem
origin: cited
lean: ExponentPair.exponent_pair_conjecture
statement: formalized
---

# Exponent pair conjecture

> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Van_der_Corput%27s_method)
> - [TTY25] T. Tao, T. Trudgian, A. Yang, *New exponent pairs, zero density estimates, and zero
>   additive energy estimates: a systematic approach*, [arXiv:2501.16779](https://arxiv.org/abs/2501.16779).
>   The definition below is the non-asymptotic form of the definition of an exponent pair in the
>   accompanying [Analytic Number Theory Exponent Database](https://github.com/teorth/expdb).

*Quoted from [FormalConjectures/Wikipedia/ExponentPair.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ExponentPair.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `ExponentPair.exponent_pair_conjecture`

Open: stated without proof.

> **Exponent pair conjecture**: $(0, 1/2)$ is an exponent pair.

```lean
theorem exponent_pair_conjecture : IsExponentPair 0 (1 / 2)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/ExponentPair.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ExponentPair.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ExponentPair.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ExponentPair.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Van_der_Corput%27s_method)
