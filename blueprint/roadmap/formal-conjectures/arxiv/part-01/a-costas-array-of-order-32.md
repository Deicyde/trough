---
declaration: theorem
origin: cited
lean: Arxiv.«1102.5727».costas_array_32
statement: formalized
---

# A Costas array of order 32

> A Costas array is a permutation matrix whose displacement vectors between pairs of dots are
> all distinct. Such arrays encode frequency-hopping radar and sonar signals. Order $32$ is a
> named unresolved case of the existence question.
>
> *References:*
> * K. Drakakis, [Open problems in Costas arrays](https://arxiv.org/abs/1102.5727),
>   Sections 3.2.3 and 4.1, Problem 1.
> * F. Gulec and V. Abolghasemi,
>   [Universal Costas Matrices](https://arxiv.org/abs/2602.03407).
> * [OEIS A008404](https://oeis.org/A008404).

*Quoted from [FormalConjectures/Arxiv/1102.5727/CostasArray32.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1102.5727/CostasArray32.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«1102.5727».costas_array_32`

Open: stated without proof.

> Does a Costas array of order $32$ exist?

```lean
theorem costas_array_32 : ∃ f : Equiv.Perm (Fin 32), IsCostas f
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/1102.5727/CostasArray32.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1102.5727/CostasArray32.lean#L94).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1102.5727/CostasArray32.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1102.5727/CostasArray32.lean)
- [Open problems in Costas arrays](https://arxiv.org/abs/1102.5727)
