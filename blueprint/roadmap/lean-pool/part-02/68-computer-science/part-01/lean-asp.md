---
declaration: theorem
origin: cited
lean: LeanASP.stable_iff_minimal_reduct, LeanASP.stable_iff_sat_completion_of_tight, LeanASP.stable_iff_sat_completion_strictLoops, LeanASP.equilibrium_iff_stable, LeanASP.stronglyEquiv_iff_htEquiv, LeanASP.splitting_theorem
statement: formalized
proof: formalized
---

# LeanASP executable answer set semantics

> Formalizes finite normal logic programs with executable reducts, stable-model enumeration, Clark completion, positive dependency graphs, here-and-there models, and modular evaluation. It also supplies disjunctive programs, finite grounding, aggregates, and checked derivation certificates.

*Quoted from the card [LeanPool/projects/lean-asp.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lean-asp.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanASP.stable_iff_minimal_reduct`](https://leanpool.github.io/lean-pool/LeanPool/LeanASP/Theorems.html#LeanASP.stable_iff_minimal_reduct) (theorem; a main declaration), declared in [LeanPool/LeanASP/Theorems.lean, line 814](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LeanASP/Theorems.lean#L814): “An interpretation is stable exactly when it is a subset-minimal model of its reduct.” Its source, as the card gives it: “Higuera Ruiz, section 3, Gelfond–Lifschitz characterization.”
- [`LeanASP.stable_iff_sat_completion_of_tight`](https://leanpool.github.io/lean-pool/LeanPool/LeanASP/Formula.html#LeanASP.stable_iff_sat_completion_of_tight) (theorem; a main declaration), declared in [LeanPool/LeanASP/Formula.lean, line 216](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LeanASP/Formula.lean#L216): “On tight normal programs, stable models are exactly the models of the Clark completion within the program's atoms.” Its source, as the card gives it: “Higuera Ruiz, section 3, Fages' theorem.”
- [`LeanASP.stable_iff_sat_completion_strictLoops`](https://leanpool.github.io/lean-pool/LeanPool/LeanASP/Dependency.html#LeanASP.stable_iff_sat_completion_strictLoops) (theorem; a main declaration), declared in [LeanPool/LeanASP/Dependency.lean, line 478](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LeanASP/Dependency.lean#L478): “Stable models are exactly the models of the completion and all loop formulas for genuine positive dependency loops, within the program's atoms.” Its source, as the card gives it: “Higuera Ruiz, section 3, Lin–Zhao theorem.”
- [`LeanASP.equilibrium_iff_stable`](https://leanpool.github.io/lean-pool/LeanPool/LeanASP/HT.html#LeanASP.equilibrium_iff_stable) (theorem; a main declaration), declared in [LeanPool/LeanASP/HT.lean, line 275](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LeanASP/HT.lean#L275): “Equilibrium models of the propositional translation are exactly the stable models of the program.” Its source, as the card gives it: “Higuera Ruiz, section 3, Pearce equilibrium characterization.”
- [`LeanASP.stronglyEquiv_iff_htEquiv`](https://leanpool.github.io/lean-pool/LeanPool/LeanASP/StrongEquivalence.html#LeanASP.stronglyEquiv_iff_htEquiv) (theorem; a main declaration), declared in [LeanPool/LeanASP/StrongEquivalence.lean, line 172](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LeanASP/StrongEquivalence.lean#L172): “Two finite propositional theories have the same finite equilibrium models under every finite common extension exactly when they have the same here-and-there models with finitely many true atoms in each world.” Its source, as the card gives it: “Higuera Ruiz, section 3, Lifschitz–Pearce–Valverde theorem.”
- [`LeanASP.splitting_theorem`](https://leanpool.github.io/lean-pool/LeanPool/LeanASP/Modularity.html#LeanASP.splitting_theorem) (theorem; a main declaration), declared in [LeanPool/LeanASP/Modularity.lean, line 388](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LeanASP/Modularity.lean#L388): “Stability of a normal program relative to a splitting set decomposes into stability of the bottom and stability of the partially evaluated top.” Its source, as the card gives it: “Higuera Ruiz, section 3, Lifschitz–Turner theorem.”

## Project

- Authors: Nelson Higuera Ruiz.
- Source: *LeanASP: An Executable and Cross-Checked Formalisation of the Stable-Model Semantics in Lean 4*, [arXiv:2612.15324](https://arxiv.org/abs/2612.15324).
- Project repository: [pudumagico/LeanASP](https://github.com/pudumagico/LeanASP), at commit [0a94fa92](https://github.com/pudumagico/LeanASP/tree/0a94fa9240f92027de5a1b71a0a95cbcb5145a49).
- Provenance: mix, which in Lean Pool's terms means people and AI “both contributed substantially” to its Lean proofs.
- License: Apache-2.0.
- MSC2020: 68N17, 03B70.
- In Lean Pool: [LeanPool/LeanASP](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LeanASP), from the card [LeanPool/projects/lean-asp.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lean-asp.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/lean-asp.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lean-asp.yaml)
- [Lean Pool at 8288221d: LeanPool/LeanASP](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LeanASP)
