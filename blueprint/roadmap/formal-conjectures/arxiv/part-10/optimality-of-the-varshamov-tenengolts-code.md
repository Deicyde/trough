---
declaration: theorem
origin: cited
lean: Arxiv.«math.0207197».vtZero_optimal
statement: formalized
---

# Optimality of the Varshamov–Tenengolts code

> The code $VT_0(n)$ consists of the binary words of length $n$ whose sum of positions
> occupied by ones is divisible by $n+1$. Sloane conjectures that it is a largest binary
> code of its length that corrects a single deletion at an unknown position.
>
> * [N. J. A. Sloane, *On Single-Deletion-Correcting Codes*](https://arxiv.org/abs/math/0207197),
>   Definitions 1.1 and 2.1 and Conjecture 2.6.
> * [K. Nakasho, M. Hagiwara, A. Anderson and J. B. Nation](https://arxiv.org/abs/2309.14736)
>   establish optimality at length eleven.

*Quoted from [FormalConjectures/Arxiv/math.0207197/VTOptimality.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/math.0207197/VTOptimality.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«math.0207197».vtZero_optimal`

Open: stated without proof.

> Sloane's Conjecture 2.6. For every $n$, $VT_0(n)$ corrects a single deletion and
> has at least as many words as every binary code of length $n$ with this property.

```lean
theorem vtZero_optimal (n : ℕ) :
    CorrectsSingleDeletion (vtZero n) ∧
      ∀ C : Finset (Fin n → Bool), CorrectsSingleDeletion C → C.card ≤ (vtZero n).card
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/math.0207197/VTOptimality.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/math.0207197/VTOptimality.lean#L88).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/math.0207197/VTOptimality.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/math.0207197/VTOptimality.lean)
