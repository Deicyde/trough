---
declaration: theorem
origin: cited
lean: Erdos332.erdos_332, Erdos332.erdos_332.variants.sufficient_condition
statement: formalized
---

# Erdős Problem 332

> *Reference:* [erdosproblems.com/332](https://www.erdosproblems.com/332)

*Quoted from [FormalConjectures/ErdosProblems/332.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/332.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/332](https://www.erdosproblems.com/332).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos332.erdos_332`

Open: stated without proof.

> Let $A\subseteq \mathbb{N}$ and $D(A)$ be the set of those numbers which occur infinitely often as
> $a_1 - a_2$ with $a_1, a_2\in A$. What conditions on $A$ are sufficient to ensure $D(A)$ has bounded
> gaps?
>
> The sufficient conditions are the unknown `erdos_332.answer`. In order to solve this problem one
> has to provide what the sufficient conditions are, and proof that they imply the desired condition.
> If the condition is a solution to the problem is up to human judgement.

```lean
theorem erdos_332 (A : Set ℕ) : erdos_332.answer A → HasBoundedGaps (D_A A)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/332.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/332.lean#L57).

## `Erdos332.erdos_332.variants.sufficient_condition`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000060&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000060&version=1).

> Sufficient condition variant of Erdős Problem 332: if $A \subseteq \mathbb{N}$ satisfies
> `sufficientCondition` (regular two-progression block approximations satisfying either
> bounded-contact positive hull overlap or a finite circular-gap hull test), then the set $D(A)$
> of numbers occurring infinitely often as $a_1 - a_2$ with $a_1, a_2 \in A$ has bounded gaps.

```lean
theorem erdos_332.variants.sufficient_condition (A : Set ℕ) :
    sufficientCondition A → HasBoundedGaps (D_A A)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/332.lean, line 146](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/332.lean#L146).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/332.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/332.lean)
- [erdosproblems.com/332](https://www.erdosproblems.com/332)
