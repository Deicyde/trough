---
declaration: theorem
origin: cited
lean: Erdos699.sylvester_schur, Erdos699.erdos_699, Erdos699.erdos_699.variants.of_sq_lt, Erdos699.erdos_szekeres_strengthening
statement: formalized
---

# Erdős Problem 699

> *References:*
>  * [erdosproblems.com/699](https://www.erdosproblems.com/699)
>  * [ErSz78] Erdős, P. and Szekeres, G., _Some number theoretic problems on binomial
>    coefficients_. Austral. Math. Soc. Gaz. **5** (1978), 97-99.
>  * [Le26] Lee, P., _Erdős Problem 699 in Lean: every counterexample has
>    $n \le j^2$_ (2026).
>    [github.com/Paulee314/erdos699-lean](https://github.com/Paulee314/erdos699-lean)
>  * [PALOMAR-2026-10-27-000020](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-27-000020&version=1)

*Quoted from [FormalConjectures/ErdosProblems/699.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/699.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/699](https://www.erdosproblems.com/699).

The file states 4 research or textbook statements: 2 open and 2 solved.

## `Erdos699.sylvester_schur`

Solved: stated here; a Lean proof is at [https://github.com/AllenGrahamHart/FormalConjectures-Bench/blob/482dacc4d9335240f26218cdc62032da3100392b/formalizations/erdos699/Erdos699Formalization.lean#L7679](https://github.com/AllenGrahamHart/FormalConjectures-Bench/blob/482dacc4d9335240f26218cdc62032da3100392b/formalizations/erdos699/Erdos699Formalization.lean#L7679).

> Sylvester and Schur: for $1 \le i \le n/2$ there is a prime $p > i$ dividing `n.choose i`.

```lean
theorem sylvester_schur (n i : ℕ) (hi : 1 ≤ i) (hi_half : i ≤ n / 2) :
    ∃ p : ℕ, p.Prime ∧ i < p ∧ p ∣ Nat.choose n i
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/699.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/699.lean#L40).

## `Erdos699.erdos_699`

Open: stated without proof.

> **Erdős Problem 699.** Is it true that for every $1 \le i < j \le n / 2$ there exists a prime
> $p \ge i$ with $p \mid \gcd\big(\binom{n}{i}, \binom{n}{j}\big)$?

```lean
theorem erdos_699 :
    ∀ n i j : ℕ,
      1 ≤ i →
      i < j →
      j ≤ n / 2 →
      ∃ p : ℕ, p.Prime ∧ i ≤ p ∧ p ∣ Nat.gcd (Nat.choose n i) (Nat.choose n j)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/699.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/699.lean#L49).

## `Erdos699.erdos_699.variants.of_sq_lt`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-27-000020](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-27-000020).

> Erdős Problem 699 holds when $j^2 < n$; equivalently, every counterexample has $n \le j^2$.
>
> Erdős and Szekeres [ErSz78] showed that
> $\gcd\big(\binom{n}{i}, \binom{n}{j}\big) \ge \binom{n}{i} / \binom{j}{i} \ge (n/j)^i$.
> If every prime factor of the gcd were below $i$, then the gcd would be at most $n^{i/2}$, since
> $p^{v_p \binom{n}{i}} \le n$ for every prime $p$ (Kummer) and there are at most $i/2$ primes
> below $i$. Together these give $n \le j^2$. See [Le26].

```lean
theorem erdos_699.variants.of_sq_lt :
    ∀ n i j : ℕ,
      1 ≤ i →
      i < j →
      j ≤ n / 2 →
      j ^ 2 < n →
      ∃ p : ℕ, p.Prime ∧ i ≤ p ∧ p ∣ Nat.gcd (Nat.choose n i) (Nat.choose n j)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/699.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/699.lean#L69).

## `Erdos699.erdos_szekeres_strengthening`

Open: stated without proof.

> Erdős and Szekeres conjectured that, apart from a finite exceptional set of triples `(n, i, j)`,
> one can always take `p > i` in the prime divisor statement.

```lean
theorem erdos_szekeres_strengthening :
    ∃ E : Finset (ℕ × ℕ × ℕ), ∀ n i j : ℕ,
      1 ≤ i →
      i < j →
      j ≤ n / 2 →
      (n, i, j) ∉ E →
      ∃ p : ℕ, p.Prime ∧ i < p ∧ p ∣ Nat.gcd (Nat.choose n i) (Nat.choose n j)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/699.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/699.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/699.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/699.lean)
- [erdosproblems.com/699](https://www.erdosproblems.com/699)
