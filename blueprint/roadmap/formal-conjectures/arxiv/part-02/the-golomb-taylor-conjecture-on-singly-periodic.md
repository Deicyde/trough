---
declaration: theorem
origin: cited
lean: Arxiv.«2210.16661».golomb_taylor_conjecture
statement: formalized
---

# The Golomb–Taylor conjecture on singly periodic Costas sequences

> In a Costas permutation the signed differences at each positive lag are distinct. Golomb and
> Taylor conjecture that all cyclic rotations remain Costas precisely for the permutations
> obtained by the Welch construction. Only the positions rotate. The differences between symbols
> are ordinary integers.
>
> *Reference:* I. Rubio and J. Torres,
> [Circular Costas maps](https://arxiv.org/abs/2210.16661),
> Definition 1, Proposition 2 and Conjecture 3.

*Quoted from [FormalConjectures/Arxiv/2210.16661/PeriodicCostas.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2210.16661/PeriodicCostas.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2210.16661».golomb_taylor_conjecture`

Open: stated without proof.

> Conjecture 3. A positive-length Costas sequence is singly periodic if and only if it is
> a Welch sequence.

```lean
theorem golomb_taylor_conjecture {n : ℕ} [NeZero n] (f : Equiv.Perm (Fin n))
    (hf : IsCostas f) : IsSinglyPeriodic f ↔ IsWelch f
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/2210.16661/PeriodicCostas.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2210.16661/PeriodicCostas.lean#L95).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2210.16661/PeriodicCostas.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2210.16661/PeriodicCostas.lean)
- [Circular Costas maps](https://arxiv.org/abs/2210.16661)
