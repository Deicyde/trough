---
declaration: theorem
origin: cited
lean: Erdos1201.erdos_1201, Erdos1201.erdos_1201.variants.epsilon_half
statement: formalized
---

# Erdős Problem 1201

> *Reference:* [erdosproblems.com/1201](https://www.erdosproblems.com/1201)

*Quoted from [FormalConjectures/ErdosProblems/1201.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1201.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1201](https://www.erdosproblems.com/1201).

The file states 2 research or textbook statements: 2 solved.

## `Erdos1201.erdos_1201`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000012&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000012&version=1).

> Is it true that for every $\epsilon,\eta>0$ there exists a $k$ such that the density of $n$
> for which $P(n(n+1)\cdots(n+k))>n^{1-\epsilon}$ is at least $1-\eta$ (where $P(m)$ is the greatest
> prime divisor of $m$)?

```lean
theorem erdos_1201 :
    ∀ ε > 0, ∀ η > 0, ∃ k : ℕ,
      atTop.liminf (fun x : ℕ ↦
        (((count (· ∈ Erdos1201Set ε k) x : ℝ) / (x : ℝ)) : EReal)) ≥ (1 - η : EReal)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1201.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1201.lean#L48).

## `Erdos1201.erdos_1201.variants.epsilon_half`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000012&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000012&version=1).

> Erdős wrote he could prove this for $\epsilon=1/2$.

```lean
theorem erdos_1201.variants.epsilon_half :
    ∀ η > 0, ∃ k : ℕ,
      atTop.liminf (fun x : ℕ ↦
        (((count (· ∈ Erdos1201Set (1 / 2 : ℝ) k) x : ℝ) / (x : ℝ)) : EReal)) ≥ (1 - η : EReal)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1201.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1201.lean#L60).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1201.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1201.lean)
- [erdosproblems.com/1201](https://www.erdosproblems.com/1201)
