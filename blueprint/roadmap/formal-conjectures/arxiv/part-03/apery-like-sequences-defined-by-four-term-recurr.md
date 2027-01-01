---
declaration: theorem
origin: cited
lean: Arxiv.«2302.00757».T_supercongruence
statement: formalized
---

# Apéry-like sequences defined by four-term recurrence relations

> *Reference:* [arXiv:2302.00757](https://arxiv.org/abs/2302.00757)
>
> **Apéry-like sequences defined by four-term recurrence relations**
> by *Shaun Cooper*
>
> The integer-valued sequence `T` with $T(0) = 1$ and
>
> $$(n + 1)^3 T(n + 1) = 2(2n + 1)(5n^2 + 5n + 2) T(n) - 8n(7n^2 + 1) T(n - 1) +
> 22n(2n - 1)(n - 1) T(n - 2)$$
>
> is conjectured to satisfy the supercongruence $T(pn) \equiv T(n) \pmod{p^2}$ for $p = 2, 59, 5581$
> (the modulo $p^2$ clause of Conjecture 11.1). The abstract adds that the supercongruence holds for
> no other prime $p < 10^4$.
>
> Cooper also conjectured a Lucas congruence for `T` modulo every prime $p$ (Conjecture 5.1). This
> was proved by Beukers, Tsai and Ye in
> [Lucas congruences using modular forms](https://arxiv.org/abs/2408.16616) (Theorem 1.2), so it is
> not formalized here.

*Quoted from [FormalConjectures/Arxiv/2302.00757/AperyLikeFourTerm.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2302.00757/AperyLikeFourTerm.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2302.00757».T_supercongruence`

Open: stated without proof.

> The supercongruence $T(pn) \equiv T(n) \pmod{p^2}$ for all positive integers $n$, conjectured
> for $p = 2, 59, 5581$: the modulo $p^2$ clause of Conjecture 11.1 of Cooper.

```lean
theorem T_supercongruence :
    ∃ t : ℕ → ℤ, (∀ n, (t n : ℚ) = T n) ∧
      ∀ p ∈ ({2, 59, 5581} : Set ℕ), ∀ n : ℕ, 0 < n → t (p * n) ≡ t n [ZMOD (p : ℤ) ^ 2]
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2302.00757/AperyLikeFourTerm.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2302.00757/AperyLikeFourTerm.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2302.00757/AperyLikeFourTerm.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2302.00757/AperyLikeFourTerm.lean)
- [arXiv:2302.00757](https://arxiv.org/abs/2302.00757)
