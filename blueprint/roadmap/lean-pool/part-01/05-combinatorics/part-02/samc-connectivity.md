---
declaration: theorem
origin: cited
lean: Samc.thm_samc_connected
statement: formalized
proof: formalized
---

# Finite-swap connectivity of fully packed polymer configurations

> Proves that legal endpoint swaps connect fully packed states with a fixed positive number of paths on a finite connected bipartite graph admitting a spanning two-factor with long cycles. Develops graph lemmas for completion, gap transport, edge replacement, and maximal neighborhoods.

*Quoted from the card [LeanPool/projects/samc-connectivity.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/samc-connectivity.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Samc.thm_samc_connected`](https://leanpool.github.io/lean-pool/LeanPool/Samc/Connected.html#Samc.thm_samc_connected) (theorem; a main declaration), declared in [LeanPool/Samc/Connected.lean, line 51](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Samc/Connected.lean#L51): “On a finite simple connected bipartite graph with a spanning two-factor whose cycles have length greater than twice the positive path count, any two fully packed configurations with that path count are joined by a finite sequence of legal endpoint edge swaps.” Its source, as the card gives it: “Cantarella and Nelson, arXiv:2612.17966, Theorem 1.1.”

## Project

- Authors: Jason Cantarella, Seth Nelson.
- Source: *Ergodicity of the SAMC Sampler for Fully Packed Chain-Ring Polymer Melts*, [arXiv:2612.17966](https://arxiv.org/abs/2612.17966).
- Project repository: [designbynumbers/samc-lean](https://github.com/designbynumbers/samc-lean), at commit [9d483f18](https://github.com/designbynumbers/samc-lean/tree/9d483f18ec6df1595962c852909d56b33903a0d9).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “The authors credit Claude Fable 5.2 for the initial Lean development and OpenAI Codex for proof completion and repairs. Jason Cantarella directed the work and reviewed the main statement and its definitions.”
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C38, 05C70.
- In Lean Pool: [LeanPool/Samc](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Samc), from the card [LeanPool/projects/samc-connectivity.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/samc-connectivity.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/samc-connectivity.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/samc-connectivity.yaml)
- [Lean Pool at 8288221d: LeanPool/Samc](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Samc)
