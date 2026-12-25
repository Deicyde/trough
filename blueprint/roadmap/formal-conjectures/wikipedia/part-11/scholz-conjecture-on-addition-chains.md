---
declaration: theorem
origin: cited
lean: ScholzConjecture.scholz_conjecture
statement: formalized
---

# Scholz conjecture on addition chains

> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Scholz_conjecture)
> - [MathWorld](https://mathworld.wolfram.com/ScholzConjecture.html)
> - [Tall22](https://arxiv.org/abs/2210.13812) Amadou Tall. "The Scholz conjecture on addition
>   chain is true for infinitely many integers with $\ell(2n) = \ell(n)$." _arXiv:2210.13812_ (2022).
>   Also available as [ePrint 2023/020](https://eprint.iacr.org/2023/020).
> - [OEIS A003313](https://oeis.org/A003313)
> - [Gu26](https://hexagonmath.org/2612.02444) Q. Gu. "A counterexample to the Scholz conjecture on
>   addition chains." _Hexagon 2612.02444_ (2026).

*Quoted from [FormalConjectures/Wikipedia/ScholzConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ScholzConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 1 test statement, counted here but not shown.

## `ScholzConjecture.scholz_conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000134](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000134).

> The Scholz conjecture, also known as the Scholz-Brauer conjecture, asserts that
> for every positive integer $n$, the addition-chain length of $2^n - 1$ is at most
> $n - 1 + \ell(n)$. It is false: [Gu26] gives a counterexample.

```lean
theorem scholz_conjecture :
    ¬ ∀ (n : ℕ), 0 < n → ℓ(2 ^ n - 1) ≤ n - 1 + ℓ(n)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/ScholzConjecture.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ScholzConjecture.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ScholzConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ScholzConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Scholz_conjecture)
