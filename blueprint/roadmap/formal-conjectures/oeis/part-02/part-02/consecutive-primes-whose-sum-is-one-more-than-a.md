---
declaration: theorem
origin: cited
lean: OeisA403062.ratio_limit
statement: formalized
---

# Consecutive primes whose sum is one more than a square

> *References:*
> - [A403062](https://oeis.org/A403062)

*Quoted from [FormalConjectures/OEIS/403062.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/403062.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `OeisA403062.ratio_limit`

Open: stated without proof.

> "Conjecture: let $C_-(K)$ and $C_+(K)$ be the numbers of $k \le K$ such that $k^2 + 1$
> (resp. $k^2 - 1$) is the sum of two consecutive primes. Then $C_-(K)/C_+(K) \to
> \mathrm{A403063} = 0.546077\ldots =
> \prod_{p \text{ prime},\,p \equiv 3 \pmod{4}} \frac{p(p-2)}{(p-1)^2+1}$."

```lean
theorem ratio_limit :
    ∃ c : ℝ, Tendsto partialProduct atTop (𝓝 c) ∧
      Tendsto (fun K ↦ (count (fun k ↦ k ^ 2 + 1) K : ℝ) /
        count (fun k ↦ k ^ 2 - 1) K) atTop (𝓝 c)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/403062.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/403062.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/403062.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/403062.lean)
- [A403062](https://oeis.org/A403062)
