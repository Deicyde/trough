---
declaration: theorem
origin: cited
lean: EvenOddLatinSquares.alon_tarsi, EvenOddLatinSquares.alon_tarsi.variants.odd, EvenOddLatinSquares.alon_tarsi.variants.prime_add_one, EvenOddLatinSquares.alon_tarsi.variants.prime_sub_one, EvenOddLatinSquares.alon_tarsi.variants.small_orders, EvenOddLatinSquares.alon_tarsi.variants.const_diag, EvenOddLatinSquares.alon_tarsi.variants.const_diag_prime, EvenOddLatinSquares.alon_tarsi.variants.square_root_cancellation
statement: formalized
---

# The Alon–Tarsi conjecture on even and odd latin squares

> The sign of a latin square is the product of the signs of its rows and its columns, each read as
> a permutation; the square is even if its sign is $1$ and odd otherwise. Alon and Tarsi conjectured
> that for every positive even $n$ the numbers of even and odd latin squares of order $n$ differ
> [AT92]. For odd $n > 1$ the two numbers are equal, since swapping two rows changes the sign.
>
> The conjecture is known for $n = p + 1$ [Dr97] and $n = p - 1$ [Gl10] with $p$ an odd prime, and
> for even $n \le 8$ by computation [SW12]. A published proof for $n = 2^r p$ rests on a doubling
> theorem of Zappa that Glynn showed to be wrong [Gl10], so that case remains open [SW12, p. 7].
> For even $n$, [HR94] shows that the conjecture implies the vector space version of Rota's basis
> conjecture in dimension $n$ over fields of characteristic zero; see
> `FormalConjectures/Wikipedia/RotaBasisConjecture.lean`.
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/even_vs_odd_latin_squares)
> * [AT92] Alon, N., Tarsi, M. (1992). "Colorings and orientations of graphs." *Combinatorica* 12,
>   pp. 125--134.
> * [HR94] Huang, R., Rota, G.-C. (1994). "On the relations of various conjectures on Latin squares
>   and straightening coefficients." *Discrete Math.* 128, pp. 225--236.
> * [Dr97] Drisko, A. A. (1997). "On the number of even and odd Latin squares of order $p+1$."
>   *Adv. Math.* 128, pp. 20--35.
> * [Za97] Zappa, P. (1997). "The Cayley determinant of the determinant tensor and the Alon–Tarsi
>   conjecture." *Adv. in Appl. Math.* 19, pp. 31--44.
> * [Dr98] Drisko, A. A. (1998). "Proof of the Alon–Tarsi conjecture for $n = 2^r p$."
>   *Electron. J. Combin.* 5, R28.
> * [Gl10] Glynn, D. G. (2010). "The conjectures of Alon–Tarsi and Rota in dimension prime minus
>   one." *SIAM J. Discrete Math.* 24, pp. 394--399.
> * [SW12] Stones, D. S., Wanless, I. M. (2012). "How not to prove the Alon–Tarsi conjecture."
>   *Nagoya Math. J.* 205, pp. 1--24.
> * [Al17] Alpoge, L. (2017). "Square-root cancellation for the signs of Latin squares."
>   *Combinatorica* 37, pp. 137--142. [arXiv:1412.7574](https://arxiv.org/abs/1412.7574)

*Quoted from [FormalConjectures/Other/EvenOddLatinSquares.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 8 research or textbook statements: 2 open, 5 solved and 1 textbook result. It also has 2 API statements, counted here but not shown.

## `EvenOddLatinSquares.alon_tarsi`

Open: stated without proof.

> **The Alon–Tarsi conjecture.** For every positive even $n$, the number of even latin squares of
> order $n$ differs from the number of odd latin squares of order $n$ [AT92].

```lean
theorem alon_tarsi (n : ℕ) (hn : Even n) (hpos : 0 < n) : numEven n ≠ numOdd n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/EvenOddLatinSquares.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean#L90).

## `EvenOddLatinSquares.alon_tarsi.variants.odd`

Textbook result, proved here.

> For odd $n > 1$ there are as many even latin squares of order $n$ as odd ones: swapping two
> rows changes the sign.

```lean
theorem alon_tarsi.variants.odd (n : ℕ) (hn : Odd n) (h1 : 1 < n) : numEven n = numOdd n
```

Category `textbook`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/EvenOddLatinSquares.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean#L96).

## `EvenOddLatinSquares.alon_tarsi.variants.prime_add_one`

Solved: stated here without proof.

> For an odd prime $p$, $ELS(p + 1) - OLS(p + 1) \equiv (-1)^{(p+1)/2} p^2 \pmod{p^3}$ [Dr97],
> so the conjecture holds for $n = p + 1$.

```lean
theorem alon_tarsi.variants.prime_add_one (p : ℕ) (hp : p.Prime) (hp2 : p ≠ 2) :
    (numEven (p + 1) : ℤ) - numOdd (p + 1) ≡ (-1) ^ ((p + 1) / 2) * p ^ 2 [ZMOD p ^ 3]
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/EvenOddLatinSquares.lean, line 138](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean#L138).

## `EvenOddLatinSquares.alon_tarsi.variants.prime_sub_one`

Solved: stated here without proof.

> For a prime $p$, the numbers of even and odd latin squares of order $p - 1$ differ [Gl10]. This
> is the fact behind `RotaBasisConjecture.rota_basis_conjecture.variants.prime_sub_one`.

```lean
theorem alon_tarsi.variants.prime_sub_one (p : ℕ) (hp : p.Prime) :
    numEven (p - 1) ≠ numOdd (p - 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/EvenOddLatinSquares.lean, line 145](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean#L145).

## `EvenOddLatinSquares.alon_tarsi.variants.small_orders`

Solved: stated here without proof.

> The values of $ELS(n)$ and $OLS(n)$ for $n = 2, 4, 6, 8$ (OEIS A114628 and A114629, [SW12]).

```lean
theorem alon_tarsi.variants.small_orders :
    numEven 2 = 2 ∧ numOdd 2 = 0 ∧ numEven 4 = 576 ∧ numOdd 4 = 0 ∧
      numEven 6 = 505958400 ∧ numOdd 6 = 306892800 ∧
      numEven 8 = 55019078005712486400 ∧ numOdd 8 = 53756954453370470400
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/EvenOddLatinSquares.lean, line 151](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean#L151).

## `EvenOddLatinSquares.alon_tarsi.variants.const_diag`

Open: stated without proof.

> **Zappa's extension.** For every $n \ge 1$, among the latin squares of order $n$ with constant
> main diagonal, the numbers of even and odd squares differ [Za97]. For even $n$ it implies the
> Alon–Tarsi conjecture. [SW12, Conjecture 1.6] counts normalised unipotent squares instead; both
> counts are multiplied by $n!$ when passing to all squares with constant diagonal, since permuting
> the symbols preserves the sign.

```lean
theorem alon_tarsi.variants.const_diag (n : ℕ) (hpos : 0 < n) :
    Nat.card {L : LatinSquare n // (∃ c, ∀ i, L.mat i i = c) ∧ sign L = 1} ≠
      Nat.card {L : LatinSquare n // (∃ c, ∀ i, L.mat i i = c) ∧ sign L = -1}
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/EvenOddLatinSquares.lean, line 163](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean#L163).

## `EvenOddLatinSquares.alon_tarsi.variants.const_diag_prime`

Solved: stated here without proof.

> Zappa's extension holds for every prime order [Dr98]. This part of [Dr98] remains valid
> [SW12, p. 7].

```lean
theorem alon_tarsi.variants.const_diag_prime (p : ℕ) (hp : p.Prime) :
    Nat.card {L : LatinSquare p // (∃ c, ∀ i, L.mat i i = c) ∧ sign L = 1} ≠
      Nat.card {L : LatinSquare p // (∃ c, ∀ i, L.mat i i = c) ∧ sign L = -1}
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/EvenOddLatinSquares.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean#L171).

## `EvenOddLatinSquares.alon_tarsi.variants.square_root_cancellation`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000015).

> **Square-root cancellation.** $|ELS(n) - OLS(n)| \le L(n)^{1/2 + o(1)}$, where $L(n)$ is the
> number of latin squares of order $n$ [Al17].

```lean
theorem alon_tarsi.variants.square_root_cancellation (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ n : ℕ in Filter.atTop, |(numEven n : ℝ) - numOdd n| ≤
      (Fintype.card (LatinSquare n) : ℝ) ^ ((1 : ℝ) / 2 + ε)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/EvenOddLatinSquares.lean, line 180](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean#L180).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/EvenOddLatinSquares.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EvenOddLatinSquares.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/even_vs_odd_latin_squares)
