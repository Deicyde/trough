---
declaration: theorem
origin: cited
lean: ChowlaOpus.main_theorem, Erdos510.erdos_510
statement: formalized
proof: formalized
---

# A counterexample to Chowla's cosine conjecture

> Constructs arbitrarily large finite sets of positive integers whose cosine sums stay above any prescribed negative multiple of the square root of their cardinality at every real angle. The proof develops a Mellin transform calculation for a Bessel integral, prime-square Gauss sums, and a discrepancy-based rounding argument with a discrete interpolation bound.

*Quoted from the card [LeanPool/projects/chowla-cosine.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/chowla-cosine.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ChowlaOpus.main_theorem`](https://leanpool.github.io/lean-pool/LeanPool/ChowlaCosine/Main.html#ChowlaOpus.main_theorem) (theorem; a main declaration), declared in [LeanPool/ChowlaCosine/Main.lean, line 72](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ChowlaCosine/Main.lean#L72): “For every positive epsilon and every lower bound on size, there is a finite set of positive integers of at least that size whose cosine sum exceeds minus epsilon times the square root of its cardinality at every real angle. This is the qualitative conclusion of Theorem 1 of the manuscript.” Its source, as the card gives it: “Theorem 1, qualitative conclusion”
- [`Erdos510.erdos_510`](https://leanpool.github.io/lean-pool/LeanPool/ChowlaCosine.html#Erdos510.erdos_510) (theorem; a main declaration), declared in [LeanPool/ChowlaCosine.lean, line 33](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ChowlaCosine.lean#L33): “Refutes the eventual square-root lower bound on cosine-sum depth stated as Erdős Problem 510 in Formal Conjectures.”

## Project

- Authors: Shengtong Zhang.
- Source: *A prime-square counterexample to Chowla's cosine conjecture*, [https://github.com/shengtongz/chowla-cosine-counterexample/blob/23b05e1a1668ee82b595de99a9e870db95adb927/manuscript/chowla_prime_square.pdf](https://github.com/shengtongz/chowla-cosine-counterexample/blob/23b05e1a1668ee82b595de99a9e870db95adb927/manuscript/chowla_prime_square.pdf).
- Project repository: [shengtongz/chowla-cosine-counterexample](https://github.com/shengtongz/chowla-cosine-counterexample), at commit [23b05e1a](https://github.com/shengtongz/chowla-cosine-counterexample/tree/23b05e1a1668ee82b595de99a9e870db95adb927).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 42A05, 11L03, 11K38.
- In Lean Pool: [LeanPool/ChowlaCosine](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ChowlaCosine), from the card [LeanPool/projects/chowla-cosine.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/chowla-cosine.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/chowla-cosine.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/chowla-cosine.yaml)
- [Lean Pool at 96955412: LeanPool/ChowlaCosine](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ChowlaCosine)
