---
declaration: theorem
origin: cited
lean: Erdos1200.erdos_1200, Erdos1200.erdos_1200.variants.small_sieve
statement: formalized
---

# Erdős Problem 1200

> *References:*
> - [erdosproblems.com/1200](https://www.erdosproblems.com/1200)
> - [Er80] Erdős, Paul, *A survey of problems in combinatorial number theory*. Ann. Discrete Math.
>   (1980), 89-115.
> - [ErRu80] Erdős, P. and Ruzsa, I. Z., *On the small sieve. I. Sifting by primes*. J. Number
>   Theory (1980), 385--394.

*Quoted from [FormalConjectures/ErdosProblems/1200.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1200.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1200](https://www.erdosproblems.com/1200).

The file states 2 research or textbook statements: 2 open.

## `Erdos1200.erdos_1200`

Open: stated without proof.

> There exists a constant $C$ such that for all large $x$ there is a collection of primes
> $p_1\lt \cdots\lt p_k\lt x$ with $\sum\frac{1}{p_i}\lt C$ together with a system of congruences
> $a_i\pmod{p_i}$ such that every integer $1 \leq n\lt x$ satisfies at least one of these congruences.
>
> A conjecture of Erdős and Ruzsa, which Erdős described in [Er80] as 'surprising'.
>
> It suffices to consider integer $x$, since for real $x$ the primes $p < x$ and the integers
> $n < x$ are the same as those below $\lceil x \rceil$.

```lean
theorem erdos_1200 :
    ∃ C : ℝ, ∀ᶠ x : ℕ in atTop, ∃ P : Finset ℕ, (∀ p ∈ P, p.Prime ∧ p < x) ∧
      ∑ p ∈ P, (1 : ℝ) / p < C ∧
      ∃ a : ℕ → ℕ, ∀ n, 1 ≤ n → n < x → ∃ p ∈ P, n ≡ a p [MOD p]
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1200.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1200.lean#L48).

## `Erdos1200.erdos_1200.variants.small_sieve`

Open: stated without proof.

> In [ErRu80] the question is asked in the opposite direction: if $p_1\lt \cdots\lt p_k\lt x$ are primes
> with $\sum\frac{1}{p_i}\leq C$ and $a_i\pmod{p_i}$ are any residue classes, must there always be
> $\gg_C x$ many integers $1 \leq n\lt x$ avoiding all of them? A positive answer disproves
> `erdos_1200`.

```lean
theorem erdos_1200.variants.small_sieve :
    ∀ C : ℝ, ∃ c > (0 : ℝ), ∀ᶠ x : ℕ in atTop, ∀ P : Finset ℕ, (∀ p ∈ P, p.Prime ∧ p < x) →
      ∑ p ∈ P, (1 : ℝ) / p ≤ C → ∀ a : ℕ → ℕ,
        c * x ≤ ((Finset.Ico 1 x).filter fun n ↦ ∀ p ∈ P, ¬ n ≡ a p [MOD p]).card
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1200.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1200.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1200.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1200.lean)
- [erdosproblems.com/1200](https://www.erdosproblems.com/1200)
