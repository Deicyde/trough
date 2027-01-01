---
declaration: theorem
origin: cited
lean: SeparatingWords.separating_words
statement: formalized
---

# The separating words problem

> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Separating_words_problem)
>
> By the reduction described there, it suffices to consider words over a two-letter alphabet.

*Quoted from [FormalConjectures/Wikipedia/SeparatingWords.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeparatingWords.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `SeparatingWords.separating_words`

Open: stated without proof.

> How many states does a DFA need, in the worst case, to separate two distinct words of length
> $n$?

```lean
theorem separating_words :
    (fun n ↦ (worstSepStates n : ℝ)) =Θ[atTop] separating_words.answer
```

Category `research open`; AMS [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/SeparatingWords.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeparatingWords.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SeparatingWords.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeparatingWords.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Separating_words_problem)
