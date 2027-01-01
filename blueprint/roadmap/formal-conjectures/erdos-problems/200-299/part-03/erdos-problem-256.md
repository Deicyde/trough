---
declaration: theorem
origin: cited
lean: Erdos256.sqrt_le_supNorm, Erdos256.f_le_two_pow, Erdos256.sqrt_le_f, Erdos256.erdos_256, Erdos256.erdos_256.variants.nthRoot_tendsto, Erdos256.erdos_256.variants.sqrt_two_mul_lt_f, Erdos256.erdos_256.variants.belov_konyagin, Erdos256.erdos_256.variants.atkinson, Erdos256.erdos_256.variants.odlyzko, Erdos256.erdos_256.variants.bourgain_chang
statement: formalized
---

# Erdős Problem 256

> *References:*
> - [erdosproblems.com/256](https://www.erdosproblems.com/256)
> - [ErSz59] Erdős, P. and Szekeres, G., *On the product $\prod_{k=1}^{n}(1-z^{a_k})$*. Acad. Serbe
>   Sci. Publ. Inst. Math. (1959), 29-34.
> - [At61] Atkinson, F. V., *On a problem of Erdős and Szekeres*. Canad. Math. Bull. (1961), 7-12.
> - [Er61] Erdős, Paul, *Some unsolved problems*. Magyar Tud. Akad. Mat. Kutató Int. Közl. (1961),
>   221-254.
> - [BeKo96] Belov, A. S. and Konyagin, S. V., *An estimate for the free term of a nonnegative
>   trigonometric polynomial with integer coefficients*. Mat. Zametki (1996), 627-629.
> - [Od82] Odlyzko, A. M., *Minima of cosine sums and maxima of polynomials on the unit circle*.
>   J. London Math. Soc. (2) (1982), 412-420.
> - [BoCh18] Bourgain, J. and Chang, Mei-Chu, *On a paper of Erdős and Szekeres*. J. Anal. Math.
>   (2018), 253-271.

*Quoted from [FormalConjectures/ErdosProblems/256.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/256](https://www.erdosproblems.com/256).

The file states 10 research or textbook statements: 7 solved and 3 textbook results. It also has 9 API statements, counted here but not shown.

## `Erdos256.sqrt_le_supNorm`

Textbook result, proved here.

> For every choice of positive integers $a_1,\ldots,a_n$, the supremum of
> $\lvert\prod_i (1 - z^{a_i})\rvert$ on the unit circle is at least $\sqrt{n+1}$.

```lean
theorem sqrt_le_supNorm {n : ℕ} (a : Fin n → ℕ) (ha : ∀ i, 1 ≤ a i) :
    √((n : ℝ) + 1) ≤ supNorm a
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 173](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L173).

## `Erdos256.f_le_two_pow`

Textbook result, proved here.

> The trivial upper bound $f(n) \le 2^n$.

```lean
theorem f_le_two_pow (n : ℕ) : f n ≤ 2 ^ n
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 189](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L189).

## `Erdos256.sqrt_le_f`

Textbook result, proved here.

> The lower bound $f(n) \ge \sqrt{n+1}$.

```lean
theorem sqrt_le_f (n : ℕ) : √((n : ℝ) + 1) ≤ f n
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 197](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L197).

## `Erdos256.erdos_256`

Solved: stated here without proof.

> Let $n \ge 1$ and let $f(n)$ be maximal such that for any integers $1 \le a_1 \le \cdots \le a_n$
> we have
>
> $$\max_{|z|=1} \left\lvert \prod_i (1 - z^{a_i}) \right\rvert \ge f(n).$$
>
> Is it true that there exists some constant $c > 0$ such that $\log f(n) \gg n^c$?
>
> The answer is no. Belov and Konyagin [BeKo96] proved that $\log f(n) \ll (\log n)^4$.
> Estimating $f(n)$ more sharply remains open.

```lean
theorem erdos_256 :
    ¬ (∃ c > (0 : ℝ), (fun n ↦ log (f n)) ≫ (fun n ↦ (n : ℝ) ^ c))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 212](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L212).

## `Erdos256.erdos_256.variants.nthRoot_tendsto`

Solved: stated here without proof.

> Erdős and Szekeres [ErSz59] proved that $\lim_{n\to\infty} f(n)^{1/n} = 1$.

```lean
theorem erdos_256.variants.nthRoot_tendsto :
    Tendsto (fun n : ℕ ↦ f n ^ (1 / (n : ℝ))) atTop (nhds 1)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 220](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L220).

## `Erdos256.erdos_256.variants.sqrt_two_mul_lt_f`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000074](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000074).

> Erdős and Szekeres [ErSz59] proved that $f(n) > \sqrt{2n}$.

```lean
theorem erdos_256.variants.sqrt_two_mul_lt_f (n : ℕ) (hn : 0 < n) :
    √(2 * (n : ℝ)) < f n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 229](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L229).

## `Erdos256.erdos_256.variants.belov_konyagin`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000013](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000013).

> Belov and Konyagin [BeKo96] proved that $\log f(n) \ll (\log n)^4$.

```lean
theorem erdos_256.variants.belov_konyagin :
    (fun n ↦ log (f n)) ≪ (fun n ↦ (log n) ^ 4)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 238](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L238).

## `Erdos256.erdos_256.variants.atkinson`

Solved: stated here without proof.

> Atkinson [At61] proved that $\log f(n) \ll n^{1/2} \log n$.

```lean
theorem erdos_256.variants.atkinson :
    (fun n ↦ log (f n)) ≪ (fun n ↦ (n : ℝ) ^ (1 / 2 : ℝ) * log n)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 246](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L246).

## `Erdos256.erdos_256.variants.odlyzko`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000013](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000013).

> Odlyzko [Od82] proved that $\log f(n) \ll n^{1/3} (\log n)^{4/3}$.

```lean
theorem erdos_256.variants.odlyzko :
    (fun n ↦ log (f n)) ≪
      (fun n ↦ (n : ℝ) ^ (1 / 3 : ℝ) * (log n) ^ (4 / 3 : ℝ))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 255](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L255).

## `Erdos256.erdos_256.variants.bourgain_chang`

Solved: stated here without proof.

> Bourgain and Chang [BoCh18] proved that
> $\log f^*(n) \ll (n \log n)^{1/2} \log\log n$.

```lean
theorem erdos_256.variants.bourgain_chang :
    (fun n ↦ log (fStar n)) ≪
      (fun n ↦ ((n : ℝ) * log n) ^ (1 / 2 : ℝ) * log (log n))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/256.lean, line 265](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean#L265).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/256.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/256.lean)
- [erdosproblems.com/256](https://www.erdosproblems.com/256)
