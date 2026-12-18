---
declaration: theorem
origin: cited
lean: Erdos1003.erdos_1003, Erdos1003.erdos_1003.variants.Icc, Erdos1003.erdos_1003.variants.eps87, Erdos1003.erdos_1003_fermat_product, Erdos1003.erdos_1003_mersenne_obstruction
statement: formalized
---

# Erdős Problem 1003

> *Reference:* [erdosproblems.com/1003](https://www.erdosproblems.com/1003)

*Quoted from [FormalConjectures/ErdosProblems/1003.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1003.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1003](https://www.erdosproblems.com/1003).

The file states 5 research or textbook statements: 2 open, 1 solved and 2 textbook results. It also has 1 test statement, counted here but not shown.

## `Erdos1003.erdos_1003`

Open: stated without proof.

> Are there infinitely many solutions to $\phi(n) = \phi(n+1)$, where $\phi$ is the Euler totient
> function?

```lean
theorem erdos_1003 : Set.Infinite {n | φ n = φ (n + 1)}
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1003.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1003.lean#L38).

## `Erdos1003.erdos_1003.variants.Icc`

Open: stated without proof.

> Erdős [Er85e] says that, presumably, for every $k \geq 1$ the equation
>
> $$\phi(n) = \phi(n+1) = \cdots = \phi (n+k)$$
>
> has infinitely many solutions.
>
> [Er85e] Erdős, P., _Some problems and results in number theory_. Number theory and combinatorics. Japan 1984 (Tokyo, Okayama and Kyoto, 1984) (1985), 65-87.

```lean
theorem erdos_1003.variants.Icc :
    ∀ k ≥ 1, {n | ∀ i ∈ Set.Icc 1 k, φ n = φ (n + i)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1003.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1003.lean#L48).

## `Erdos1003.erdos_1003.variants.eps87`

Solved: stated here without proof.

> Erdős, Pomerance, and Sárközy [EPS87] proved that for all large $x$, the number
> of $n \leq x$ with $\phi(n) = \phi(n+1)$ is at most
>
> $$\frac{x}{\exp((\log x)^{1/3})}$$
>
> .
>
> [EPS87] Erd\H os, Paul and Pomerance, Carl and S\'ark\"ozy, Andr\'as, _On locally repeated values of certain arithmetic functions_. {II}. Proc. Amer. Math. Soc. (1987), 1--7.

```lean
theorem erdos_1003.variants.eps87 :  ∀ᶠ x in atTop,
    {(n : ℕ) | (n ≤ x) ∧ φ n = φ (n + 1)}.ncard ≤
      x / Real.exp ((x.log) ^ ((1 : ℝ) / 3))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1003.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1003.lean#L59).

## `Erdos1003.erdos_1003_fermat_product`

Textbook result, proved here.

> Fermat-product construction: if $2^{2^i} + 1$ is prime for every $i < m$, then
> $\phi(2^{2^m} - 1) = \phi(2^{2^m})$.

```lean
theorem erdos_1003_fermat_product {m : ℕ}
    (h : ∀ i < m, Nat.Prime (2 ^ (2 ^ i) + 1)) :
    φ (2 ^ (2 ^ m) - 1) = φ (2 ^ (2 ^ m))
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1003.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1003.lean#L69).

## `Erdos1003.erdos_1003_mersenne_obstruction`

Textbook result, proved here.

> Mersenne-prime obstruction: for $k \ge 3$ with $2^k - 1$ prime, $\phi(2^k - 1) \ne \phi(2^k)$.

```lean
theorem erdos_1003_mersenne_obstruction {k : ℕ} (hk : 3 ≤ k)
    (hp : Nat.Prime (2 ^ k - 1)) :
    φ (2 ^ k - 1) ≠ φ (2 ^ k)
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1003.lean, line 125](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1003.lean#L125).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1003.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1003.lean)
- [erdosproblems.com/1003](https://www.erdosproblems.com/1003)
