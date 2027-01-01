---
declaration: theorem
origin: cited
lean: Erdos27.erdos_27, Erdos27.erdos_27.variants.averaging
statement: formalized
---

# Erdős Problem 27

> *References:*
> * [erdosproblems.com/27](https://www.erdosproblems.com/27)
> * [Er95] Erdős, P., *Some of my favourite problems in number theory, combinatorics, and
>   geometry*. Resenhas (1995), p. 4.
> * [FFKPY07] Filaseta, M., Ford, K., Konyagin, S., Pomerance, C. and Yu, G., *Sieving by large
>   integers and covering systems of congruences*. J. Amer. Math. Soc. (2007).
>   [arXiv:math/0507374](https://arxiv.org/abs/math/0507374)

*Quoted from [FormalConjectures/ErdosProblems/27.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/27.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/27](https://www.erdosproblems.com/27).

The file states 2 research or textbook statements: 1 solved and 1 textbook result. It also has 1 API statement, counted here but not shown.

## `Erdos27.erdos_27`

Solved: stated here without proof.

> An $\varepsilon$-almost covering system is a set of congruences $a_i \pmod{n_i}$ for distinct
> moduli $n_1 < \cdots < n_k$ such that the density of those integers which satisfy none of them
> is at most $\varepsilon$.
>
> Is there a constant $C > 1$ such that for every $\varepsilon > 0$ and $N \geq 1$ there is an
> $\varepsilon$-almost covering system with $N \leq n_1 < \cdots < n_k \leq CN$?
>
> The answer is no, as proved by Filaseta, Ford, Konyagin, Pomerance and Yu [FFKPY07].
>
> The [pinned external Lean development](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos27.lean#L2157)
> proves the negative result
> using the density of the uncovered residues in a common period; periodicity identifies it with
> natural density for the positive moduli used here.

```lean
theorem erdos_27 : ¬ (∃ C > (1 : ℝ), ∀ ε > (0 : ℝ), ∀ N ≥ 1, ∃ (S : Finset ℕ) (a : ℕ → ℕ),
      (∀ n ∈ S, N ≤ n ∧ (n : ℝ) ≤ C * N) ∧ IsAlmostCovering ε S a)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/27.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/27.lean#L67).

## `Erdos27.erdos_27.variants.averaging`

Textbook result, stated without proof.

> By a simple averaging argument, the moduli in $[m_1, m_2]$ have a choice of residues which forms
> an $\varepsilon(m_1, m_2)$-almost covering system, where
> $\varepsilon(m_1, m_2) = \prod_{m_1 \leq m \leq m_2} (1 - 1/m)$.

```lean
theorem erdos_27.variants.averaging (m₁ m₂ : ℕ) (hm₁ : 1 ≤ m₁) :
    ∃ a : ℕ → ℕ, IsAlmostCovering (∏ m ∈ Finset.Icc m₁ m₂, (1 - 1 / (m : ℝ)))
      (Finset.Icc m₁ m₂) a
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/27.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/27.lean#L77).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/27.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/27.lean)
- [erdosproblems.com/27](https://www.erdosproblems.com/27)
