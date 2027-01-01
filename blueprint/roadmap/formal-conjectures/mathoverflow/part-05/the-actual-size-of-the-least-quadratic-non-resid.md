---
declaration: theorem
origin: cited
lean: Mathoverflow419177.leastNonResidue_le_log_pow
statement: formalized
---

# The actual size of the least quadratic non-residue

> *Reference:* [mathoverflow/419177](https://mathoverflow.net/questions/419177)
> asked by user [*Dr. Pi*](https://mathoverflow.net/users/9232/dr-pi)
>
> For an odd prime $p$ let $n(p)$ be the least positive quadratic non-residue modulo $p$. Assuming
> the Generalized Riemann Hypothesis, $n(p) \le (\log p)^2$ for every prime $p \ge 5$
> ([Lamzouri, Li and Soundararajan, Corollary 1.1](https://arxiv.org/abs/1309.3595)); the cutoff is
> needed, since $n(3) = 2 > (\log 3)^2$. Also assuming GRH for quadratic Dirichlet $L$-functions,
> Montgomery showed that $n(p) \gg (\log p)(\log \log p)$ for infinitely many primes $p$
> (Montgomery and Vaughan, *Multiplicative Number Theory I*, §13.1.1, Exercise 9(e)). The question
> asks for the correct exponent. Read literally (an upper bound $(\log p)^c$ together with
> infinitely many $p$ above $(\log p)^{c'}$ for every $c' > c$) it has a negative answer, so only
> the upper-bound conjecture from the discussion is stated here.

*Quoted from [FormalConjectures/Mathoverflow/419177.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/419177.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow419177.leastNonResidue_le_log_pow`

Open: stated without proof.

> A comment on the question records the common belief that $n(p) \ll_\varepsilon
> (\log p)^{1 + \varepsilon}$ for every $\varepsilon > 0$.

```lean
theorem leastNonResidue_le_log_pow :
    ∀ ε > (0 : ℝ), ∃ C : ℝ, ∀ p : ℕ, p.Prime → 3 ≤ p →
      (leastNonResidue p : ℝ) ≤ C * Real.log p ^ (1 + ε)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/419177.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/419177.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/419177.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/419177.lean)
- [mathoverflow/419177](https://mathoverflow.net/questions/419177)
