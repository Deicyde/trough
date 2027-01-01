---
declaration: theorem
origin: cited
lean: Mathoverflow225929.mathoverflow_225929
statement: formalized
---

# Mathoverflow 225929: Generating prime numbers

> By Mills' theorem, there is a real number $c$ such that $\lfloor c^{3^n} \rfloor$ is prime
> for every positive integer $n$.
>
> Is there a real number $d$ such that $\lfloor d^n \rfloor$ is prime for every positive
> integer $n$?
>
> It is unknown even whether $\lfloor (8/7)^n \rfloor$ is composite for infinitely many $n$.
> For the rationals $3/2$ and $4/3$, Forman and Shapiro proved that $\lfloor a^n \rfloor$ is
> composite for infinitely many $n$.
>
> *References:*
> - [mathoverflow/225929](https://mathoverflow.net/questions/225929).
> - [Mills' constant](https://en.wikipedia.org/wiki/Mills%27_constant).

*Quoted from [FormalConjectures/Mathoverflow/225929.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/225929.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow225929.mathoverflow_225929`

Open: stated without proof.

> Is there a real number $d$ such that $\lfloor d^n \rfloor$ is prime for every positive
> integer $n$?

```lean
theorem mathoverflow_225929 :
    ∃ d : ℝ, ∀ n : ℕ, 0 < n → Nat.Prime ⌊d ^ n⌋₊
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/225929.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/225929.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/225929.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/225929.lean)
- [mathoverflow/225929](https://mathoverflow.net/questions/225929)
