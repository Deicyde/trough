---
declaration: theorem
origin: cited
lean: Arxiv.«2611.26641».kuzmin_conjecture
statement: formalized
---

# The Nagata-Higman index and Kuzmin's conjecture

> By the Nagata-Higman theorem, an associative algebra without unit over a field of characteristic
> zero in which $x^n = 0$ for every $x$ is nilpotent. The Nagata-Higman index $d(n)$ is the least
> $m$ such that every such algebra satisfies $x_1 x_2 \cdots x_m = 0$. Razmyslov proved $d(n) \le n^2$
> in 1974, and Kuzmin proved $d(n) \ge n (n + 1) / 2$. Kuzmin's conjecture (1975) is that
> $d(n) = n (n + 1) / 2$. The paper improves the upper bound to $n^2 - 2$ for $n \ge 3$.
>
> An algebra without unit is modelled as a non-unital subalgebra of a unital algebra, which loses
> no generality because every such algebra embeds in its unitalization.
>
> *Reference:* [arxiv/2611.26641](https://arxiv.org/abs/2611.26641)
> **Improving Razmyslov's (1974) bound: the Nagata-Higman index is at most $n^2 - 2$ for $n \ge 3$**
> by *Dave Goel*

*Quoted from [FormalConjectures/Arxiv/2611.26641/NagataHigman.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.26641/NagataHigman.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2611.26641».kuzmin_conjecture`

Open: stated without proof.

> **Kuzmin's conjecture.** The Nagata-Higman index $d(n)$ equals $n (n + 1) / 2$: this is the
> least $m$ such that every non-unital algebra over a field of characteristic zero with $x^n = 0$
> for all $x$ has every product of $m$ elements equal to zero. The lower bound is due to Kuzmin, the
> upper bound is open.

```lean
theorem kuzmin_conjecture (n : ℕ) (hn : 1 ≤ n) :
    IsLeast {m : ℕ | ∀ (K : Type) [Field K] [CharZero K] (A : Type) [Ring A] [Algebra K A]
        (S : NonUnitalSubalgebra K A), (∀ x ∈ S, x ^ n = 0) →
        ∀ f : Fin m → A, (∀ i, f i ∈ S) → (List.ofFn f).prod = 0}
      (n * (n + 1) / 2)
```

Category `research open`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Arxiv/2611.26641/NagataHigman.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.26641/NagataHigman.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.26641/NagataHigman.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.26641/NagataHigman.lean)
- [arxiv/2611.26641](https://arxiv.org/abs/2611.26641)
