---
declaration: theorem
origin: cited
lean: Arxiv.«2010.01789».two_pow_add_five_composite_almost_all
statement: formalized
---

# Composite values of shifted exponentials

> *Reference:* [arXiv:2010.01789](https://arxiv.org/abs/2010.01789)
> **Composite values of shifted exponentials**
> by *Olli Järviniemi, Joni Teräväinen*

*Quoted from [FormalConjectures/Arxiv/2010.01789/ShiftedExponentials.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2010.01789/ShiftedExponentials.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2010.01789».two_pow_add_five_composite_almost_all`

Open: stated without proof.

> **Hooley's problem.** The number $2^n + 5$ is composite for almost all $n$: the set of
> $n$ for which $2^n + 5$ is prime has natural density $0$. This was proposed by Kalai as a
> possible Polymath project and is open. Järviniemi and Teräväinen prove it assuming the
> generalized Riemann hypothesis and a form of the pair correlation conjecture.

```lean
theorem two_pow_add_five_composite_almost_all :
    {n : ℕ | (2 ^ n + 5).Prime}.HasDensity 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2010.01789/ShiftedExponentials.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2010.01789/ShiftedExponentials.lean#L37).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2010.01789/ShiftedExponentials.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2010.01789/ShiftedExponentials.lean)
- [arXiv:2010.01789](https://arxiv.org/abs/2010.01789)
