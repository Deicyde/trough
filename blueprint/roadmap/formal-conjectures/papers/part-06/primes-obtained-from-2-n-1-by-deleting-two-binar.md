---
declaration: theorem
origin: cited
lean: Wagstaff2001.infinitely_many_primes_deletedBits
statement: formalized
---

# Primes obtained from $2^n-1$ by deleting two binary digits

> Write $N(L,j,k)=2^L-1-2^j-2^k$ for integers $1 \le j\lt k$ and $k+1\lt L$. These numbers are the
> all-ones binary strings of length $L$ with the digits in positions $j$ and $k$ cleared, where
> the lowest digit (position $0$) and the leading digit (position $L-1$) stay set. This is the
> significant-bit condition of Wagstaff's discussion of such numbers.
>
> For example, $N(6,1,3)=53=110101_2$ is prime.
>
> Since the lowest digit is set, a prime $N(L,j,k)$ is exactly a prime with two zero bits among
> its non-leading digits, at positions $j$ and $k$. So the primes in this family are the primes in
> the set $Q_2$ of primes with exactly two non-leading zero bits. Wagstaff defines $Q_k$ in §1 and
> predicts that $Q_k$ is infinite for each $k \ge 0$; this is the case $k=2$ of that prediction.
> Section 5 returns to the question of which such infinitude statements can be proved.
>
> *References:*
> - [A000225](https://oeis.org/A000225) (the sequence $2^n-1$)
> - [Wagstaff, *Prime Numbers with a Fixed Number of One Bits or Zero Bits in Their Binary
>   Representation*, CERIAS 2001-33, §1 and §5](https://www.cerias.purdue.edu/assets/pdf/bibtex_archive/2001-33.pdf)

*Quoted from [FormalConjectures/Paper/Wagstaff2001.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Wagstaff2001.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Wagstaff2001.infinitely_many_primes_deletedBits`

Open: stated without proof.

> Are there infinitely many primes of the form $2^L-1-2^j-2^k$ with $1 \le j\lt k$ and $k+1\lt L$?
>
> This is the $k=2$ case of Wagstaff's prediction that $Q_k$, the set of primes with exactly $k$
> non-leading zero bits, is infinite for each $k \ge 0$ ([Wagstaff (2001), §1, p. 268](https://www.cerias.purdue.edu/assets/pdf/bibtex_archive/2001-33.pdf#page=3)).
> Wagstaff's §5 returns to the open questions about such sets
> ([§5, p. 273](https://www.cerias.purdue.edu/assets/pdf/bibtex_archive/2001-33.pdf#page=8)).

```lean
theorem infinitely_many_primes_deletedBits :
    Set.Infinite {N : ℕ | ∃ L j k : ℕ, 1 ≤ j ∧ j < k ∧ k + 1 < L ∧
      N = deletedBits L j k ∧ N.Prime}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/Wagstaff2001.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Wagstaff2001.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/Wagstaff2001.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Wagstaff2001.lean)
- [A000225](https://oeis.org/A000225)
