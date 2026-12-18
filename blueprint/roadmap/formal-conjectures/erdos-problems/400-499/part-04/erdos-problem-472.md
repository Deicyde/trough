---
declaration: theorem
origin: cited
lean: Erdos472.erdos_472, Erdos472.erdos_472.variants.inclusive_history, Erdos472.erdos_472.variants.seed_three_five, Erdos472.no_strict_singleton_orbit
statement: formalized
---

# Erdős Problem 472

> *References:*
> - [erdosproblems.com/472](https://www.erdosproblems.com/472)
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial
>   number theory*, Monographies de L'Enseignement Mathématique (1980), p.94.

*Quoted from [FormalConjectures/ErdosProblems/472.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/472.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/472](https://www.erdosproblems.com/472).

The file states 4 research or textbook statements: 3 open and 1 textbook result. It also has 1 test statement, counted here but not shown.

## `Erdos472.erdos_472`

Open: stated without proof.

> Given some initial finite sequence of primes $q_1\lt \cdots\lt q_m$ extend it so that $q_{n+1}$ is the
> smallest prime of the form $q_n+q_i-1$ for $n\geq m$. Is there an initial starting sequence so
> that the resulting sequence is infinite?
>
> A problem of Ulam [ErGr80, p.94]. The book restricts the partner to $1\leq i\lt n$.

```lean
theorem erdos_472 : ∃ m, ∃ q : ℕ → ℕ, InfiniteOrbit false m q
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/472.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/472.lean#L61).

## `Erdos472.erdos_472.variants.inclusive_history`

Open: stated without proof.

> Does the process continue forever if the current term is also an allowed partner,
> so that $1\leq i\leq n$? This is an alternative interpretation of the unspecified index
> range on the website.

```lean
theorem erdos_472.variants.inclusive_history : ∃ m, ∃ q : ℕ → ℕ, InfiniteOrbit true m q
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/472.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/472.lean#L68).

## `Erdos472.erdos_472.variants.seed_three_five`

Open: stated without proof.

> Does the strict-history process starting from $3,5$ continue forever [ErGr80, p.94]?

```lean
theorem erdos_472.variants.seed_three_five : ∃ q : ℕ → ℕ, InfiniteOrbit false 2 q ∧ q 0 = 3 ∧ q 1 = 5
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/472.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/472.lean#L73).

## `Erdos472.no_strict_singleton_orbit`

Textbook result, proved here.

> A singleton seed cannot extend under the strict-history rule.

```lean
theorem no_strict_singleton_orbit (q : ℕ → ℕ) : ¬ InfiniteOrbit false 1 q
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/472.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/472.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/472.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/472.lean)
- [erdosproblems.com/472](https://www.erdosproblems.com/472)
