---
declaration: theorem
origin: cited
lean: Mathoverflow268590.mathoverflow_268590
statement: formalized
---

# Mathoverflow 268590: Palindromes in more than 3 consecutive bases

> A number is nontrivially palindromic in base $b$ if its base-$b$ expansion has more than one
> digit and reads the same forwards and backwards. A $k$-palindrome is a number that is
> nontrivially palindromic in $k$ consecutive bases.
>
> Can a natural number be nontrivially palindromic in more than $3$ consecutive number bases?
> Equivalently, does a $4$-palindrome exist?
>
> There are infinitely many $2$-palindromes and $3$-palindromes. The $3$-digit case of the
> $4$-palindrome problem was settled in $2019$: no $3$-digit number is a $4$-palindrome. The
> general existence question remains open, and it is conjectured that no $4$-palindrome exists.
>
> *References:*
> - [mathoverflow/268590](https://mathoverflow.net/questions/268590).
> - [OEIS A279093](https://oeis.org/A279093).

*Quoted from [FormalConjectures/Mathoverflow/268590.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/268590.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow268590.mathoverflow_268590`

Open: stated without proof.

> Can a natural number be nontrivially palindromic in four consecutive number bases?

```lean
theorem mathoverflow_268590 :
    ∃ n b : ℕ, ∀ k : ℕ, k < 4 → IsNontrivialBasePalindrome (b + k) n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/268590.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/268590.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/268590.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/268590.lean)
- [mathoverflow/268590](https://mathoverflow.net/questions/268590)
