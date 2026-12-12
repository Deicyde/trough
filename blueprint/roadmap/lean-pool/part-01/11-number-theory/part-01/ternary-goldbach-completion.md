---
declaration: theorem
origin: cited
lean: CompletedGoldbach.ternary_goldbach, SmallGoldbach.ProductPrefix564386325504.binaryGoldbachUpTo
statement: formalized
proof: formalized
---

# Completion of the ternary Goldbach formalization

> Proves every odd natural number greater than five is a sum of three primes. The finite certificates prove binary Goldbach through 564,386,325,504. A prime-gap argument and explicit major- and minor-arc estimates combine the finite result with the analytic range. The final specialization uses the pool's proofs of RH and Dirichlet GRH.

*Quoted from the card [LeanPool/projects/ternary-goldbach-completion.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ternary-goldbach-completion.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`CompletedGoldbach.ternary_goldbach`](https://leanpool.github.io/lean-pool/LeanPool/TernaryGoldbachCompletion/CompletedGoldbach.html#CompletedGoldbach.ternary_goldbach) (theorem; a main declaration), declared in [LeanPool/TernaryGoldbachCompletion/CompletedGoldbach.lean, line 22](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TernaryGoldbachCompletion/CompletedGoldbach.lean#L22): “Every odd natural number greater than five is a sum of three primes.” Its source, as the card gives it: “Helfgott’s Main Theorem (p. 2) in The ternary Goldbach conjecture is true (arXiv:1312.7748) gives the statement. The Lean proof follows Glazer's pinned archive and uses the conditional approach of Deshouillers, Effinger, te Riele and Zinoviev (doi:10.1090/S1079-6762-97-00031-0).”
- [`SmallGoldbach.ProductPrefix564386325504.binaryGoldbachUpTo`](https://leanpool.github.io/lean-pool/LeanPool/TernaryGoldbachCompletion/ProductPrefix564386325504.html#SmallGoldbach.ProductPrefix564386325504.binaryGoldbachUpTo) (theorem; a main declaration), declared in [LeanPool/TernaryGoldbachCompletion/ProductPrefix564386325504.lean, line 20](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TernaryGoldbachCompletion/ProductPrefix564386325504.lean#L20): “Every even natural number from four through 564,386,325,504 is a sum of two primes.” Its source, as the card gives it: “The theorem binaryGoldbachUpTo in the pinned upstream certificate chain at https://github.com/elliotglazer/ternary-goldbach/blob/3ca2fcf7e3dd1897ff242d8e482aa7f82abe263b/ProductPrefix564386325504.lean\#L8”

## Project

- Authors: Elliot Glazer.
- Source: *Ternary Goldbach research archive*, [arXiv:1312.7748](https://arxiv.org/abs/1312.7748).
- Project repository: [elliotglazer/ternary-goldbach](https://github.com/elliotglazer/ternary-goldbach), at commit [3ca2fcf7](https://github.com/elliotglazer/ternary-goldbach/tree/3ca2fcf7e3dd1897ff242d8e482aa7f82abe263b).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11P32, 11N05.
- In Lean Pool: [LeanPool/TernaryGoldbachCompletion](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TernaryGoldbachCompletion), from the card [LeanPool/projects/ternary-goldbach-completion.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ternary-goldbach-completion.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/ternary-goldbach-completion.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ternary-goldbach-completion.yaml)
- [Lean Pool at 96955412: LeanPool/TernaryGoldbachCompletion](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TernaryGoldbachCompletion)
