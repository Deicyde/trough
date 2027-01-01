---
declaration: theorem
origin: cited
lean: OneFactorization.one_factorization_conjecture, OneFactorization.one_factorization_conjecture.variants.chetwynd_hilton, OneFactorization.one_factorization_conjecture.variants.large_n, OneFactorization.perfect_one_factorization_conjecture, OneFactorization.perfect_one_factorization_conjecture.variants.prime_add_one, OneFactorization.perfect_one_factorization_conjecture.variants.two_mul_prime
statement: formalized
---

# The 1-factorization and perfect 1-factorization conjectures

> A 1-factorization of a graph is a partition of its edges into perfect matchings. A $k$-regular
> graph has a 1-factorization exactly when its edges can be properly coloured with $k$ colours.
>
> The 1-factorization conjecture says that a $k$-regular graph on $2n$ vertices has a
> 1-factorization if $k \ge n$ for odd $n$, or $k \ge n - 1$ for even $n$ [CH85]. It holds for all
> sufficiently large $n$ [CKLOT16].
>
> A 1-factorization is perfect if the union of any two of its perfect matchings is a Hamiltonian
> cycle. Kotzig conjectured that every complete graph $K_{2n}$ with $n \ge 2$ has a perfect
> 1-factorization [Wa97]. It is known when $2n = p + 1$ or $2n = 2p$ for an odd prime $p$, and for
> some other orders. The smallest open case is $K_{64}$.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Graph_factorization)
> - [CH85] Chetwynd, A. G. and Hilton, A. J. W., *Regular graphs of high degree are
>   1-factorizable*. Proc. London Math. Soc. 50 (1985), 193-206.
> - [CKLOT16] Csaba, B., Kühn, D., Lo, A., Osthus, D. and Treglown, A., *Proof of the
>   1-factorization and Hamilton decomposition conjectures*. Mem. Amer. Math. Soc. 244 (2016).
> - [Wa97] Wallis, W. D., *One-factorizations*, Chapter 16: Perfect factorizations. Springer (1997).

*Quoted from [FormalConjectures/Wikipedia/OneFactorization.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OneFactorization.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 2 open and 4 solved. It also has 1 test statement, counted here but not shown.

## `OneFactorization.one_factorization_conjecture`

Open: stated without proof.

> The 1-factorization conjecture: let $G$ be a $k$-regular graph on $2n$ vertices. If $n$ is odd
> and $k \ge n$, or $n$ is even and $k \ge n - 1$, then $G$ has a 1-factorization, that is, its
> edges can be properly coloured with $k$ colours.

```lean
theorem one_factorization_conjecture (n k : ℕ) (G : SimpleGraph (Fin (2 * n)))
    [DecidableRel G.Adj] (hG : G.IsRegularOfDegree k)
    (hk : (Odd n ∧ n ≤ k) ∨ (Even n ∧ n - 1 ≤ k)) : G.lineGraph.Colorable k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OneFactorization.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OneFactorization.lean#L56).

## `OneFactorization.one_factorization_conjecture.variants.chetwynd_hilton`

Solved: stated here without proof.

> Chetwynd and Hilton proved the 1-factorization conjecture when $k \ge 12n/7$ [CH85].

```lean
theorem one_factorization_conjecture.variants.chetwynd_hilton (n k : ℕ)
    (G : SimpleGraph (Fin (2 * n))) [DecidableRel G.Adj] (hG : G.IsRegularOfDegree k)
    (hk : 12 * n ≤ 7 * k) : G.lineGraph.Colorable k
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OneFactorization.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OneFactorization.lean#L65).

## `OneFactorization.one_factorization_conjecture.variants.large_n`

Solved: stated here without proof.

> The 1-factorization conjecture holds for all sufficiently large $n$ [CKLOT16].

```lean
theorem one_factorization_conjecture.variants.large_n :
    ∃ n₀ : ℕ, ∀ n ≥ n₀, ∀ (k : ℕ) (G : SimpleGraph (Fin (2 * n))) [DecidableRel G.Adj],
      G.IsRegularOfDegree k → ((Odd n ∧ n ≤ k) ∨ (Even n ∧ n - 1 ≤ k)) →
        G.lineGraph.Colorable k
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OneFactorization.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OneFactorization.lean#L74).

## `OneFactorization.perfect_one_factorization_conjecture`

Open: stated without proof.

> Kotzig's perfect 1-factorization conjecture: for every $n \ge 2$, the complete graph $K_{2n}$ has
> a perfect 1-factorization.

```lean
theorem perfect_one_factorization_conjecture (n : ℕ) (hn : 2 ≤ n) :
    ∃ c : Sym2 (Fin (2 * n)) → Fin (2 * n - 1), IsPerfectOneFactorization c
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OneFactorization.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OneFactorization.lean#L107).

## `OneFactorization.perfect_one_factorization_conjecture.variants.prime_add_one`

Proved here.

> $K_{p+1}$ has a perfect 1-factorization for every odd prime $p$ [Wa97].

```lean
theorem perfect_one_factorization_conjecture.variants.prime_add_one (p : ℕ) (hp : p.Prime)
    (hodd : Odd p) : ∃ c : Sym2 (Fin (p + 1)) → Fin (p + 1 - 1), IsPerfectOneFactorization c
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OneFactorization.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OneFactorization.lean#L115).

## `OneFactorization.perfect_one_factorization_conjecture.variants.two_mul_prime`

Solved: stated here without proof.

> $K_{2p}$ has a perfect 1-factorization for every odd prime $p$ (Anderson; Nakamura) [Wa97].

```lean
theorem perfect_one_factorization_conjecture.variants.two_mul_prime (p : ℕ) (hp : p.Prime)
    (hodd : Odd p) : ∃ c : Sym2 (Fin (2 * p)) → Fin (2 * p - 1), IsPerfectOneFactorization c
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OneFactorization.lean, line 164](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OneFactorization.lean#L164).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/OneFactorization.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OneFactorization.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Graph_factorization)
