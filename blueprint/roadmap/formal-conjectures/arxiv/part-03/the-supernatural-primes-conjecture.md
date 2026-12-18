---
declaration: theorem
origin: cited
lean: Arxiv.«2412.12041».supernatural_primes, Arxiv.«2412.12041».supernatural_primes_infinite, Arxiv.«2412.12041».supernatural_primes_knuth_factorial
statement: formalized
---

# The supernatural primes conjecture

> A natural function is a map $f : \mathbb{N}_{>0} \to \mathbb{N}_{>0}$ built from the identity and
> the constants by finitely many pointwise additions, multiplications and exponentiations. Every
> natural function is constant or strictly increasing. The conjecture states that no non-constant
> natural function takes only prime values, that is, the set of prime numbers is supernatural.
>
> Remark 3.4 of the reference proposes to extend the conjecture to the larger class of functions
> built also with Knuth's up-arrows $\uparrow^k$, $k \ge 1$, and possibly with the factorial.
>
> *Reference:*
> - [arxiv/2412.12041](https://arxiv.org/abs/2412.12041)
>   **Conjecture: the set of prime numbers is supernatural** by *Arnaud Mayeux*, C. R. Acad. Bulgare
>   Sci. **78** (2025), no. 11, 1585–1592,
>   [doi:10.7546/CRABS.2025.11.01](https://doi.org/10.7546/CRABS.2025.11.01), Conjecture 2.1,
>   Proposition 3.1 and Remark 3.4.

*Quoted from [FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open. It also has 5 test statements, counted here but not shown.

## `Arxiv.«2412.12041».supernatural_primes`

Open: stated without proof.

> **The supernatural primes conjecture.** Every non-constant natural function takes a value that
> is not prime.

```lean
theorem supernatural_primes (f : ℕ+ → ℕ+) (hf : IsNatural f) (hc : ¬∃ c, ∀ n, f n = c) :
    ∃ n, ¬(f n : ℕ).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean#L72).

## `Arxiv.«2412.12041».supernatural_primes_infinite`

Open: stated without proof.

> An equivalent form of `supernatural_primes` (see Proposition 3.1 of the reference): every
> non-constant natural function takes infinitely many values that are not prime.

```lean
theorem supernatural_primes_infinite (f : ℕ+ → ℕ+) (hf : IsNatural f)
    (hc : ¬∃ c, ∀ n, f n = c) : {n : ℕ+ | ¬(f n : ℕ).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean#L79).

## `Arxiv.«2412.12041».supernatural_primes_knuth_factorial`

Open: stated without proof.

> **The extended supernatural primes conjecture** (Remark 3.4 of the reference). Every function
> of the extended class with infinite image takes a value that is not prime.

```lean
theorem supernatural_primes_knuth_factorial (f : ℕ+ → ℕ) (hf : IsKnuthFactorial f)
    (hi : (Set.range f).Infinite) : ∃ n, ¬(f n).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean#L124).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2412.12041/SupernaturalPrimes.lean)
- [arxiv/2412.12041](https://arxiv.org/abs/2412.12041)
