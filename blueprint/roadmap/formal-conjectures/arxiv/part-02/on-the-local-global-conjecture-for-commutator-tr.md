---
declaration: theorem
origin: cited
lean: Arxiv.«2103.14594».admissible_not_trace_iff
statement: formalized
---

# On the Local-Global Conjecture for Commutator Traces

> *Reference:* [arXiv:2103.14594](https://arxiv.org/abs/2103.14594)
> **On the Local-Global Conjecture for Commutator Traces**
> by *Brooke Logan Ogrodnik*

*Quoted from [FormalConjectures/Arxiv/2103.14594/CommutatorTraces.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2103.14594/CommutatorTraces.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2103.14594».admissible_not_trace_iff`

Open: stated without proof.

> **Conjecture 1.8** (Ogrodnik). The only admissible integers that are not the trace of an
> element of $\Gamma(2)'$ are $-1006$, $-1726$, $-2558$ and $-4718$. The paper verifies this for
> $|t| < 10^6$.

```lean
theorem admissible_not_trace_iff :
    {t : ℤ | IsAdmissible t ∧ t ∉ traceSet} = {-1006, -1726, -2558, -4718}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2103.14594/CommutatorTraces.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2103.14594/CommutatorTraces.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2103.14594/CommutatorTraces.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2103.14594/CommutatorTraces.lean)
- [arXiv:2103.14594](https://arxiv.org/abs/2103.14594)
