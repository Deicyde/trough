---
declaration: theorem
origin: cited
lean: SixthSombor.StatementCheck.connected_problem, SixthSombor.maximum, SixthSombor.unique_maximizer, SixthSombor.minimum, SixthSombor.small_order
statement: formalized
proof: formalized
---

# The maximum sixth Sombor index at fixed order

> Determines the maximum sixth Sombor index over all finite simple graphs of each order at least three. The unique maximizer up to graph isomorphism is a complete split graph, whose hub count maximizes an explicit function of one integer. The development also proves the connected minimum and resolves the smaller orders.

*Quoted from the card [LeanPool/projects/sixth-sombor-extremum.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sixth-sombor-extremum.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SixthSombor.StatementCheck.connected_problem`](https://leanpool.github.io/lean-pool/LeanPool/SixthSombor/StatementCheck.html#SixthSombor.StatementCheck.connected_problem) (theorem; a main declaration), declared in [LeanPool/SixthSombor/StatementCheck.lean, line 37](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SixthSombor/StatementCheck.lean#L37): “For each finite vertex set of order at least three, there is a unique maximizing hub count for the explicit sixth Sombor value. A connected graph attains the value, and every connected maximizer is a complete split graph with that hub count.” Its source, as the card gives it: “Upstream StatementCheck.lean and Proof.md answer the sixth-index maximum in Tang, Li and Deng's Problem 3 for orders at least three.”
- [`SixthSombor.maximum`](https://leanpool.github.io/lean-pool/LeanPool/SixthSombor/Main.html#SixthSombor.maximum) (theorem; a main declaration), declared in [LeanPool/SixthSombor/Main.lean, line 70](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SixthSombor/Main.lean#L70): “The same sharp bound holds over all simple graphs on the given finite vertex set, with equality exactly for complete split graphs of the maximizing hub count.” Its source, as the card gives it: “Upstream Sixth.maximum.”
- [`SixthSombor.unique_maximizer`](https://leanpool.github.io/lean-pool/LeanPool/SixthSombor/Main.html#SixthSombor.unique_maximizer) (theorem; a main declaration), declared in [LeanPool/SixthSombor/Main.lean, line 102](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SixthSombor/Main.lean#L102): “Two graphs of the same order at least three whose sixth index dominates that of all connected competitors are isomorphic.” Its source, as the card gives it: “Upstream Sixth.unique_maximizer.”
- [`SixthSombor.minimum`](https://leanpool.github.io/lean-pool/LeanPool/SixthSombor/Main.html#SixthSombor.minimum) (theorem; a main declaration), declared in [LeanPool/SixthSombor/Main.lean, line 116](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SixthSombor/Main.lean#L116): “For a finite connected simple graph the sixth index is nonnegative, and it vanishes exactly when all vertex degrees agree.” Its source, as the card gives it: “Upstream Sixth.minimum extends Ali et al., Lemma 2, from connected graphs of order at least three to connected graphs of orders one and two.”
- [`SixthSombor.small_order`](https://leanpool.github.io/lean-pool/LeanPool/SixthSombor/Main.html#SixthSombor.small_order) (theorem; a main declaration), declared in [LeanPool/SixthSombor/Main.lean, line 128](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SixthSombor/Main.lean#L128): “Every simple graph on at most two vertices has sixth index zero.” Its source, as the card gives it: “Upstream Sixth.small_order.”

## Project

- Authors: Vova Osmuk.
- Source: *The maximum sixth Sombor index at fixed order*.
- Project repository: [volodimier/sixth-sombor-proof](https://github.com/volodimier/sixth-sombor-proof), at commit [f1381ef1](https://github.com/volodimier/sixth-sombor-proof/tree/f1381ef1ccb1550dfb65054f741402d3fc70e0f7).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C35, 05C92.
- In Lean Pool: [LeanPool/SixthSombor](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SixthSombor), from the card [LeanPool/projects/sixth-sombor-extremum.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sixth-sombor-extremum.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/sixth-sombor-extremum.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sixth-sombor-extremum.yaml)
- [Lean Pool at e17b2049: LeanPool/SixthSombor](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SixthSombor)
