---
declaration: theorem
origin: cited
lean: OeisA103662.conjecture, OeisA103662.conjecture.variants.a_40
statement: formalized
---

# Smallest power with base>1 and exponent $n$ without digit 0

> For statistical reasons it is conjectured that the sequence is finite.
> Also it is conjectured that $a(40)$ does not exist (i.e. the sequence is empty for $n=40$).
>
> *References:*
> - [A103662](https://oeis.org/A103662)

*Quoted from [FormalConjectures/OEIS/103662.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103662.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 4 test statements, counted here but not shown.

## `OeisA103662.conjecture`

Proved here.

> For statistical reasons it is conjectured that the sequence is finite.
> Finite means here that for some $n$, no power $b^n$ with base $b > 1$ has a zeroless decimal
> representation, which in our definition results in $a(n) = 0$.
>
> This already holds for $n = 2500$
> ([source](https://tadamcz.com/fc-review-results/aea251bb26/#/f/OEIS/103662)).
> The inline proof below uses the uniform exponent $n = 10000$. Take any integer $b > 1$ and let
> $N = b^{10000}$. Since $b \ge 2$, we have $N \ge 2^{14} > 10^4$, so $N$ has at least five
> decimal digits. Because $\varphi(2^5) = 16 \mid 10000$ and $\varphi(5^5) = 2500 \mid 10000$,
> for each $p \in \{2, 5\}$ either $p \mid b$ (giving $N \equiv 0 \pmod{p^5}$) or $p \nmid b$
> (giving $N \equiv 1 \pmod{p^5}$ by Euler's totient theorem). Since $\gcd(32, 3125) = 1$ and
> $32 \cdot 3125 = 10^5$, the Chinese Remainder Theorem gives four cases modulo $10^5$:
>
> - **If $2 \mid b$ and $5 \mid b$:** $N \equiv 0 \pmod{10^5}$, so its thousands and
>   ten-thousands digits are $0$.
> - **If $2 \mid b$ and $5 \nmid b$:** $N \equiv 9376 \pmod{10^5}$
>   ($9376 = 293 \cdot 32 = 3 \cdot 3125 + 1$), so its ten-thousands digit is $0$.
> - **If $2 \nmid b$ and $5 \mid b$:** $N \equiv 90625 \pmod{10^5}$
>   ($90625 = 2832 \cdot 32 + 1 = 29 \cdot 3125$), so its thousands digit is $0$.
> - **If $2 \nmid b$ and $5 \nmid b$:** $N \equiv 1 \pmod{10^5}$, so its thousands and
>   ten-thousands digits are $0$.
>
> In every case, the decimal representation of $N$ contains the digit $0$, so $a(10000) = 0$.

```lean
theorem conjecture : ∃ n : ℕ, a n = 0
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/103662.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103662.lean#L105).

## `OeisA103662.conjecture.variants.a_40`

Open: stated without proof.

> $a(40)$, if it exists, is not known.
>
> This claim is rooted in the finiteness conjecture. The most direct mathematical expression
> of the open problem concerning $a(40)$ is the negation of the existence of a valid base.

```lean
theorem conjecture.variants.a_40 :
  ¬ ∃ (b : ℕ), IsValidZerolessPower 40 b
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/103662.lean, line 139](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103662.lean#L139).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/103662.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103662.lean)
- [A103662](https://oeis.org/A103662)
