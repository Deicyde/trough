---
declaration: theorem
origin: cited
lean: PowerfulNumbersDensity.asymptotic_erdos_szekeres, PowerfulNumbersDensity.asymptotic_bateman_grosswald, PowerfulNumbersDensity.error_term_improvement
statement: formalized
---

# Asymptotic density of powerful numbers

> Let $Q(x)$ denote the number of powerful integers up to $x$. Erdős and Szekeres [ES35] proved
>
> $$Q(x) = \frac{\zeta(3/2)}{\zeta(3)} x^{1/2} + O(x^{1/3}),$$
>
> and Bateman and Grosswald [BG58] sharpened this to
>
> $$Q(x) = \frac{\zeta(3/2)}{\zeta(3)} x^{1/2} + \frac{\zeta(2/3)}{\zeta(2)} x^{1/3} + O(x^{1/6}).$$
>
> Assuming the Riemann Hypothesis, H. Q. Liu improved the exponent $1/6$ to $121/860 + \varepsilon$
> [SA26, §1]. The Riemann Hypothesis is now proved [Al26], which makes this improvement
> unconditional.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Powerful_number)
> - [ES35] Erdős, P. and Szekeres, G., *Über die Anzahl der Abelschen Gruppen gegebener Ordnung
>   und über ein verwandtes zahlentheoretisches Problem*, Acta Sci. Math. (Szeged) 7 (1935), 95–102.
> - [BG58] Bateman, P. T. and Grosswald, E., *On a theorem of Erdős and Szekeres*,
>   Illinois J. Math. 2 (1958), 88–98.
> - [SA26] Sankaranarayanan, A. and Akhilesh, P., *On the counting function of square-full numbers*,
>   [arXiv:2609.02327](https://arxiv.org/abs/2609.02327) (2026).
> - [Al26] Alpöge, L., [Note on the Riemann Hypothesis](https://alpo.ge/remark.pdf) (2026).

*Quoted from [FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved.

## `PowerfulNumbersDensity.asymptotic_erdos_szekeres`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000054](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000054).

> Erdős and Szekeres [ES35] proved that the number of powerful integers up to $x$ satisfies
>
> $$Q(x) = \frac{\zeta(3/2)}{\zeta(3)} x^{1/2} + O(x^{1/3}).$$
>
> In particular $Q(x) \sim \frac{\zeta(3/2)}{\zeta(3)} \sqrt{x}$.

```lean
theorem asymptotic_erdos_szekeres :
    (fun x : ℝ => (Q x : ℝ) - A * x ^ ((1 : ℝ) / 2)) =O[atTop]
      fun x => x ^ ((1 : ℝ) / 3)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean#L65).

## `PowerfulNumbersDensity.asymptotic_bateman_grosswald`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000054](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000054).

> Bateman and Grosswald [BG58] proved the sharper asymptotic
>
> $$Q(x) = \frac{\zeta(3/2)}{\zeta(3)} x^{1/2} + \frac{\zeta(2/3)}{\zeta(2)} x^{1/3} + O(x^{1/6}).$$

```lean
theorem asymptotic_bateman_grosswald :
    (fun x : ℝ => (Q x : ℝ) - A * x ^ ((1 : ℝ) / 2) - B * x ^ ((1 : ℝ) / 3)) =O[atTop]
      fun x => x ^ ((1 : ℝ) / 6)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean#L76).

## `PowerfulNumbersDensity.error_term_improvement`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-06-000032&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-06-000032&version=1).

> Can the exponent $1/6$ in the error term of the Bateman–Grosswald asymptotic be improved
> unconditionally? That is, is there $\delta > 0$ such that
>
> $$Q(x) = \frac{\zeta(3/2)}{\zeta(3)} x^{1/2} + \frac{\zeta(2/3)}{\zeta(2)} x^{1/3} +
> O(x^{1/6 - \delta})?$$
>
> The answer is yes. Liu proved the exponent $121/860 + \varepsilon$ assuming the Riemann
> Hypothesis [SA26, §1], and the Riemann Hypothesis is proved [Al26].

```lean
theorem error_term_improvement :
    ∃ δ > (0 : ℝ),
      (fun x : ℝ => (Q x : ℝ) - A * x ^ ((1 : ℝ) / 2) - B * x ^ ((1 : ℝ) / 3)) =O[atTop]
        fun x => x ^ ((1 : ℝ) / 6 - δ)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean#L91).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PowerfulNumbersDensity.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Powerful_number)
