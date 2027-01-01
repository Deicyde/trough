---
declaration: theorem
origin: cited
lean: Mathoverflow177996.mathoverflow_177996
statement: formalized
---

# Mathoverflow 177996

> Start with the binary word $001$. Repeatedly append the last half of the current word to itself,
> taking the larger half when the length is odd. The first words are
> $001$, $00101$, $00101101$, and $001011011101$. Each word is a prefix of the next, so this
> defines an infinite binary sequence $s$. Does $s$ contain a run of $k$ consecutive ones for
> every positive integer $k$?
>
> *References:*
> - [mathoverflow/177996](https://mathoverflow.net/questions/177996), asked by user
>   [*Calvin's Hobbies*](https://mathoverflow.net/users/56847/calvins-hobbies).
> - [A242018](https://oeis.org/A242018)
> - [A242020](https://oeis.org/A242020)

*Quoted from [FormalConjectures/Mathoverflow/177996.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/177996.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow177996.mathoverflow_177996`

Open: stated without proof.

> Does the infinite sequence contain, for every positive integer $k$, a block of $k$
> consecutive ones? Since every finite block of the infinite sequence occurs in some finite
> iteration, it suffices to ask about the finite words.

```lean
theorem mathoverflow_177996 :
    ∀ k : ℕ, 0 < k →
      ∃ t j : ℕ, j + k ≤ (word t).length ∧ ∀ i : ℕ, i < k → (word t)[j + i]? = some 1
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Mathoverflow/177996.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/177996.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/177996.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/177996.lean)
- [mathoverflow/177996](https://mathoverflow.net/questions/177996)
