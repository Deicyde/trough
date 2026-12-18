---
declaration: theorem
origin: cited
lean: Green78.green_78, Green78.green_78.variants.jing_tran, Green78.green_78.variants.strong_breuillard_green
statement: formalized
---

# Ben Green's Open Problem 78

> *References:*
> - [Gr24] [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.78)
> - [JT20] Jing, Y. and Tran, C.-M., *Minimal and nearly minimal measure expansions in connected
>   unimodular groups*. [arXiv:2006.01824](https://arxiv.org/abs/2006.01824)
> - [JTZ23] Jing, Y., Tran, C.-M. and Zhang, R., *Measure doubling of small sets in
>   $SO(3,\mathbb{R})$*. [arXiv:2304.09619](https://arxiv.org/abs/2304.09619)

*Quoted from [FormalConjectures/GreensOpenProblems/78.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/78.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Green78.green_78`

Solved: stated here without proof.

> Let $\varepsilon > 0$. Suppose $A \subset SO(3)$ is open and has sufficiently small (in terms of
> $\varepsilon$) normalised Haar measure. Is $\mu(A \cdot A) \geqslant (4 - \varepsilon)\mu(A)$?
>
> Reading: $\mu$ is any probability measure on $SO(3)$ invariant under left multiplication. Since
> $SO(3)$ is compact, this is the normalised Haar measure, and it is unique. "Sufficiently small"
> is $\mu(A) < \delta$ with $\delta$ depending only on $\varepsilon$. The answer is yes
> [JTZ23, Theorem 1.1].
>
> The Borel $\sigma$-algebra of `SO3` is taken as an instance argument (`MeasurableSpace` with
> `BorelSpace`), since Mathlib has no measurable space instance for this subtype.

```lean
theorem green_78 [MeasurableSpace SO3] [BorelSpace SO3] (μ : Measure SO3)
    [IsProbabilityMeasure μ] [μ.IsMulLeftInvariant] :
    ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ A : Set SO3, IsOpen A → μ.real A < δ →
      (4 - ε) * μ.real A ≤ μ.real (A * A)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md), [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/GreensOpenProblems/78.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/78.lean#L54).

## `Green78.green_78.variants.jing_tran`

Solved: stated here without proof.

> **Jing--Tran.** [JT20, Theorem 1.3] states that there is a constant $\eta \ge 10^{-12}$ such that
> for every $d > 0$ there is $C > 0$ depending only on $d$ such that if $G$ is a connected compact
> simple Lie group of dimension at most $d$ and $A \subset G$ is compact with $0 < \mu_G(A) < C$,
> then $\mu_G(A^2) > (2 + \eta)\mu_G(A)$. We state the case $G = SO(3)$ (connected, compact,
> simple, of dimension $3$). For open sets it is superseded by `green_78`.

```lean
theorem green_78.variants.jing_tran [MeasurableSpace SO3] [BorelSpace SO3] (μ : Measure SO3)
    [IsProbabilityMeasure μ] [μ.IsMulLeftInvariant] :
    ∃ η : ℝ, 10 ^ (-12 : ℤ) ≤ η ∧ ∃ C : ℝ, 0 < C ∧ ∀ A : Set SO3, IsCompact A →
      0 < μ.real A → μ.real A < C → (2 + η) * μ.real A < μ.real (A * A)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md), [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/GreensOpenProblems/78.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/78.lean#L68).

## `Green78.green_78.variants.strong_breuillard_green`

Open: stated without proof.

> **Strong Breuillard--Green conjecture** [JTZ23, Conjecture 1.3]: if $A \subset SO(3)$ is open
> then $\mu(A^2) \ge \min\{1, 4\mu(A)(1 - \mu(A))\}$. The conjecture in [JTZ23] also describes the
> sets for which equality holds; only the inequality is stated here.

```lean
theorem green_78.variants.strong_breuillard_green [MeasurableSpace SO3] [BorelSpace SO3]
    (μ : Measure SO3) [IsProbabilityMeasure μ] [μ.IsMulLeftInvariant] :
    ∀ A : Set SO3, IsOpen A →
      min 1 (4 * μ.real A * (1 - μ.real A)) ≤ μ.real (A * A)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md), [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/GreensOpenProblems/78.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/78.lean#L80).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/78.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/78.lean)
- [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.78)
