---
declaration: theorem
origin: cited
lean: Arxiv.«2312.00464».dittert_conjecture
statement: formalized
---

# Dittert conjecture

> *References:*
> - [Divya, K. U. and Somasundaram, K., *Lih Wang and Dittert Conjectures on Permanents*]
>   (https://arxiv.org/abs/2312.00464)
> - [Wikipedia: Dittert conjecture](https://en.wikipedia.org/wiki/Dittert_conjecture)

*Quoted from [FormalConjectures/Arxiv/2312.00464/DittertConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2312.00464/DittertConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `Arxiv.«2312.00464».dittert_conjecture`

Open: stated without proof.

> **Dittert conjecture.** For every positive $n$, $J_n$ belongs to $K_n$ and is the unique
> maximizer of $\varphi$ on $K_n$. The conjecture is known for $n = 2$, $n = 3$, and $n = 4$.

```lean
theorem dittert_conjecture (n : ℕ) (hn : 1 ≤ n) :
    MemKn (J n) ∧
      ∀ A : Matrix (Fin n) (Fin n) ℝ, MemKn A →
        phi A ≤ phi (J n) ∧ (phi A = phi (J n) ↔ A = J n)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/2312.00464/DittertConjecture.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2312.00464/DittertConjecture.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2312.00464/DittertConjecture.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2312.00464/DittertConjecture.lean)
- [https://arxiv.org/abs/2312.00464](https://arxiv.org/abs/2312.00464)
