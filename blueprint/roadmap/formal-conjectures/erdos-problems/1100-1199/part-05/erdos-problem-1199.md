---
declaration: theorem
origin: cited
lean: Erdos1199.erdos_1199, Erdos1199.erdos_1199.variants.three
statement: formalized
---

# Erdős Problem 1199

> *References:*
> - [erdosproblems.com/1199](https://www.erdosproblems.com/1199)
> - [Hi79] Hindman, Neil, Partitions and sums of integers with repetition.
>   J. Combin. Theory Ser. A (1979), 19--32.
> - [HLSXXZ26] Huang, W., Lian, Z., Shao, S., Xiao, R., Xu, L., and Zhang, S., *An affirmative
>   answer to Owings's sumset question*. arXiv:2607.17333 (2026).
> - [Ow74] J. Owings, E2494. Amer. Math. Monthly (1974), 902.

*Quoted from [FormalConjectures/ErdosProblems/1199.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1199.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1199](https://www.erdosproblems.com/1199).

The file states 2 research or textbook statements: 2 solved. It also has 1 test statement, counted here but not shown.

## `Erdos1199.erdos_1199`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000064&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000064&version=1).

> Is it true that in any 2-colouring of $\mathbb{N}$ there exists an infinite set $A$
> such that all elements of $A+A$ are the same colour?
>
> A conjecture of Owings [Ow74]. The answer is yes, proved by Huang, Lian, Shao, Xiao, Xu,
> and Zhang [HLSXXZ26].

```lean
theorem erdos_1199 :
    ∀ (color : ℕ → Fin 2), ∃ (A : Set ℕ),
    A.Infinite ∧ ∀ n ∈ (A+A), ∀ m ∈ (A+A), color n = color m
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1199.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1199.lean#L47).

## `Erdos1199.erdos_1199.variants.three`

Solved: stated here; a Lean proof is at [https://github.com/HowieHwong/lean-erdos-proofs/blob/b8b641ba2d00dc4d1fe205a078a4159372672459/Erdos/P1199.lean#L85](https://github.com/HowieHwong/lean-erdos-proofs/blob/b8b641ba2d00dc4d1fe205a078a4159372672459/Erdos/P1199.lean#L85).

> Hindman [Hi79] has shown that this is false for 3-colourings.

```lean
theorem erdos_1199.variants.three :
    ∃ (color : ℕ → Fin 3), ∀ (A : Set ℕ),
    A.Infinite → ∃ n ∈ (A+A), ∃ m ∈ (A+A), color n ≠ color m
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1199.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1199.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1199.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1199.lean)
- [erdosproblems.com/1199](https://www.erdosproblems.com/1199)
