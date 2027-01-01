---
declaration: theorem
origin: cited
lean: MaximumTangleCrossingNumber.maximum_crossing_number
statement: formalized
---

# The largest tanglegram crossing number

> The crossing number of a tanglegram is the least number of crossing matching-edge pairs over
> all layouts of its two trees. Let $\gamma(n)$ be the maximum crossing number among all
> tanglegrams with $n$ matched leaf pairs. Anderson et al. obtained the leading asymptotic
> order of $\gamma(n)$ and asked about its exact maximum in §6. Czabarka, Liu and Székely
> subsequently improved its upper and lower bounds.
>
> *References:*
> - [Anderson et al., *Analogies between the crossing number and the tangle crossing
>   number*](https://arxiv.org/abs/1709.08119), §6.
> - [Czabarka, Liu and Székely, *The largest crossing number of tanglegrams*](https://arxiv.org/abs/2307.04309).

*Quoted from [FormalConjectures/Arxiv/1709.08119/MaximumTangleCrossingNumber.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1709.08119/MaximumTangleCrossingNumber.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `MaximumTangleCrossingNumber.maximum_crossing_number`

Open: stated without proof.

> Determine $\gamma(n)$, the maximum tangle crossing number over all size-$n$ tanglegrams.
> Every tanglegram has some layout with at most $\gamma(n)$ crossings, and some tanglegram
> requires at least $\gamma(n)$ crossings in every layout.

```lean
theorem maximum_crossing_number (n : ℕ) (hn : 1 ≤ n) :
    (∀ T : Tanglegram (Fin n), ∃ L : T.Layout,
      L.crossingCount ≤ maximum_crossing_number.answer n) ∧
    ∃ T : Tanglegram (Fin n), ∀ L : T.Layout,
      maximum_crossing_number.answer n ≤ L.crossingCount
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [92 Biology and other natural sciences](../../by-subject/part-03/92-biology-and-other-natural-sciences/README.md). Declared in [FormalConjectures/Arxiv/1709.08119/MaximumTangleCrossingNumber.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1709.08119/MaximumTangleCrossingNumber.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1709.08119/MaximumTangleCrossingNumber.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1709.08119/MaximumTangleCrossingNumber.lean)
- [Anderson et al., *Analogies between the crossing number and the tangle crossing
  number*](https://arxiv.org/abs/1709.08119)
