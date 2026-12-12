---
declaration: theorem
origin: cited
lean: RefactorableNumber.infinitely_many_consecutive_refactorable_pairs, RefactorableNumber.exists_consecutive_refactorable_gt, RefactorablePairs.exists_simultaneous_squarefree
statement: formalized
proof: formalized
---

# Infinitely many consecutive refactorable numbers

> For every bound there are consecutive positive integers above it whose divisor counts divide the respective integers. The proof combines a Chinese remainder construction, a squarefree sieve for three linear forms, and bounds on the number of distinct prime factors.

*Quoted from the card [LeanPool/projects/refactorable-pairs.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/refactorable-pairs.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`RefactorableNumber.infinitely_many_consecutive_refactorable_pairs`](https://leanpool.github.io/lean-pool/LeanPool/RefactorablePairs/Main.html#RefactorableNumber.infinitely_many_consecutive_refactorable_pairs) (theorem; a main declaration), declared in [LeanPool/RefactorablePairs/Main.lean, line 483](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RefactorablePairs/Main.lean#L483): “Infinitely many positive integers n satisfy that the divisor counts of n and n + 1 divide n and n + 1, respectively.” Its source, as the card gives it: “Colton, Refactorable Numbers (1999), Conjecture 2 (statement), November 28 Left to Solve proof by MrSeizy, November 29 shorter proof by Cameron Lyons, and the imported December release v1.0.0, README headline theorems.”
- [`RefactorableNumber.exists_consecutive_refactorable_gt`](https://leanpool.github.io/lean-pool/LeanPool/RefactorablePairs/Main.html#RefactorableNumber.exists_consecutive_refactorable_gt) (theorem; a main declaration), declared in [LeanPool/RefactorablePairs/Main.lean, line 475](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RefactorablePairs/Main.lean#L475): “For every natural-number bound r there is a consecutive refactorable pair whose smaller member exceeds r.” Its source, as the card gives it: “Upstream release v1.0.0, README headline theorems.”
- [`RefactorablePairs.exists_simultaneous_squarefree`](https://leanpool.github.io/lean-pool/LeanPool/RefactorablePairs/SquarefreeSieve.html#RefactorablePairs.exists_simultaneous_squarefree) (theorem; a main declaration), declared in [LeanPool/RefactorablePairs/SquarefreeSieve.lean, line 242](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RefactorablePairs/SquarefreeSieve.lean#L242): “Three natural affine forms attain squarefree values at the same parameter in [1,T] if all their values there are below Q² and avoid the primes 2 and 3, all three slopes are coprime to primes at least 5, and T ≥ max(1, 24 Q).” Its source, as the card gives it: “Upstream release v1.0.0, README section on the squarefree sieve and RefactorablePairs/SquarefreeSieve.lean. The earlier Left to Solve proof applies a related square-divisor count to its own CRT progression.”

## Project

- Authors: Nakamoto Umaru.
- Source: *An Elementary Proof of Colton's Conjecture 2*, [doi:10.5281/zenodo.24852842](https://doi.org/10.5281/zenodo.24852842).
- Project repository: [hhmm-umr/consecutive-refactorable-numbers](https://github.com/hhmm-umr/consecutive-refactorable-numbers), at commit [7ac11bf9](https://github.com/hhmm-umr/consecutive-refactorable-numbers/tree/7ac11bf9156f2e0a49d935a27113a74bd483872a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11A25, 11N36, 11B83.
- In Lean Pool: [LeanPool/RefactorablePairs](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RefactorablePairs), from the card [LeanPool/projects/refactorable-pairs.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/refactorable-pairs.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/refactorable-pairs.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/refactorable-pairs.yaml)
- [Lean Pool at 96955412: LeanPool/RefactorablePairs](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RefactorablePairs)
