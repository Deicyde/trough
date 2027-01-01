---
declaration: theorem
origin: cited
lean: MaxInd.upperBound, MaxInd.attainment, MaxInd.exactOrders, MaxInd.belowFortyFive, MaxInd.firstExample, MaxInd.atFortyFive
statement: formalized
proof: formalized
---

# A sharp bound for independent domination after deleting maximum-degree vertices

> For finite simple graphs whose maximum-degree vertices form an independent set M with α(G−M) = 2, the independent domination number is at most 2 + 3n/128. Connected examples attain equality exactly at the positive multiples of 384. The first order with independent domination number above two in this class is 45. The order-45 witness was previously known.

*Quoted from the card [LeanPool/projects/independent-domination-extremal.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/independent-domination-extremal.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MaxInd.upperBound`](https://leanpool.github.io/lean-pool/LeanPool/IndependentDominationExtremal.html#MaxInd.upperBound) (theorem; a main declaration), declared in [LeanPool/IndependentDominationExtremal.lean, line 53](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/IndependentDominationExtremal.lean#L53): “For every finite simple graph of order n whose maximum-degree vertices form an independent set M with α(G−M) = 2, the independent domination number satisfies 128 i(G) ≤ 256 + 3n.” Its source, as the card gives it: “https://github.com/Ranbaixin/independent-domination-extremal/blob/dfbc8ee169ab9a63dde2703e1d07599f165ab631/Solution.lean (MaxInd.upperBound)”
- [`MaxInd.attainment`](https://leanpool.github.io/lean-pool/LeanPool/IndependentDominationExtremal.html#MaxInd.attainment) (theorem; a main declaration), declared in [LeanPool/IndependentDominationExtremal.lean, line 62](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/IndependentDominationExtremal.lean#L62): “For each positive t, a connected simple graph with independent maximum-degree set M and α(G−M) = 2 has order 384t and independent domination number 9t + 2.” Its source, as the card gives it: “https://github.com/Ranbaixin/independent-domination-extremal/blob/dfbc8ee169ab9a63dde2703e1d07599f165ab631/Solution.lean (MaxInd.attainment)”
- [`MaxInd.exactOrders`](https://leanpool.github.io/lean-pool/LeanPool/IndependentDominationExtremal.html#MaxInd.exactOrders) (theorem; a main declaration), declared in [LeanPool/IndependentDominationExtremal.lean, line 71](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/IndependentDominationExtremal.lean#L71): “For a positive order n, a connected simple graph with independent maximum-degree set M and α(G−M) = 2 can attain 128 i(G) = 256 + 3n if and only if 384 divides n.” Its source, as the card gives it: “https://github.com/Ranbaixin/independent-domination-extremal/blob/dfbc8ee169ab9a63dde2703e1d07599f165ab631/Solution.lean (MaxInd.exactOrders)”
- [`MaxInd.belowFortyFive`](https://leanpool.github.io/lean-pool/LeanPool/IndependentDominationExtremal.html#MaxInd.belowFortyFive) (theorem; a main declaration), declared in [LeanPool/IndependentDominationExtremal.lean, line 80](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/IndependentDominationExtremal.lean#L80): “At order at most 44, every simple graph with independent maximum-degree set M and α(G−M) = 2 has an independent dominating set of size at most two.” Its source, as the card gives it: “https://github.com/Ranbaixin/independent-domination-extremal/blob/dfbc8ee169ab9a63dde2703e1d07599f165ab631/Solution.lean (MaxInd.belowFortyFive)”
- [`MaxInd.firstExample`](https://leanpool.github.io/lean-pool/LeanPool/IndependentDominationExtremal.html#MaxInd.firstExample) (theorem; a main declaration), declared in [LeanPool/IndependentDominationExtremal.lean, line 90](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/IndependentDominationExtremal.lean#L90): “The known two-clique construction yields a connected graph of order 45 with independent maximum-degree set M and α(G−M) = 2, with independent domination number three.” Its source, as the card gives it: “https://github.com/Ranbaixin/independent-domination-extremal/blob/dfbc8ee169ab9a63dde2703e1d07599f165ab631/Solution.lean (MaxInd.firstExample)”
- [`MaxInd.atFortyFive`](https://leanpool.github.io/lean-pool/LeanPool/IndependentDominationExtremal.html#MaxInd.atFortyFive) (theorem; a main declaration), declared in [LeanPool/IndependentDominationExtremal.lean, line 101](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/IndependentDominationExtremal.lean#L101): “For a simple graph of order 45 with independent maximum-degree set M and α(G−M) = 2, if i(G) ≥ 3 then |M| = 9 and the maximum degree is 24.” Its source, as the card gives it: “https://github.com/Ranbaixin/independent-domination-extremal/blob/dfbc8ee169ab9a63dde2703e1d07599f165ab631/Solution.lean (MaxInd.atFortyFive)”

## Project

- Authors: Ran Baixin.
- Source: *A sharp bound for independent domination after deleting maximum-degree vertices*.
- Project repository: [Ranbaixin/independent-domination-extremal](https://github.com/Ranbaixin/independent-domination-extremal), at commit [dfbc8ee1](https://github.com/Ranbaixin/independent-domination-extremal/tree/dfbc8ee169ab9a63dde2703e1d07599f165ab631).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C69, 05C35.
- In Lean Pool: [LeanPool/IndependentDominationExtremal](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/IndependentDominationExtremal), from the card [LeanPool/projects/independent-domination-extremal.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/independent-domination-extremal.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/independent-domination-extremal.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/independent-domination-extremal.yaml)
- [Lean Pool at e17b2049: LeanPool/IndependentDominationExtremal](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/IndependentDominationExtremal)
