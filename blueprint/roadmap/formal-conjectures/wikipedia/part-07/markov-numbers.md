---
declaration: theorem
origin: cited
lean: MarkovNumbers.markov_unicity_conjecture, MarkovNumbers.markov_unicity_conjecture.variants.le_ten_pow_500000
statement: formalized
---

# Markov numbers

> A *Markov triple* is a triple $(x, y, z)$ of positive natural numbers with $x^2 + y^2 + z^2 = 3xyz$.
> A *Markov number* is a natural number that appears in some Markov triple.
> For example, $(1, 2, 5)$ is a Markov triple, since $1 + 4 + 25 = 30 = 3 \cdot 1 \cdot 2 \cdot 5$.
>
> Frobenius conjectured in 1913 that every Markov number $c$ is the largest entry of exactly one
> Markov triple $(a, b, c)$ with $a \le b \le c$. This *unicity conjecture* is still open.
>
> New Markov triples can be obtained from old ones: if $(x, y, z)$ is a Markov triple, then so is
> $(x, y, 3xy - z)$. Together with reordering the entries, this operation produces every Markov triple
> starting from $(1, 1, 1)$. The unicity conjecture has been verified by computer for all
> $c \le 10^{500000}$, but no proof is known.
>
> *References:*
>  - [Wikipedia](https://en.wikipedia.org/wiki/Markov_number)
>  - [OEIS A002559](https://oeis.org/A002559)
>  - G. Frobenius, *Über die Markoffschen Zahlen*, S. B. Preuss. Akad. Wiss. (1913), 458–487.
>  - M. Aigner, *Markov's Theorem and 100 Years of the Uniqueness Conjecture*, Springer (2013).
>  - H. Tan, Y. Zhang, *A Computational Verification of the Markov Uniqueness Conjecture for
>    $z \le 10^{500000}$*, [arXiv:2611.01007](https://arxiv.org/abs/2611.01007) (2026).

*Quoted from [FormalConjectures/Wikipedia/MarkovNumbers.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/MarkovNumbers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 2 test statements, counted here but not shown.

## `MarkovNumbers.markov_unicity_conjecture`

Open: stated without proof.

> The *unicity conjecture*, posed by Frobenius, says that for every positive natural number $c$,
> if $c$ is a Markov number, then there is exactly one Markov triple whose largest entry is $c$.

```lean
theorem markov_unicity_conjecture :
    ∀ c, IsMarkovNumber c → ∃! q : ℕ × ℕ, IsMarkovTriple q.1 q.2 c
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/MarkovNumbers.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/MarkovNumbers.lean#L69).

## `MarkovNumbers.markov_unicity_conjecture.variants.le_ten_pow_500000`

Solved: stated here without proof.

> The unicity conjecture holds for all Markov numbers $c \le 10^{500000}$. This was verified by
> computer by Tan and Zhang (arXiv:2611.01007).

```lean
theorem markov_unicity_conjecture.variants.le_ten_pow_500000 :
    ∀ c ≤ 10 ^ 500000, IsMarkovNumber c → ∃! q : ℕ × ℕ, IsMarkovTriple q.1 q.2 c
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/MarkovNumbers.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/MarkovNumbers.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/MarkovNumbers.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/MarkovNumbers.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Markov_number)
