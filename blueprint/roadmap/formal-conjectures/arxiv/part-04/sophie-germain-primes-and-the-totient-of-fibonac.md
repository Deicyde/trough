---
declaration: theorem
origin: cited
lean: Arxiv.«2604.17847».exists_prime_rankOfApparition_dvd_pisanoPeriod
statement: formalized
---

# Sophie Germain primes and the totient of Fibonacci numbers

> For an odd prime $q$, let $\pi(q)$ be the Pisano period of $q$ and let $S(q)$ be the set of residue
> classes $r$ modulo $\pi(q)$ such that $q \mid \varphi(F_m)$ for every $m \equiv r \pmod{\pi(q)}$.
> Here $z(p)$ is the rank of apparition of $p$, the least $k > 0$ with $p \mid F_k$. The paper shows
> that if a prime $p \equiv 1 \pmod{q}$ has $z(p) \mid \pi(q)$, then $S(q)$ is nonempty, and
> conjectures the converse.
>
> *Reference:* [arxiv/2604.17847](https://arxiv.org/abs/2604.17847)
> **Sophie Germain Primes and the Totient of Fibonacci Numbers**
> by *Aradhya Goel*

*Quoted from [FormalConjectures/Arxiv/2604.17847/FibonacciTotient.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2604.17847/FibonacciTotient.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2604.17847».exists_prime_rankOfApparition_dvd_pisanoPeriod`

Open: stated without proof.

> If $S(q)$ is nonempty for an odd prime $q$, then some prime $p \equiv 1 \pmod{q}$ has
> $z(p) \mid \pi(q)$.

```lean
theorem exists_prime_rankOfApparition_dvd_pisanoPeriod (q : ℕ) (hq : q.Prime) (hq2 : q ≠ 2)
    (hS : (totientClasses q).Nonempty) :
    ∃ p, p.Prime ∧ p ≡ 1 [MOD q] ∧ rankOfApparition p ∣ pisanoPeriod q
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2604.17847/FibonacciTotient.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2604.17847/FibonacciTotient.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2604.17847/FibonacciTotient.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2604.17847/FibonacciTotient.lean)
- [arxiv/2604.17847](https://arxiv.org/abs/2604.17847)
