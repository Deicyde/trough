---
declaration: theorem
origin: cited
lean: MercaConjectures.conjecture2_false, MercaConjectures.conjecture2_corrected, MercaConjectures.conjecture3, MercaConjectures.conjecture4_false, MercaConjectures.conjecture5
statement: formalized
proof: formalized
---

# Four conjectures of Merca on divisor-count congruences

> Settles Conjectures 2, 3, 4 and 5 from Merca's 2022 paper on the number of divisors modulo 4. It disproves Conjectures 2 and 4, proves Conjectures 3 and 5, and gives the corrected counting formula for the family B(r, p).

*Quoted from the card [LeanPool/projects/merca-divisor-conjectures.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/merca-divisor-conjectures.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MercaConjectures.conjecture2_false`](https://leanpool.github.io/lean-pool/LeanPool/MercaConjectures/Solution.html#MercaConjectures.conjecture2_false) (theorem; a main declaration), declared in [LeanPool/MercaConjectures/Solution.lean, line 49](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MercaConjectures/Solution.lean#L49): “Merca's printed Conjecture 2 is false at p = 109, and the project supplies a corrected formula for the cardinality of B(1, p).” Its source, as the card gives it: “Merca, Conjecture 2.”
- [`MercaConjectures.conjecture2_corrected`](https://leanpool.github.io/lean-pool/LeanPool/MercaConjectures/Solution.html#MercaConjectures.conjecture2_corrected) (theorem; a main declaration), declared in [LeanPool/MercaConjectures/Solution.lean, line 62](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MercaConjectures/Solution.lean#L62): “For every odd prime p, the cardinality of B(1, p) is (p - 1) / 2 when p is 1 modulo 8 and p - 1 otherwise.” Its source, as the card gives it: “Merca, corrected Conjecture 2.”
- [`MercaConjectures.conjecture3`](https://leanpool.github.io/lean-pool/LeanPool/MercaConjectures/Solution.html#MercaConjectures.conjecture3) (theorem; a main declaration), declared in [LeanPool/MercaConjectures/Solution.lean, line 68](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MercaConjectures/Solution.lean#L68): “For r = 3, 5, 7 and every odd prime p, the cardinality of B(r, p) follows the corresponding modulo-8 formula.” Its source, as the card gives it: “Merca, Conjecture 3.”
- [`MercaConjectures.conjecture4_false`](https://leanpool.github.io/lean-pool/LeanPool/MercaConjectures/Solution.html#MercaConjectures.conjecture4_false) (theorem; a main declaration), declared in [LeanPool/MercaConjectures/Solution.lean, line 75](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MercaConjectures/Solution.lean#L75): “Merca's proposed union characterization fails for each r in {1, 3, 5, 7}.” Its source, as the card gives it: “Merca, Conjecture 4.”
- [`MercaConjectures.conjecture5`](https://leanpool.github.io/lean-pool/LeanPool/MercaConjectures/Solution.html#MercaConjectures.conjecture5) (theorem; a main declaration), declared in [LeanPool/MercaConjectures/Solution.lean, line 101](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MercaConjectures/Solution.lean#L101): “If n is not a triangular number minus a square, then the divisor count of 8n + 1 is divisible by 4.” Its source, as the card gives it: “Merca, Conjecture 5.”

## Project

- Authors: Sohan Bhat.
- Source: *Four conjectures of Merca on the number of divisors modulo 4*, [doi:10.5281/zenodo.25513189](https://doi.org/10.5281/zenodo.25513189).
- Project repository: [sohan-bhat/merca-divisor-conjectures-lean](https://github.com/sohan-bhat/merca-divisor-conjectures-lean), at commit [108c7351](https://github.com/sohan-bhat/merca-divisor-conjectures-lean/tree/108c735117719d8ff08cde78880b7157ffcd9658).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11A25.
- In Lean Pool: [LeanPool/MercaConjectures](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MercaConjectures), from the card [LeanPool/projects/merca-divisor-conjectures.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/merca-divisor-conjectures.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/merca-divisor-conjectures.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/merca-divisor-conjectures.yaml)
- [Lean Pool at e17b2049: LeanPool/MercaConjectures](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MercaConjectures)
