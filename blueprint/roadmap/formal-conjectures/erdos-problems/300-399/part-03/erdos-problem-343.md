---
declaration: theorem
origin: cited
lean: Erdos343.erdos_343, Erdos343.erdos_343.variants.szemeredi_vu, Erdos343.isSubcomplete_of_infinite_occurrences
statement: formalized
---

# Erdős Problem 343

> *References:*
> - [erdosproblems.com/343](https://www.erdosproblems.com/343)
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial number
>   theory*. Monographies de L'Enseignement Mathematique (1980).
> - [Fo66] Folkman, J., *On the representation of integers as sums of distinct terms from a
>   fixed sequence*. Canadian J. Math. 18 (1966), 643-655.
> - [SzVu06] Szemerédi, E. and Vu, V., *Long arithmetic progressions in sumsets: thresholds and
>   bounds*. J. Amer. Math. Soc. 19 (2006), 119-169.

*Quoted from [FormalConjectures/ErdosProblems/343.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/343.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/343](https://www.erdosproblems.com/343).

The file states 3 research or textbook statements: 2 solved and 1 textbook result. It also has 4 test statements, counted here but not shown.

## `Erdos343.erdos_343`

Solved: stated here without proof.

> If $A\subseteq \mathbb{N}$ is a multiset of integers such that
>
> $$\lvert A\cap \{1,\ldots,N\}\rvert\gg N$$
>
> for all $N$ then must $A$ be subcomplete? That is, must
>
> $$P(A) = \left\{\sum_{n\in B}n : B\subseteq A\textrm{ finite }\right\}$$
>
> contain an infinite arithmetic progression?
>
> A problem of Folkman. The original question was answered by Szemerédi and Vu [SzVu06]
> (who proved that the answer is yes).
>
> The multiset is represented by a sequence of positive integers. The implicit constant may
> depend on the sequence, and the bound is required for every $N\geq 1$.

```lean
theorem erdos_343 : ∀ A : ℕ → ℕ, (∀ i, 0 < A i) →
      (∃ c : ℝ, 0 < c ∧ ∀ N : ℕ, 1 ≤ N → CountAtLeast A c N) →
      IsSubcomplete A
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/343.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/343.lean#L62).

## `Erdos343.erdos_343.variants.szemeredi_vu`

Solved: stated here without proof.

> There is a constant $C>0$ such that every infinite nondecreasing sequence of positive
> integers with at least $CN$ terms in $\{1,\ldots,N\}$ for all sufficiently large $N$ is
> subcomplete [SzVu06, Theorem 6.3].

```lean
theorem erdos_343.variants.szemeredi_vu :
    ∃ C : ℝ, 0 < C ∧ ∀ A : ℕ → ℕ, (∀ i, 0 < A i) → Monotone A →
      (∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → CountAtLeast A C N) →
      IsSubcomplete A
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/343.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/343.lean#L71).

## `Erdos343.isSubcomplete_of_infinite_occurrences`

Textbook result, proved here.

> If a positive value occurs infinitely often, its multiples form an infinite arithmetic
> progression of finite subsequence sums.

```lean
theorem isSubcomplete_of_infinite_occurrences (A : ℕ → ℕ) (v : ℕ) (hv : 0 < v)
    (hinf : {i | A i = v}.Infinite) : IsSubcomplete A
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/343.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/343.lean#L80).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/343.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/343.lean)
- [erdosproblems.com/343](https://www.erdosproblems.com/343)
