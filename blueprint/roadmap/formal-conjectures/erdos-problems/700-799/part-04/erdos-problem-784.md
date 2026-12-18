---
declaration: theorem
origin: cited
lean: Erdos784.erdos_784_pos, Erdos784.erdos_784_neg
statement: formalized
---

# Erdős Problem 784

> *Reference:* [erdosproblems.com/784](https://www.erdosproblems.com/784)
>
> Let `C > 0` and let `n` be large. If `A ⊆ {1, …, n}` satisfies `∑_{a ∈ A} 1 / a ≤ C`, is there a
> `c`, possibly depending on `C`, such that the set of `m ≤ n` which are divisible by no element of
> `A` has size at least `n / (log n) ^ c`?
>
> The problem is recorded as solved on erdosproblems.com; this file formalises the statement only.

*Quoted from [FormalConjectures/ErdosProblems/784.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/784.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/784](https://www.erdosproblems.com/784).

The file states 2 research or textbook statements: 2 solved.

## `Erdos784.erdos_784_pos`

Solved: stated here without proof.

> **Erdős Problem 784, positive part.** For `0 < C ≤ 1` there is `c > 0` such that, for all
> sufficiently large `n`, every `A ⊆ {2, …, n}` with `∑_{a ∈ A} 1 / a ≤ C` leaves at least
> `n / (log n) ^ c` values `m ≤ n` undivided by all elements of `A`.
>
> `1` is excluded from `A`: with `1 ∈ A` every `m` is divisible by an element of `A`, so the sifted
> set is empty. The question is asked for `A ⊆ {2, …, n}` and is answered positively exactly for
> `0 < C ≤ 1`; see `erdos_784_neg` for the complementary range.

```lean
theorem erdos_784_pos (C : ℝ) (hC0 : 0 < C) (hC1 : C ≤ 1) :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop, ∀ A : Finset ℕ,
      (∀ a ∈ A, 2 ≤ a ∧ a ≤ n) →
      (∑ a ∈ A, (1 : ℝ) / (a : ℝ)) ≤ C →
      (n : ℝ) / (Real.log (n : ℝ)) ^ c ≤ ((notDivisibleBy n A).card : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/784.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/784.lean#L51).

## `Erdos784.erdos_784_neg`

Solved: stated here without proof.

> **Erdős Problem 784, negative part.** For `C > 1` the answer to the question is no: there is
> no `c > 0` bounding the sifted set from below by `n / (log n) ^ c` for all large `n` and all
> `A ⊆ {2, …, n}` with harmonic sum at most `C`.
>
> Ruzsa showed this by constructing such `A` with a much smaller sifted set; the sharp order is
> `H_C(n) = n ^ (e ^ (1 - C) + o(1))`, refined by Weingartner.

```lean
theorem erdos_784_neg (C : ℝ) (hC : 1 < C) :
    ¬ ∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop, ∀ A : Finset ℕ,
      (∀ a ∈ A, 2 ≤ a ∧ a ≤ n) →
      (∑ a ∈ A, (1 : ℝ) / (a : ℝ)) ≤ C →
      (n : ℝ) / (Real.log (n : ℝ)) ^ c ≤ ((notDivisibleBy n A).card : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/784.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/784.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/784.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/784.lean)
- [erdosproblems.com/784](https://www.erdosproblems.com/784)
