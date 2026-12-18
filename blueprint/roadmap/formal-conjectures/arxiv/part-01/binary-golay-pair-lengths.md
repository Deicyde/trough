---
declaration: theorem
origin: cited
lean: Arxiv.«1602.03722».binary_golay_other_lengths
statement: formalized
---

# Binary Golay pair lengths

> A binary Golay pair consists of two equal-length sequences with entries $\pm 1$ whose
> nontrivial aperiodic autocorrelations cancel. Such pairs are known at every length
> $2^a 10^b 26^c$, where $a,b,c$ are nonnegative integers. The open question asks whether
> any other positive length occurs.
>
> *References:*
> * K.-U. Schmidt, [Sequences with small correlation](https://doi.org/10.1007/s10623-015-0154-7),
>   *Designs, Codes and Cryptography* **78** (2016), 237–267, Question 5.2.4.
> * [Author's text](https://arxiv.org/abs/1602.03722)
> * [OEIS A036975](https://oeis.org/A036975)

*Quoted from [FormalConjectures/Arxiv/1602.03722/BinaryGolayLengths.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1602.03722/BinaryGolayLengths.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 10 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«1602.03722».binary_golay_other_lengths`

Open: stated without proof.

> Is there a binary Golay pair whose length is outside the family $2^a10^b26^c$?
> This is Question 5.2.4 of Schmidt's survey.

```lean
theorem binary_golay_other_lengths :
    ∃ a b : List ℤ, IsBinaryGolayPair a b ∧ ¬ KnownLength a.length
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/1602.03722/BinaryGolayLengths.lean, line 119](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1602.03722/BinaryGolayLengths.lean#L119).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1602.03722/BinaryGolayLengths.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1602.03722/BinaryGolayLengths.lean)
- [Sequences with small correlation](https://doi.org/10.1007/s10623-015-0154-7)
