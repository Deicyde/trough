---
declaration: theorem
origin: cited
lean: OeisA276457.every_natural_occurs
statement: formalized
---

# Counting decimal occurrences in earlier terms

> Set $a(0)=0$. To obtain $a(n+1)$, concatenate the decimal numerals of the terms at
> indices strictly below $n$. Count nonoverlapping occurrences of the numeral for $a(n)$
> in this string from left to right. A match may cross a term boundary.
>
> *References:*
> - [A276457](https://oeis.org/A276457)
> - [Official term table](https://oeis.org/A276457/b276457.txt)

*Quoted from [FormalConjectures/OEIS/276457.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/276457.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 13 test statements and 1 API statement, counted here but not shown.

## `OeisA276457.every_natural_occurs`

Open: stated without proof.

> "Question: will every natural number eventually appear in the sequence?"
> — [A276457](https://oeis.org/A276457).

```lean
theorem every_natural_occurs : Function.Surjective a
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/276457.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/276457.lean#L122).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/276457.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/276457.lean)
- [A276457](https://oeis.org/A276457)
