---
declaration: theorem
origin: cited
lean: Erdos1038.erdos_1038.parts.i, Erdos1038.erdos_1038.parts.ii, Erdos1038.erdos_1038.variants.inf_upperBound, Erdos1038.erdos_1038.variants.inf_lowerBound, Erdos1038.erdos_1038.variants.inf_lowerBound_229_125, Erdos1038.erdos_1038.variants.quadratic_sublevel_formula, Erdos1038.erdos_1038.variants.quadratic_upperBound, Erdos1038.erdos_1038.variants.quadratic_extremizer, Erdos1038.erdos_1038.variants.sup_lowerBound, Erdos1038.erdos_1038.variants.inf_lt_two
statement: formalized
---

# Erdős Problem 1038

> *Reference:*
>  - [erdosproblems.com/1038](https://www.erdosproblems.com/1038)
>  - [Tao25] Tao, Terence. Sublevel Sets of Logarithmic Potentials. Terry Tao’s Blog, Dec. 2025
>   (https://terrytao.wordpress.com/wp-content/uploads/2025/12/erdos-1038-1.pdf)
>  - [EHP58] Erdős, P., Herzog, F., Piranian, G. Metric properties of polynomials.
>   J. Analyse Math. 6 (1958), 125--148.
>  - [Palomar] [PALOMAR-2026-12-05-000054](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000054&version=1),
>   *A Certified Lower Bound of 229/125 = 1.832 for Erdős Problem #1038* (2026).

*Quoted from [FormalConjectures/ErdosProblems/1038.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1038](https://www.erdosproblems.com/1038).

The file states 10 research or textbook statements: 1 open, 4 solved and 5 textbook results.

## `Erdos1038.erdos_1038.parts.i`

Open: stated without proof.

> What is the infimum of `|{x ∈ ℝ : |f x| < 1}|` over all nonconstant monic polynomials `f` such
> that all of its roots are real and contained in `[-1,1]`?

```lean
theorem erdos_1038.parts.i : erdos_1038.parts.i.answer =
    ⨅ f : {f : Polynomial ℝ // f.Monic ∧ f ≠ 1 ∧
    (f.roots.filter fun x => x ∈ Set.Icc (-1 : ℝ) 1).card = f.natDegree},
    volume {x | |f.1.eval x| < 1}
```

Category `research open`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L46).

## `Erdos1038.erdos_1038.parts.ii`

Solved: stated here without proof.

> The supremum of `|{x ∈ ℝ : |f x| < 1}|` over all monic polynomials `f` such that
> all of its roots are real and contained in `[-1,1]` is `2 * 2 ^ (1 / 2)`. This is proved in
> [Tao25].

```lean
theorem erdos_1038.parts.ii : 2 * 2 ^ (1 / 2 : ℝ) =
    ⨆ f : {f : Polynomial ℝ // f.Monic ∧
    (f.roots.filter fun x => x ∈ Set.Icc (-1 : ℝ) 1).card = f.natDegree},
    volume {x | |f.1.eval x| < 1}
```

Category `research solved`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L56).

## `Erdos1038.erdos_1038.variants.inf_upperBound`

Solved: stated here without proof.

> The infimum of `|{x ∈ ℝ : |f x| < 1}|` over all nonconstant monic polynomials `f` such that
> all of its roots are real and contained in `[-1,1]` is `< 1.835`.

```lean
theorem erdos_1038.variants.inf_upperBound : ⨅ f : {f : Polynomial ℝ // f.Monic ∧ f ≠ 1 ∧
    (f.roots.filter fun x => x ∈ Set.Icc (-1 : ℝ) 1).card = f.natDegree},
    volume {x | |f.1.eval x| < 1} < 1.835
```

Category `research solved`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L65).

## `Erdos1038.erdos_1038.variants.inf_lowerBound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000054&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000054&version=1).

> The infimum of `|{x ∈ ℝ : |f x| < 1}|` over all nonconstant monic polynomials `f` such that
> all of its roots are real and contained in `[-1,1]` is `≥ 2 ^ (4 / 3) - 1`. Proved in [Tao25], and
> strengthened to `≥ 229 / 125 = 1.832` in [Palomar].

```lean
theorem erdos_1038.variants.inf_lowerBound : 2 ^ (4 / 3 : ℝ) - 1 ≤
    ⨅ f : {f : Polynomial ℝ // f.Monic ∧ f ≠ 1 ∧
    (f.roots.filter fun x => x ∈ Set.Icc (-1 : ℝ) 1).card = f.natDegree},
    volume {x | |f.1.eval x| < 1}
```

