---
declaration: theorem
origin: cited
lean: Mathoverflow350784.mathoverflow_350784
statement: formalized
---

# Mathoverflow 350784: Number of residues of a self-power sum modulo primes

> For a prime $p$, let $w_p$ be the number of distinct residues modulo $p$ of
> $k^{k+1}+(k+1)^k$ as $k$ runs through $0,\ldots,p-1$.
> Zhi-Wei Sun asked whether $w_p=(1-e^{-1})p+O(\sqrt p)$ as $p$ tends to infinity through the
> primes.
>
> *References:*
> - [mathoverflow/350784](https://mathoverflow.net/questions/350784).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/350784.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/350784.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow350784.mathoverflow_350784`

Open: stated without proof.

> Does $w_p=(1-e^{-1})p+O(\sqrt p)$ hold as $p$ tends to infinity through the primes?

```lean
theorem mathoverflow_350784 :
    (fun p : ℕ => (w p : ℝ) - (1 - Real.exp (-1)) * (p : ℝ)) =O[
      atTop ⊓ 𝓟 {p : ℕ | p.Prime}] (fun p : ℕ => Real.sqrt (p : ℝ))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/350784.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/350784.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/350784.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/350784.lean)
- [mathoverflow/350784](https://mathoverflow.net/questions/350784)
