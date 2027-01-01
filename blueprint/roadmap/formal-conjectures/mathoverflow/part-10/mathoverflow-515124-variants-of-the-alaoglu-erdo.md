---
declaration: theorem
origin: cited
lean: Mathoverflow515124.mathoverflow_515124, Mathoverflow515124.mathoverflow_515124.variants.first, Mathoverflow515124.mathoverflow_515124.variants.second, Mathoverflow515124.mathoverflow_515124.variants.third
statement: formalized
---

# Mathoverflow 515124: Variants of the Alaoglu–Erdős formula and highly abundant numbers

> A positive integer $N$ is highly abundant if $\sigma(N)>\sigma(m)$ for every positive integer
> $m\lt N$, where $\sigma$ is the sum-of-divisors function. The source defines three variants of the
> Alaoglu–Erdős exponent formula for colossally abundant numbers:
>
> $$\Phi_1(n)=\prod_{p\le n}p^{\left\lfloor\log_p\left(\frac{n}{p^{1/p}-1}\right)\right\rfloor-1},$$
>
> $$\Phi_2(n)=\prod_{p\le n}p^{\lfloor\log_p(\frac{n}{p^{1/(p-1)}-1})\rfloor-1},$$
>
> $$\Phi_3(n)=\prod_{p\le n}p^{\lfloor\log_p(\frac{n(p-1)}{p(p^{1/p}-1)})\rfloor-1}.$$
>
> It asks whether each construction always produces a highly abundant number.
>
> *References:*
> - [mathoverflow/515124](https://mathoverflow.net/questions/515124).
> - Asked by [*José Damián Espinosa*](https://mathoverflow.net/users/571335).

*Quoted from [FormalConjectures/Mathoverflow/515124.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515124.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 open.

## `Mathoverflow515124.mathoverflow_515124`

Open: stated without proof.

> For every positive integer $n$, do all three constructions produce highly abundant
> numbers?

```lean
theorem mathoverflow_515124 :
    ∀ i : Fin 3, ∀ n : ℕ, 1 ≤ n → IsHighlyAbundant (Phi i n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515124.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515124.lean#L61).

## `Mathoverflow515124.mathoverflow_515124.variants.first`

Open: stated without proof.

> Does the first construction produce a highly abundant number for every $n\ge 1$?

```lean
theorem mathoverflow_515124.variants.first :
    ∀ n : ℕ, 1 ≤ n → IsHighlyAbundant (Phi 0 n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515124.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515124.lean#L67).

## `Mathoverflow515124.mathoverflow_515124.variants.second`

Open: stated without proof.

> Does the second construction produce a highly abundant number for every $n\ge 1$?

```lean
theorem mathoverflow_515124.variants.second :
    ∀ n : ℕ, 1 ≤ n → IsHighlyAbundant (Phi 1 n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515124.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515124.lean#L73).

## `Mathoverflow515124.mathoverflow_515124.variants.third`

Open: stated without proof.

> Does the third construction produce a highly abundant number for every $n\ge 1$?

```lean
theorem mathoverflow_515124.variants.third :
    ∀ n : ℕ, 1 ≤ n → IsHighlyAbundant (Phi 2 n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515124.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515124.lean#L79).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515124.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515124.lean)
- [mathoverflow/515124](https://mathoverflow.net/questions/515124)
