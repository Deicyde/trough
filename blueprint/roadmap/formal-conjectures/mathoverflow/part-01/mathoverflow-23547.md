---
declaration: theorem
origin: cited
lean: Mathoverflow23547.mathoverflow_23547
statement: formalized
---

# Mathoverflow 23547

> Does the decimal expansion of $\pi$ contain $1000$ consecutive zeroes?
>
> If $\pi$ is normal in base $10$, then every finite string of decimal digits occurs, so the answer
> would be yes. This question is strictly weaker: it asks only for a single occurrence of one
> particular string. It is not even known which decimal digits occur infinitely often in $\pi$.
>
> *References:*
> - [mathoverflow/23547](https://mathoverflow.net/questions/23547), asked by user
>   [*Tony Huynh*](https://mathoverflow.net/users/2233/tony-huynh).

*Quoted from [FormalConjectures/Mathoverflow/23547.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/23547.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow23547.mathoverflow_23547`

Open: stated without proof.

> Does the decimal expansion of $\pi$ contain $1000$ consecutive zeroes?

```lean
theorem mathoverflow_23547 :
    ∃ n : ℕ, ∀ j : ℕ, j < 1000 → NormalNumber.digitSeq 10 Real.pi (n + j) = 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/23547.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/23547.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/23547.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/23547.lean)
- [mathoverflow/23547](https://mathoverflow.net/questions/23547)
