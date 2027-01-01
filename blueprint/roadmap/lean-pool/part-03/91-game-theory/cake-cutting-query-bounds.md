---
declaration: theorem
origin: cited
lean: Cake.three_agents_six, Cake.combined_lower_bound, Cake.selfridge_conway, Cake.dubins_spanier
statement: formalized
proof: formalized
---

# Query lower bounds for envy-free cake cutting

> Every successful run of a correct deterministic Robertson–Webb interval-query protocol on uniform valuations uses at least six queries for three agents. The development models arbitrary measurable pieces, proves a lower bound of two queries per agent for three or more agents, and formalizes the Selfridge–Conway and Dubins–Spanier existence results.

*Quoted from the card [LeanPool/projects/cake-cutting-query-bounds.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/cake-cutting-query-bounds.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Cake.three_agents_six`](https://leanpool.github.io/lean-pool/LeanPool/CakeCutting/ThreeAgents.html#Cake.three_agents_six) (theorem; a main declaration), declared in [LeanPool/CakeCutting/ThreeAgents.lean, line 172](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CakeCutting/ThreeAgents.lean#L172): “Every completed uniform-profile run of a correct three-agent interval-query protocol uses at least six queries.” Its source, as the card gives it: “Section 7 and Lean artifact declaration Cake.three_agents_six”
- [`Cake.combined_lower_bound`](https://leanpool.github.io/lean-pool/LeanPool/CakeCutting/ThreeAgents.html#Cake.combined_lower_bound) (theorem; a main declaration), declared in [LeanPool/CakeCutting/ThreeAgents.lean, line 185](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CakeCutting/ThreeAgents.lean#L185): “For n at least three, every such uniform-profile run uses at least n times the maximum of two and the floor of n divided by two.” Its source, as the card gives it: “Coacci, Sections 6–7. The boundary count uses Aziz et al., Lemmas 4.2–4.3 and Proposition 4.4.”
- [`Cake.selfridge_conway`](https://leanpool.github.io/lean-pool/LeanPool/CakeCutting/SelfridgeConway.html#Cake.selfridge_conway) (theorem; a main declaration), declared in [LeanPool/CakeCutting/SelfridgeConway.lean, line 190](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CakeCutting/SelfridgeConway.lean#L190): “Every three-agent valuation profile admits an envy-free allocation by the Selfridge–Conway construction.” Its source, as the card gives it: “Coacci, Theorem 6 for existence. The pinned Lean artifact's Cake.stage_one and Cake.stage_two give the construction. Stage one compares both pieces in agent 0's valuation, including all the trimmings in the trimmed recipient's piece.”
- [`Cake.dubins_spanier`](https://leanpool.github.io/lean-pool/LeanPool/CakeCutting/DubinsSpanier.html#Cake.dubins_spanier) (theorem; a main declaration), declared in [LeanPool/CakeCutting/DubinsSpanier.lean, line 147](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CakeCutting/DubinsSpanier.lean#L147): “Every positive finite number of agents admits a proportional allocation for any profile of atomless valuations.” Its source, as the card gives it: “Section 3 and Dubins and Spanier, How to cut a cake fairly (1961).”

## Project

- Authors: Lorenzo Coacci.
- Source: *Three Agents Need Six Queries: A Machine-Checked Lower Bound for Envy-Free Cake Cutting*, [https://hexagonmath.org/2612.02773v1](https://hexagonmath.org/2612.02773v1), [paper](https://hexagonmath.org/pdf/2612.02773v1).
- Project repository: [lollococce/lean-envy-free-cake-cutting](https://github.com/lollococce/lean-envy-free-cake-cutting), at commit [fa71822d](https://github.com/lollococce/lean-envy-free-cake-cutting/tree/fa71822dfe0b6d3df6096e31ae36388138dd1975).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “The acknowledgments credit AI agents with writing the Lean code at Lorenzo Coacci's direction.”
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 91B32, 68Q17.
- In Lean Pool: [LeanPool/CakeCutting](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CakeCutting), from the card [LeanPool/projects/cake-cutting-query-bounds.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/cake-cutting-query-bounds.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/cake-cutting-query-bounds.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/cake-cutting-query-bounds.yaml)
- [Lean Pool at e17b2049: LeanPool/CakeCutting](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CakeCutting)
