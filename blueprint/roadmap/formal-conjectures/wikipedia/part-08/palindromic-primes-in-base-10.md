---
declaration: theorem
origin: cited
lean: PalindromicPrime.infinitude_question
statement: formalized
---

# Palindromic primes in base 10

> A palindromic prime is a prime whose base-ten expansion reads the same in both directions. It is
> unknown whether there are infinitely many such primes.
>
> *References:*
> * [Wikipedia, Palindromic prime](https://en.wikipedia.org/wiki/Palindromic_prime)
> * [OEIS A002385](https://oeis.org/A002385)

*Quoted from [FormalConjectures/Wikipedia/PalindromicPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PalindromicPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 12 test statements, counted here but not shown.

## `PalindromicPrime.infinitude_question`

Open: stated without proof.

> [Wikipedia's article on palindromic primes](https://en.wikipedia.org/wiki/Palindromic_prime)
> states: "It is not known if there are infinitely many palindromic primes in base 10."

```lean
theorem infinitude_question : {p : ℕ | IsPalindromicPrime p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PalindromicPrime.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PalindromicPrime.lean#L97).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PalindromicPrime.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PalindromicPrime.lean)
- [Wikipedia, Palindromic prime](https://en.wikipedia.org/wiki/Palindromic_prime)