Category `research solved`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L75).

## `Erdos1038.erdos_1038.variants.inf_lowerBound_229_125`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000054&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000054&version=1).

> Quantitative lower bound `229 / 125 = 1.832` for the infimum of `|{x ∈ ℝ : |f x| < 1}|` over
> all admissible monic polynomials `f`, proved and formally verified in [Palomar].

```lean
theorem erdos_1038.variants.inf_lowerBound_229_125 : ((229 : ℝ≥0∞) / 125) ≤
    ⨅ f : {f : Polynomial ℝ // f.Monic ∧ f ≠ 1 ∧
    (f.roots.filter fun x => x ∈ Set.Icc (-1 : ℝ) 1).card = f.natDegree},
    volume {x | |f.1.eval x| < 1}
```

Category `research solved`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L85).

## `Erdos1038.erdos_1038.variants.quadratic_sublevel_formula`

Textbook result, proved here.

> For a monic quadratic with roots at distance at most two, the sublevel measure
> is $2\sqrt{1+d^2}$, where $2|d|$ is the distance between the roots. This gives
> the degree-two case of the sublevel-set problem in [Tao25].

```lean
theorem erdos_1038.variants.quadratic_sublevel_formula (m d : ℝ) (hd : |d| ≤ 1) :
    volume {x : ℝ | |(x - m) ^ 2 - d ^ 2| < 1} =
      ENNReal.ofReal (2 * Real.sqrt (1 + d ^ 2))
```

Category `textbook`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L96).

## `Erdos1038.erdos_1038.variants.quadratic_upperBound`

Textbook result, proved here.

> The degree-two case of the supremum bound in [Tao25]: if $a,b\in[-1,1]$,
> the sublevel set of $(x-a)(x-b)$ has measure at most $2\sqrt{2}$.

```lean
theorem erdos_1038.variants.quadratic_upperBound (a b : ℝ) (ha : |a| ≤ 1) (hb : |b| ≤ 1) :
    volume {x : ℝ | |(x-a)*(x-b)| < 1} ≤ ENNReal.ofReal (2 * Real.sqrt 2)
```

Category `textbook`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L132).

## `Erdos1038.erdos_1038.variants.quadratic_extremizer`

Textbook result, proved here.

> The admissible quadratic $x^2-1$, with roots $-1$ and $1$, attains the supremum
> value $2\sqrt{2}$ in [Tao25].

```lean
theorem erdos_1038.variants.quadratic_extremizer :
    volume {x : ℝ | |x ^ 2 - 1| < 1} = ENNReal.ofReal (2 * Real.sqrt 2)
```

Category `textbook`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L150).

## `Erdos1038.erdos_1038.variants.sup_lowerBound`

Textbook result, proved here.

> The lower half of `erdos_1038.parts.ii`: the supremum is at least $2\sqrt{2}$, because the
> admissible polynomial $x^2-1$ has sublevel measure exactly $2\sqrt{2}$. The matching upper bound
> is proved in [Tao25].

```lean
theorem erdos_1038.variants.sup_lowerBound : 2 * 2 ^ (1 / 2 : ℝ) ≤
    ⨆ f : {f : Polynomial ℝ // f.Monic ∧
    (f.roots.filter fun x => x ∈ Set.Icc (-1 : ℝ) 1).card = f.natDegree},
    volume {x | |f.1.eval x| < 1}
```

Category `textbook`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 160](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L160).

## `Erdos1038.erdos_1038.variants.inf_lt_two`

Textbook result, proved here.

> The infimum in `erdos_1038.parts.i` is strictly less than $2$, as observed in [EHP58]:
> for $f(x)=(x+1)(x-1)^3$ the sublevel set $\{x : |f(x)| < 1\}$ is contained in
> $(-1.108,-0.835)\cup(0,1.718)$, whose total length is $1.991$.

```lean
theorem erdos_1038.variants.inf_lt_two : ⨅ f : {f : Polynomial ℝ // f.Monic ∧ f ≠ 1 ∧
    (f.roots.filter fun x => x ∈ Set.Icc (-1 : ℝ) 1).card = f.natDegree},
    volume {x | |f.1.eval x| < 1} < 2
```

Category `textbook`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/1038.lean, line 178](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean#L178).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1038.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1038.lean)
- [erdosproblems.com/1038](https://www.erdosproblems.com/1038)
