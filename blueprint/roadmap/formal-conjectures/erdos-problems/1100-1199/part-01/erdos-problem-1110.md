---
declaration: theorem
origin: cited
lean: Erdos1110.erdos_1110
statement: formalized
---

# Erdős Problem 1110

> *References:*
> - [erdosproblems.com/1110](https://www.erdosproblems.com/1110)
> - [Ap26] Apiros3, *Erdős Problem 1110* (2026). Lean formalisation,
>   [github.com/Apiros3/erdos1110](https://github.com/Apiros3/erdos1110/tree/6d66854a3d940490c25a802b9aed54fe896ec8ec).
> - [YuCh22] Yu, Wang-Xing and Chen, Yong-Gao, *On a conjecture of Erdős and Lewin*. J. Number
>   Theory 238 (2022), 763--778.

*Quoted from [FormalConjectures/ErdosProblems/1110.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1110.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1110](https://www.erdosproblems.com/1110).

The file states 1 research or textbook statement: 1 solved.

## `Erdos1110.erdos_1110`

Solved: stated here without proof.

> Let $p>q\geq 2$ be two coprime integers. We call $n$ representable if it is the sum of
> integers of the form $p^kq^l$, none of which divide each other.
>
> If $\{p,q\}\neq \{2,3\}$ then what can be said about the density of non-representable
> numbers? Are there infinitely many coprime non-representable numbers, that is, an infinite
> family of pairwise coprime non-representable integers?
>
> We state the second question. The answer is yes. Yu and Chen [YuCh22] proved it for all pairs
> except $(p, q) = (5, 2)$, $(9, 2)$ and $(5, 3)$. For these three pairs, take $c = 3$, $5$ and $2$
> respectively. Then $p^a + c q^M$ is non-representable for all $a, M \geq 1$ with $p^a < q^M$ and
> $c q^M < (p - 1) p^a$, and infinitely many of these numbers are pairwise coprime [Ap26].
> [Ap26] is a Lean formalisation from 2026 without a published paper.

```lean
theorem erdos_1110 :
    ∀ (p q : ℕ), q < p → 2 ≤ q →
      Nat.Coprime p q → ¬(p = 3 ∧ q = 2) →
      ∃ A : Set ℕ, A.Infinite ∧ A.Pairwise Nat.Coprime ∧
        ∀ n ∈ A, ¬Representable p q n
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1110.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1110.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1110.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1110.lean)
- [erdosproblems.com/1110](https://www.erdosproblems.com/1110)
