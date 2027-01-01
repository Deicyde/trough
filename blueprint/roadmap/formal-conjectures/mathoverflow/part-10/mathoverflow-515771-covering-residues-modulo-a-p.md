---
declaration: theorem
origin: cited
lean: Mathoverflow515771.mathoverflow_515771
statement: formalized
---

# Mathoverflow 515771: Covering residues modulo a prime by small self-powers

> It is conjectured that for every prime $p \ge 3$, the values $k^k$ for integers
> $2 \le k \le 2.2 p \frac{p-1}{\varphi(p-1)} \ln p$ cover every residue class modulo $p$.
> The constant $2.2$ was suggested by computations: the asker reports that the constant $2.1$
> fails for $p = 2126249$.
>
> *References:*
> - [mathoverflow/515771](https://mathoverflow.net/questions/515771).
> - Asked by [*John C*](https://mathoverflow.net/users/577809/john-c).

*Quoted from [FormalConjectures/Mathoverflow/515771.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515771.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow515771.mathoverflow_515771`

Open: stated without proof.

> For every prime $p \ge 3$ and every integer $n$, there is an integer
> $2 \le k \le 2.2 p \frac{p-1}{\varphi(p-1)} \ln p$ with $k^k \equiv n \pmod p$.

```lean
theorem mathoverflow_515771 :
    ∀ p : ℕ, p.Prime → 3 ≤ p → ∀ n : ℤ,
      ∃ k : ℕ, 2 ≤ k ∧
        (k : ℝ) ≤ (11 / 5 : ℝ) * (p : ℝ) * ((p : ℝ) - 1) /
          (Nat.totient (p - 1) : ℝ) * Real.log (p : ℝ) ∧
        ((k ^ k : ℕ) : ℤ) ≡ n [ZMOD p]
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515771.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515771.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515771.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515771.lean)
- [mathoverflow/515771](https://mathoverflow.net/questions/515771)
