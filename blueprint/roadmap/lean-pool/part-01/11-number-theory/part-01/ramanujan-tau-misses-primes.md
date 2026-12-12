---
declaration: theorem
origin: cited
lean: main_theorem, reduction_lemma, abc_bound_E2, abc_bound_E4
statement: formalized
proof: formalized
---

# ABC and Proposition54 imply that Ramanujan's tau function misses almost all primes

> Formalizes the proof, conditional on the ABC conjecture and on the hypothesis Proposition54, that Ramanujan's tau function takes prime values only rarely. Proposition54 is assumed, not proved. It combines the sharper N^{1/2} form of the prime count in Xiong's Proposition 5.4 with the absence of values of absolute value at most N at sufficiently large even powers of primes.

*Quoted from the card [LeanPool/projects/ramanujan-tau-misses-primes.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ramanujan-tau-misses-primes.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`main_theorem`](https://leanpool.github.io/lean-pool/LeanPool/RamanujanTauMissesPrimes/Solution.html#main_theorem) (theorem; a main declaration), declared in [LeanPool/RamanujanTauMissesPrimes/Solution.lean, line 5357](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RamanujanTauMissesPrimes/Solution.lean#L5357): “For any function satisfying the properties of tau recorded in RamanujanTau (Hecke multiplicativity and recurrence, the parity criterion, Deligne's bound and the non-unit property), the ABC conjecture together with the hypothesis Proposition54 implies that the number of primes ℓ ≤ X with |τ(n)| = ℓ for some n is O(X^{13/22}), so tau misses almost all primes. Proposition54 is assumed and not proved. For all sufficiently large N it has two clauses. First, there is one constant C, independent of N and k, such that for each k with 3 ≤ k < log N / (2 log 2), at most C N^{1/2} signed odd primes of absolute value at most N have the form τ(p^{2k}) with p prime (the sharper form of Xiong's Proposition 5.4). Second, for each k ≥ log N / (2 log 2), no τ(p^{2k}) with p prime has absolute value at most N.”
- [`reduction_lemma`](https://leanpool.github.io/lean-pool/LeanPool/RamanujanTauMissesPrimes/Solution.html#reduction_lemma) (theorem; a main declaration), declared in [LeanPool/RamanujanTauMissesPrimes/Solution.lean, line 3974](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RamanujanTauMissesPrimes/Solution.lean#L3974): “Assuming ABC and both clauses of Proposition54, bounds the prime-value count S(X), for all sufficiently large X, by a constant times X^{1/2} log X + X^{13/22} + X^{6/11} + E2(X) + E4(X).”
- [`abc_bound_E2`](https://leanpool.github.io/lean-pool/LeanPool/RamanujanTauMissesPrimes/Solution.html#abc_bound_E2) (theorem; a main declaration), declared in [LeanPool/RamanujanTauMissesPrimes/Solution.lean, line 5091](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RamanujanTauMissesPrimes/Solution.lean#L5091): “Assuming ABC, for every η > 0 the number E2(X) of pairs (x, y), with x a positive integer and y an integer, such that x > X^{2/11} and 1 ≤ |x^11 - y^2| ≤ X is O(X^{4/9 + η}).”
- [`abc_bound_E4`](https://leanpool.github.io/lean-pool/LeanPool/RamanujanTauMissesPrimes/Solution.html#abc_bound_E4) (theorem; a main declaration), declared in [LeanPool/RamanujanTauMissesPrimes/Solution.lean, line 5296](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RamanujanTauMissesPrimes/Solution.lean#L5296): “Assuming ABC, for every η > 0 the number E4(X) of pairs (x, u), with x a positive integer and u an integer, such that x > X^{1/11} and 1 ≤ |u^2 - 5 x^22| ≤ 4X is O(X^{1/5 + η}).”

## Project

- Authors: Evan Chen, Kenny Lau, Ken Ono, Jujian Zhang.
- Source: [arXiv:2603.29970](https://arxiv.org/abs/2603.29970).
- Project repository: [AxiomMath/ramanujan-tau-misses-primes](https://github.com/AxiomMath/ramanujan-tau-misses-primes).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0, keeping its copyright line: “Copyright (c) 2026 Axiom Math”.
- MSC2020: 11F30, 11N05.
- In Lean Pool: [LeanPool/RamanujanTauMissesPrimes](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RamanujanTauMissesPrimes), from the card [LeanPool/projects/ramanujan-tau-misses-primes.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ramanujan-tau-misses-primes.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/ramanujan-tau-misses-primes.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ramanujan-tau-misses-primes.yaml)
- [Lean Pool at 96955412: LeanPool/RamanujanTauMissesPrimes](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RamanujanTauMissesPrimes)
