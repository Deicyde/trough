---
declaration: theorem
origin: cited
lean: Mathoverflow229878.mathoverflow_229878
statement: formalized
---

# Mathoverflow 229878: Primes one more than an integer with prime factors in a fixed finite set

> This file asks whether there exists a finite set of primes $P$ such that infinitely many
> tuples of nonnegative exponents make
>
> $$2^{m_0}\prod_{p\in P}p^{m_p}+1$$
>
> prime. The case of $P=\{3\}$ is the Pierpont prime conjecture, which asks whether there are
> infinitely many primes of the form $2^a3^b+1$.
>
> *References:*
> - [mathoverflow/229878](https://mathoverflow.net/questions/229878).
> - [Wikipedia, Pierpont prime](https://en.wikipedia.org/wiki/Pierpont_prime).
> - Asked by [*Ferra*](https://mathoverflow.net/users/36370/ferra).

*Quoted from [FormalConjectures/Mathoverflow/229878.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/229878.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow229878.mathoverflow_229878`

Open: stated without proof.

> Is there a finite set of primes $P$ such that infinitely many tuples of nonnegative
> exponents $(m_0,(m_p)_{p\in P})$ make $2^{m_0}\prod_{p\in P}p^{m_p}+1$ prime?

```lean
theorem mathoverflow_229878 :
    ∃ P : Finset ℕ, (∀ p ∈ P, p.Prime) ∧
      {e : ℕ × (P → ℕ) |
        Nat.Prime (2 ^ e.1 * (∏ p : P, (p : ℕ) ^ e.2 p) + 1)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/229878.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/229878.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/229878.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/229878.lean)
- [mathoverflow/229878](https://mathoverflow.net/questions/229878)
