---
declaration: theorem
origin: cited
lean: Arxiv.«2601.09510».central_binom_four_or_nine
statement: formalized
---

# Divisibility of central binomial coefficients by 4 or 9

> It is an open problem whether $4$ or $9$ divides $\binom{2n}{n}$ for every $n > 256$. The
> positive exceptions at or below $256$ are $n = 1, 2, 4, 64, 256$. The exponent of $2$ in
> $\binom{2n}{n}$ is the number of ones in the binary expansion of $n$, so the problem reduces to the
> case where $n$ is a power of $2$. Holdum, Klausen and Rasmussen prove that for each odd $m$ the
> set of $k$ with $m \nmid \binom{2^{k+1}}{2^k}$ has asymptotic density $0$ (Corollary 3.5). They
> also verify the conjecture for $4 < n \le 2^{10^{13}}$ apart from $64$ and $256$ (Theorem 1.2). The
> statement below is Conjecture 1.1 for $n > 256$ and is the only declaration here.
>
> *Reference:* [arxiv/2601.09510](https://arxiv.org/abs/2601.09510)
> **Powers in prime bases and a problem on central binomial coefficients**
> by *Sebastian Tim Holdum, Frederik Ravn Klausen, Peter Michael Reichstein Rasmussen*

*Quoted from [FormalConjectures/Arxiv/2601.09510/CentralBinomial.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2601.09510/CentralBinomial.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2601.09510».central_binom_four_or_nine`

Open: stated without proof.

> **Conjecture 1.1** for $n > 256$, past the exceptions $64$ and $256$: $\binom{2n}{n}$ is
> divisible by $4$ or by $9$.

```lean
theorem central_binom_four_or_nine :
    ∀ n : ℕ, 256 < n → 4 ∣ (2 * n).choose n ∨ 9 ∣ (2 * n).choose n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2601.09510/CentralBinomial.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2601.09510/CentralBinomial.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2601.09510/CentralBinomial.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2601.09510/CentralBinomial.lean)
- [arxiv/2601.09510](https://arxiv.org/abs/2601.09510)
