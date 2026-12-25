---
declaration: theorem
origin: cited
lean: Erdos989.erdos_989, Erdos989.erdos_989.variants.lower, Erdos989.erdos_989.variants.upper
statement: formalized
---

# Erdős Problem 989

> *References:*
> - [erdosproblems.com/989](https://www.erdosproblems.com/989)
> - [Be87] Beck, J., *Irregularities of distribution. I*. Acta Math. (1987), 1-49.
> - [Er64b] Erdős, P., *Problems and results on diophantine approximations*. Compositio Math.
>   (1964), 52-65.
> - [Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000280)

*Quoted from [FormalConjectures/ErdosProblems/989.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/989.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/989](https://www.erdosproblems.com/989).

The file states 3 research or textbook statements: 3 solved.

## `Erdos989.erdos_989`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000280](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000280).

> If $A=\{z_1,z_2,\ldots \}\subset \mathbb{R}^2$ is an infinite sequence then let
>
> $$f(r)=\max_C \left\lvert \lvert A\cap C\rvert-\pi r^2\right\rvert,$$
>
> where the maximum is taken over all circles $C$ of radius $r$. Is $f(r)$ unbounded for every $A$?
>
> This is true, and follows from the lower bound of Beck [Be87], see
> `erdos_989.variants.lower`.
>
> We take $A$ to be an infinite set with finitely many points in every disc; otherwise some disc
> contains infinitely many points of $A$. The statement says that for every $M$ some disc has
> discrepancy larger than $M$.

```lean
theorem erdos_989 :
    ∀ A : Set ℝ², IsInfiniteDiscrete A → ∀ M : ℝ, ∃ r > 0, ∃ x, M < discrepancy A x r
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/989.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/989.lean#L67).

## `Erdos989.erdos_989.variants.lower`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000280](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000280).

> Beck [Be87, Theorem 2A] proved that there is a constant $c>0$ such that, for every infinite
> discrete set $A\subset\mathbb{R}^2$ and every $r\geq 1$, there is a disc of radius at most $r$
> with discrepancy greater than $c r^{1/2}$.

```lean
theorem erdos_989.variants.lower :
    ∃ c > (0 : ℝ), ∀ A : Set ℝ², IsInfiniteDiscrete A → ∀ r ≥ (1 : ℝ),
      ∃ ρ ∈ Set.Ioc 0 r, ∃ x, c * √r < discrepancy A x ρ
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/989.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/989.lean#L78).

## `Erdos989.erdos_989.variants.upper`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000280](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000280).

> Beck [Be87] showed that the lower bound `erdos_989.variants.lower` is nearly best possible: there
> is a constant $C$ such that, for every large $r$, there is an infinite discrete set
> $A\subset\mathbb{R}^2$ such that every disc of radius at most $r$ has discrepancy less than
> $C (r\log r)^{1/2}$.

```lean
theorem erdos_989.variants.upper :
    ∃ C : ℝ, ∀ᶠ r : ℝ in atTop, ∃ A : Set ℝ², IsInfiniteDiscrete A ∧
      ∀ ρ ∈ Set.Ioc 0 r, ∀ x, discrepancy A x ρ < C * √(r * log r)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/989.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/989.lean#L91).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/989.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/989.lean)
- [erdosproblems.com/989](https://www.erdosproblems.com/989)
