---
declaration: theorem
origin: cited
lean: Erdos935.erdos_935.parts.i, Erdos935.erdos_935.variants.parts_i_of_abc, Erdos935.erdos_935.parts.ii, Erdos935.erdos_935.parts.iii, Erdos935.erdos_935.variants.parts_iii_of_abc, Erdos935.erdos_935.variants.mahler, Erdos935.erdos_935.variants.ell_two
statement: formalized
---

# Erdős Problem 935

> *References:*
> - [erdosproblems.com/935](https://www.erdosproblems.com/935)
> - [Er76d] Erdős, P., *Problems and results on number theoretic properties of consecutive integers
>   and related questions*. Proceedings of the Fifth Manitoba Conference on Numerical Mathematics
>   (Univ. Manitoba, Winnipeg, Man., 1975) (1976), 25-44.
>   [PDF](https://www.renyi.hu/~p_erdos/1976-39.pdf)
> - [Fe26] Feng, T. et al., *Semi-Autonomous Mathematics Discovery with Gemini: A Case Study on the
>   Erdős Problems*. [arXiv:2601.22401](https://arxiv.org/abs/2601.22401) (2026).
>
> The powerful part $Q_2(m)$ of $m$ is `Erdos367.B 2 m`, the product of $p^a$ over the primes $p$
> with $p^a \parallel m$ and $a \geq 2$. The second question is essentially the same as
> [erdosproblems.com/367](https://www.erdosproblems.com/367).

*Quoted from [FormalConjectures/ErdosProblems/935.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/935](https://www.erdosproblems.com/935).

The file states 7 research or textbook statements: 7 solved.

## `Erdos935.erdos_935.parts.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000130](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000130).

> For any integer $n=\prod p^{k_p}$ let $Q_2(n)$ be the powerful part of $n$, so that
>
> $$Q_2(n) = \prod_{\substack{p\\ k_p\geq 2}}p^{k_p}.$$
>
> Is it true that, for every $\epsilon>0$ and $\ell\geq 1$, if $n$ is sufficiently large then
>
> $$Q_2(n(n+1)\cdots(n+\ell))\lt n^{2+\epsilon}?$$
>
> A problem of Erdős [Er76d, p. 32], who writes that if this is true then it seems very difficult to
> prove. This is the first part.
>
> The answer is yes: Kearney gave a Lean proof, registered as
> [PALOMAR-2026-12-18-000130](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000130).

```lean
theorem erdos_935.parts.i :
    ∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ᶠ n : ℕ in atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/935.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean#L59).

## `Erdos935.erdos_935.variants.parts_i_of_abc`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000057&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000057&version=1).

> The abc conjecture implies the first part: for every $\varepsilon > 0$ and $\ell \geq 1$ the powerful
> part $Q_2(n(n+1)\cdots(n+\ell))$ is less than $n^{2+\varepsilon}$ for all sufficiently large $n$.
> Conditional on `ABC.abc`, by one application of abc giving
> $\operatorname{rad}(n(n+1)\cdots(n+\ell)) \gg n^{\ell-\varepsilon}$ together with
> $Q_2(N)\operatorname{rad}(N)^2 \leq N^2$ (de Weger and van de Woestijne, 1999, Prop. 3.3).

```lean
theorem erdos_935.variants.parts_i_of_abc (habc : type_of% ABC.abc) :
    ∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ᶠ n : ℕ in atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/935.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean#L73).

## `Erdos935.erdos_935.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000027](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000027).

> For any integer $n=\prod p^{k_p}$ let $Q_2(n)$ be the powerful part of $n$, so that
>
> $$Q_2(n) = \prod_{\substack{p\\ k_p\geq 2}}p^{k_p}.$$
>
> If $\ell\geq 2$ then is
>
> $$\limsup_{n\to \infty}\frac{Q_2(n(n+1)\cdots(n+\ell))}{n^2}$$
>
> infinite?
>
> This is the second part. We write "infinite" as: for every $C$, $C n^2 < Q_2(\cdots)$ for infinitely
> many $n$. The answer is yes, by the Pell equation construction of `erdos_935.variants.ell_two`
> (the case $\ell = 2$); for larger $\ell$ the product for $\ell = 2$ divides the product for $\ell$,
> and $Q_2$ does not decrease under divisibility.

```lean
theorem erdos_935.parts.ii :
    ∀ ℓ : ℕ, 2 ≤ ℓ → ∀ C : ℝ, ∃ᶠ n : ℕ in atTop,
      C * (n : ℝ) ^ 2 < ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/935.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean#L92).

## `Erdos935.erdos_935.parts.iii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000130](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000130).

> For any integer $n=\prod p^{k_p}$ let $Q_2(n)$ be the powerful part of $n$, so that
>
> $$Q_2(n) = \prod_{\substack{p\\ k_p\geq 2}}p^{k_p}.$$
>
> If $\ell\geq 2$ then is
>
> $$\lim_{n\to \infty}\frac{Q_2(n(n+1)\cdots(n+\ell))}{n^{\ell+1}}=0?$$
>
> This is the third part. The restriction $\ell \geq 2$ is needed: for $\ell = 1$ the Pell solutions of
> `erdos_935.variants.mahler` give $Q_2(n(n+1)) = n(n+1)$ infinitely often.
>
> The answer is yes: Kearney gave a Lean proof, registered as
> [PALOMAR-2026-12-18-000130](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000130).

```lean
theorem erdos_935.parts.iii :
    ∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
      (fun n : ℕ ↦ ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1))
      atTop (nhds 0)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/935.lean, line 111](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean#L111).

## `Erdos935.erdos_935.variants.parts_iii_of_abc`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000057&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000057&version=1).

> The abc conjecture implies the third part: for every $\ell \geq 2$,
> $Q_2(n(n+1)\cdots(n+\ell)) / n^{\ell+1} \to 0$. Conditional on `ABC.abc`; it follows from the
> first part, as the entry's proof records.

```lean
theorem erdos_935.variants.parts_iii_of_abc (habc : type_of% ABC.abc) :
    ∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
      (fun n : ℕ ↦ ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1))
      atTop (nhds 0)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/935.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean#L124).

## `Erdos935.erdos_935.variants.mahler`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000027](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000027).

> A result of Mahler implies, for every $\ell\geq 1$,
>
> $$\limsup_{n\to \infty}\frac{Q_2(n(n+1)\cdots(n+\ell))}{n^2}\geq 1.$$
>
> Erdős [Er76d, pp. 31-32] derives this from the infinitely many solutions of $x^2-8y^2=1$, which
> give consecutive powerful numbers. We write $\limsup \geq 1$ as: for every $\varepsilon > 0$,
> $(1-\varepsilon) n^2 < Q_2(\cdots)$ for infinitely many $n$.

```lean
theorem erdos_935.variants.mahler :
    ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop,
      (1 - ε) * (n : ℝ) ^ 2 < ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/935.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean#L140).

## `Erdos935.erdos_935.variants.ell_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000027](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000027).

> The construction of van Doorn for [367] (also given by Aletheia [Fe26, §4.2]) proves the second
> part in the affirmative: a construction via solutions to the Pell equation $x^2-8y^2=1$ implies
>
> $$\limsup_{n\to \infty}\frac{Q_2(n(n+1)(n+2))}{n^2}=\infty.$$
>
> This is the case $\ell = 2$, stated as in `erdos_935.parts.ii`.

```lean
theorem erdos_935.variants.ell_two :
    ∀ C : ℝ, ∃ᶠ n : ℕ in atTop,
      C * (n : ℝ) ^ 2 < ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + 2), m) : ℕ) : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/935.lean, line 154](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean#L154).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/935.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/935.lean)
- [erdosproblems.com/935](https://www.erdosproblems.com/935)
