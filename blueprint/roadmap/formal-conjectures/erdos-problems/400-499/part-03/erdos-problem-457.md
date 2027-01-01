---
declaration: theorem
origin: cited
lean: Erdos457.erdos_457, Erdos457.erdos_457.variants.qnk, Erdos457.erdos_457.variants.one_sub, Erdos457.erdos_457.variants.upper
statement: formalized
---

# Erdős Problem 457

> *Reference:* [erdosproblems.com/457](https://www.erdosproblems.com/457)

*Quoted from [FormalConjectures/ErdosProblems/457.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/457.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/457](https://www.erdosproblems.com/457).

The file states 4 research or textbook statements: 1 open and 3 solved.

## `Erdos457.erdos_457`

Solved: stated here; a Lean proof is at [https://github.com/Woett/Lean-files/blob/main/ErdosProblem457.lean](https://github.com/Woett/Lean-files/blob/main/ErdosProblem457.lean).

> Is there some $\epsilon > 0$ such that there are infinitely
> many $n$ where all primes $p \le (2 + \epsilon) \log n$ divide
>
> $$
>   \prod_{1 \le i \le \log n} (n + i)?
> $$
>
> This was formalized in Lean by Baretto and van Doorn using Aristotle.

```lean
theorem erdos_457 : ∃ ε > (0 : ℝ),
    { (n : ℕ) | ∀ (p : ℕ), p ≤ (2 + ε) * Real.log n → p.Prime →
      p ∣ ∏ i ∈ Finset.Icc 1 ⌊Real.log n⌋₊, (n + i) }.Infinite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/457.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/457.lean#L41).

## `Erdos457.erdos_457.variants.qnk`

Proved here.

> More generally, let $q(n, k)$ denote the least prime which
> does not divide $\prod_{1 \le i \le k}(n + i)$. This
> problem asks whether $q(n, \log n) \ge (2 + \epsilon) \log n$
> infinitely often.
>
> This follows from `erdos_457`: if every prime $p \le (2 + \epsilon) \log n$
> divides $\prod_{1 \le i \le \log n} (n + i)$, then $q(n, \log n)$, the least
> prime not dividing this product, must exceed $(2 + \epsilon) \log n$.

```lean
theorem erdos_457.variants.qnk : ∃ ε > (0 : ℝ),
    { (n : ℕ) | (2 + ε) * Real.log n ≤ q n (Real.log n) }.Infinite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/457.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/457.lean#L63).

## `Erdos457.erdos_457.variants.one_sub`

Open: stated without proof.

> Taking $n$ to be the product of primes
> between $\log n$ and $(2 + o(1)) \log n$ gives an example where
>
> $$
>   q(n, \log n) \ge (2 + o(1)) \log n.
> $$
>
> Can one prove that $q(n, \log n) < (1 - \epsilon) (\log n)^2$
> for all large $n$ and some $\epsilon > 0$?

```lean
theorem erdos_457.variants.one_sub : ∃ ε > (0 : ℝ),
    ∀ᶠ n in Filter.atTop, q n (Real.log n) < (1 - ε) * Real.log n ^ 2
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/457.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/457.lean#L84).

## `Erdos457.erdos_457.variants.upper`

Solved: stated here without proof.

> The upper bound
>
> $$
>   q(n, \log n) \le (1 + o(1)) (\log n)^2
> $$
>
> is noted at [erdosproblems.com/1181](https://www.erdosproblems.com/1181): every prime below
> $q(n, k)$ divides $\prod_{1 \le i \le k}(n + i)$, so their product is at most this product.
> Erdős states the bound $q(n, k) < (1 + o(1)) k \log n$ in
> [Er79d, p. 78, (10)](https://www.renyi.hu/~p_erdos/1979-23.pdf#page=8), and the case
> $k = \lfloor \log n \rfloor$ gives this bound. The constant $1$ uses the prime number theorem.
>
> [Er79d] Erdős, P., *Some unconventional problems in number theory*. Acta Math. Acad. Sci.
> Hungar. 33 (1979), 71–80.

```lean
theorem erdos_457.variants.upper : ∃ error : ℕ → ℝ,
    error =o[Filter.atTop] (fun _ ↦ (1 : ℝ)) ∧ ∀ᶠ n in Filter.atTop,
      (q n (Real.log n) : ℝ) ≤ (1 + error n) * Real.log n ^ 2
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/457.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/457.lean#L103).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/457.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/457.lean)
- [erdosproblems.com/457](https://www.erdosproblems.com/457)
