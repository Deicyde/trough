---
declaration: theorem
origin: cited
lean: Arxiv.«2408.15611».exists_periodic_golay_pair_106
statement: formalized
---

# Periodic Golay pairs of length 106

> A periodic Golay pair consists of two finite $\{\pm 1\}$-sequences whose periodic
> autocorrelations sum to zero at every nontrivial cyclic shift. Periodic autocorrelation is
> invariant under replacing a shift $s$ by $-s$, so it is enough to check
> $1 \le s \le \lfloor v/2\rfloor$. This is the half-range convention used in the cited paper,
> which previously identified $106$ as the smallest length for which existence was undecided. A
> periodic Golay pair of length $106$ is now known to exist (see `exists_periodic_golay_pair_106`).
>
> *References:*
> - T. Lumsden, I. Kotsireas, and C. Bright,
>   [New Results on Periodic Golay Pairs](https://arxiv.org/abs/2408.15611), 2025.

*Quoted from [FormalConjectures/Arxiv/2408.15611/PeriodicGolayPairs.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2408.15611/PeriodicGolayPairs.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 7 test statements and 2 API statements, counted here but not shown.

## `Arxiv.«2408.15611».exists_periodic_golay_pair_106`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000003&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000003&version=1).

> A periodic Golay pair of length $106$ exists (answering the question from the cited paper, which
> previously identified $106$ as the smallest length for which existence was undecided). At this
> length, the displayed paper definition checks shifts $1,\ldots,53$;
> `is_periodic_golay_pair_iff_half_range` proves that the all-nonzero-shifts predicate used here is
> equivalent.
>
> *Reference:* [New Results on Periodic Golay Pairs](https://arxiv.org/abs/2408.15611)

```lean
theorem exists_periodic_golay_pair_106 :
    ∃ A B : BinarySequence 106, IsPeriodicGolayPair A B
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/2408.15611/PeriodicGolayPairs.lean, line 169](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2408.15611/PeriodicGolayPairs.lean#L169).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2408.15611/PeriodicGolayPairs.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2408.15611/PeriodicGolayPairs.lean)
- [New Results on Periodic Golay Pairs](https://arxiv.org/abs/2408.15611)
