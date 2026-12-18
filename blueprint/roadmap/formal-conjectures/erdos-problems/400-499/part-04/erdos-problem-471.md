---
declaration: theorem
origin: cited
lean: Erdos471.erdos_471, Erdos471.erdos_471.variants.ulam_seed
statement: formalized
---

# Erdős Problem 471

> *References:*
> - [erdosproblems.com/471](https://www.erdosproblems.com/471)
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial
>   number theory*. Monographies de L'Enseignement Mathematique (1980), p. 94.

*Quoted from [FormalConjectures/ErdosProblems/471.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/471.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/471](https://www.erdosproblems.com/471).

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 1 test statement, counted here but not shown.

## `Erdos471.erdos_471`

Solved: stated here without proof.

> Given a finite set of primes $Q=Q_0$, define a sequence of sets $Q_i$ by letting
> $Q_{i+1}$ be $Q_i$ together with all primes formed by adding three distinct elements of
> $Q_i$. Is there some initial choice of $Q$ such that the $Q_i$ become arbitrarily large?
>
> Mrazović and Kovač, and independently Alon, observed that the answer follows from
> Vinogradov's theorem that every sufficiently large odd integer is a sum of three distinct
> primes. One can start with all primes up to a sufficiently large threshold.

```lean
theorem erdos_471 : ∃ Q : Finset ℕ, (∀ p ∈ Q, Nat.Prime p) ∧
      ∀ B : ℕ, ∃ i : ℕ, B < (stage Q i).card
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/471.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/471.lean#L54).

## `Erdos471.erdos_471.variants.ulam_seed`

Open: stated without proof.

> In particular, what about $Q=\{3,5,7,11\}$?

```lean
theorem erdos_471.variants.ulam_seed : ∀ B : ℕ, ∃ i : ℕ, B < (stage {3, 5, 7, 11} i).card
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/471.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/471.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/471.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/471.lean)
- [erdosproblems.com/471](https://www.erdosproblems.com/471)
