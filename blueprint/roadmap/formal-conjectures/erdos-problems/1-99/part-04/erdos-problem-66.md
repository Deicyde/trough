---
declaration: theorem
origin: cited
lean: Erdos66.erdos_66, Erdos66.erdos_66.variants.limit_one
statement: formalized
---

# Erdős Problem 66

> *References:*
> - [erdosproblems.com/66](https://www.erdosproblems.com/66)
> - [Er80] Erdős, Paul, *A survey of problems in combinatorial number theory*.
>   Ann. Discrete Math. (1980), 89–115.

*Quoted from [FormalConjectures/ErdosProblems/66.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/66.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/66](https://www.erdosproblems.com/66).

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 1 test statement, counted here but not shown.

## `Erdos66.erdos_66`

Open: stated without proof.

> Is there a set $A \subseteq \mathbb{N}$ such that
>
> $$\lim_{n\to \infty}\frac{1_A\ast 1_A(n)}{\log n}$$
>
> exists and is $\ne 0$?

```lean
theorem erdos_66 : ∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧
    Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/66.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/66.lean#L42).

## `Erdos66.erdos_66.variants.limit_one`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000045](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000045).

> Erdős [Er80] asked whether there is a set $A\subseteq\mathbb{N}$ such that
>
> $$\lim_{n\to\infty}\frac{1_A\ast 1_A(n)}{\log n}=1.$$
>
> The answer is yes. Take $c=1$ in Chengyi Fang's `prescribed_sumRep` and forget the
> additional conditions that $A$ is infinite and contains only positive integers.
> See [the archived proof](https://doi.org/10.5281/zenodo.25121854).

```lean
theorem erdos_66.variants.limit_one :
    ∃ A : Set ℕ, Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 1)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/66.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/66.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/66.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/66.lean)
- [erdosproblems.com/66](https://www.erdosproblems.com/66)
