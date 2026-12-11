---
declaration: theorem
origin: cited
lean: Erdos156.erdos_156, Erdos156.erdos_156.variants.greedy_lower_bound, Erdos156.erdos_156.variants.ruzsa_upper_bound
statement: formalized
---

# Erdős Problem 156

> *References:*
> - [erdosproblems.com/156](https://www.erdosproblems.com/156)
> - [ESS94] Erdős, P. and Sárközy, A. and Sós, T., On Sum Sets of Sidon Sets, I. Journal of Number
>   Theory (1994), 329-347.
> - [Ru98b] Ruzsa, Imre Z., A small maximal Sidon set. Ramanujan J. (1998), 55-58.

*Quoted from [FormalConjectures/ErdosProblems/156.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/156.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/156](https://www.erdosproblems.com/156).

The file states 3 research or textbook statements: 3 solved. It also has 1 test statement, counted here but not shown.

## `Erdos156.erdos_156`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000019&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000019&version=1).

> Does there exist a maximal Sidon set $A\subset \{1,\ldots,N\}$ of size $O(N^{1/3})$?
>
> A question of Erdős, Sárközy, and Sós [ESS94], answered affirmatively by Howe, Huffman, Kohlmeyer,
> and Kruer ([Theorem 1.1](https://hexagonmath.org/pdf/2611.00767v1#page=1)), who established an
> $O(N^{1/3})$ bound for inclusion-maximal Sidon subsets of $\{1,\ldots,N\}$.

```lean
theorem erdos_156 :
    (fun N ↦ (minMaximalSidonSet N : ℝ)) =O[atTop] (fun N ↦ (N : ℝ) ^ (1 / 3 : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/156.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/156.lean#L53).

## `Erdos156.erdos_156.variants.greedy_lower_bound`

Solved: stated here without proof.

> It is easy to prove that the greedy construction of a maximal Sidon set in $\{1,\ldots,N\}$ has size
> $\gg N^{1/3}$.

```lean
theorem erdos_156.variants.greedy_lower_bound :
    (fun N ↦ ((Finset.greedySidonBelow N).card : ℝ)) ≫ (fun N ↦ (N : ℝ) ^ (1 / 3 : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/156.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/156.lean#L68).

## `Erdos156.erdos_156.variants.ruzsa_upper_bound`

Solved: stated here without proof.

> Ruzsa [Ru98b] constructed a maximal Sidon set of size $\ll (N\log N)^{1/3}$.

```lean
theorem erdos_156.variants.ruzsa_upper_bound :
    (fun N ↦ (minMaximalSidonSet N : ℝ)) ≪
      (fun N ↦ ((N : ℝ) * Real.log N) ^ (1 / 3 : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/156.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/156.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/156.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/156.lean)
- [erdosproblems.com/156](https://www.erdosproblems.com/156)
