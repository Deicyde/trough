---
declaration: theorem
origin: cited
lean: Erdos1143.erdos_1143, Erdos1143.erdos_1143.variants.lower, Erdos1143.erdos_1143.variants.short, Erdos1143.erdos_1143.variants.ruzsa
statement: formalized
---

# Erdős Problem 1143

> *References:*
> - [erdosproblems.com/1143](https://www.erdosproblems.com/1143)
> - [Va99] Various, *Some of Paul's favorite problems*. Booklet for the conference “Paul Erdős
>   and his mathematics”, Budapest, 1999, §1.8.
>   [PDF](https://web.math.pmf.unizg.hr/~vjekovac/EP/Some_of_Pauls_favorite_problems.pdf)
> - [Er78] Erdős, P., *Problems and results in combinatorial analysis and combinatorial number
>   theory*. Congressus Numerantium XXI (1978), 29–40, §6.
>   [PDF, Theorem 1](https://www.renyi.hu/~p_erdos/1978-36.pdf#page=8)
> - [Ru95] Ruzsa, I. Z., *Few multiples of many primes*. Studia Sci. Math. Hungar. 30 (1995),
>   123–125. [PDF, theorem on p. 123](https://real-j.mtak.hu/5473/1/StudScientMath_30.pdf#page=125)
> - [GrTa08] Green, B. and Tao, T., *The primes contain arbitrarily long arithmetic
>   progressions*. Ann. of Math. 167 (2008), 481–547. [Preprint](https://arxiv.org/abs/math/0404188)
> - [Pl26] Plasma AI, [The prime-multiple block extremum between two and
>   three](https://erdosproblems.ai/wiki/theory/number_theory/L37_prime_multiple_block_extremum).

*Quoted from [FormalConjectures/ErdosProblems/1143.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1143.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1143](https://www.erdosproblems.com/1143).

The file states 4 research or textbook statements: 1 open and 3 solved.

## `Erdos1143.erdos_1143`

Open: stated without proof.

> Let $p_1\lt \cdots\lt p_u$ be primes and let $k\geq 1$. Let $F_k(p_1,\ldots,p_u)$ be such that every
> interval of $k$ positive integers contains at least $F_k(p_1,\ldots,p_u)$ multiples of at least
> one of the $p_i$.
>
> Estimate $F_k(p_1,\ldots,p_u)$, particularly in the range $k=\alpha p_u$ for constant $\alpha>2$.
> Here the remaining range $\alpha\geq 3$ asks for the order of magnitude of the minimum over all
> sets of $u$ primes, with the interval length rounded down to an integer.

```lean
theorem erdos_1143 (α : ℝ) (hα : 3 ≤ α) :
    (fun u ↦ (extremal α u : ℝ)) =Θ[atTop] erdos_1143.answer α
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1143.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1143.lean#L71).

## `Erdos1143.erdos_1143.variants.lower`

Proved here.

> The interval count is at least $2\sqrt{|P|}$ when its length is at least twice the
> largest modulus. This argument also applies to distinct positive moduli that are composite.

```lean
theorem erdos_1143.variants.lower (P : Finset ℕ) (k M : ℕ)
    (hP : ∀ p ∈ P, 0 < p ∧ p ≤ M) (hk : 2 * M ≤ k) : 4 * P.card ≤ (F P k) ^ 2
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1143.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1143.lean#L78).

## `Erdos1143.erdos_1143.variants.short`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000002](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000002).

> For $2\leq\alpha<3$, the minimum over all sets of $u$ primes is $\lceil 2\sqrt{u}\rceil$.
> Erdős and Selfridge proved the square case in [Er78, Theorem 1]. The same construction uses a
> rectangular array of primes for general $u$ [Pl26]. The array can also be obtained from an
> arithmetic progression of primes [GrTa08].

```lean
theorem erdos_1143.variants.short (α : ℝ) (hα : 2 ≤ α) (hα' : α < 3)
    (u : ℕ) (hu : 0 < u) : extremal α u = ⌈2 * Real.sqrt u⌉₊
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1143.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1143.lean#L130).

## `Erdos1143.erdos_1143.variants.ruzsa`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000002](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000002).

> Ruzsa [Ru95] gives an upper bound of order $(u\log u)^{1-1/r}$ for the minimum over all sets
> of `u` primes at any fixed integer ratio $r\ge 3$. This bound is $o(u)$, which answers Erdős's
> question about sparse blocks of arbitrarily large fixed ratio [Er78, p. 36].

```lean
theorem erdos_1143.variants.ruzsa (r : ℕ) (hr : 3 ≤ r) :
    (fun u ↦ (extremal r u : ℝ)) =O[atTop]
      fun u ↦ ((u : ℝ) * Real.log u) ^ (1 - (r : ℝ)⁻¹)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1143.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1143.lean#L141).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1143.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1143.lean)
- [erdosproblems.com/1143](https://www.erdosproblems.com/1143)
