---
declaration: theorem
origin: cited
lean: OeisA282355.superprime_semiprime_representations
statement: formalized
---

# Sums of a prime with prime index and a semiprime

> OEIS A282355 counts representations of an integer as a sum of a prime whose one-based prime
> index is itself prime and a semiprime. A semiprime may be the square of a prime.
>
> *References:*
> - [A282355](https://oeis.org/A282355)
> - [A006450](https://oeis.org/A006450)
> - [A001358](https://oeis.org/A001358)

*Quoted from [FormalConjectures/OEIS/282355.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/282355.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 17 test statements, counted here but not shown.

## `OeisA282355.superprime_semiprime_representations`

Open: stated without proof.

> "Conjecture: $a(n) > 0$ for all $n > 527$"

```lean
theorem superprime_semiprime_representations : ∀ n : ℕ, 527 < n → 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/282355.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/282355.lean#L103).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/282355.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/282355.lean)
- [A282355](https://oeis.org/A282355)
