---
declaration: theorem
origin: cited
lean: LeanPool.DiscreteCombesThomas.sum_sq_exp_mul_le, LeanPool.DiscreteCombesThomas.abs_le_of_combesThomas
statement: formalized
proof: formalized
---

# A discrete Combes–Thomas estimate

> Proves the Combes–Thomas exponential-weight estimate on a finite weighted graph. Take symmetric nonnegative conductances with total conductance at most Λ at each vertex, a nonnegative killing term k and a mass m > 0. If u solves m u + k u + Σ_y a(·,y)(u − u(y)) = f and ψ changes by at most 1 along every edge, then Σ (e^{μψ} u)² ≤ (2/m)² Σ (e^{μψ} f)² for every μ ≥ 0 with Λ (cosh μ − 1) ≤ m/2. A pointwise bound |u(x)| ≤ (2/m) e^{−μψ(x)} ‖e^{μψ} f‖₂ follows. For m ≥ 0 and Λ > 0, a supporting lemma uses Mathlib's inverse-cosh identity to verify the sufficient rate inequality for μ = arcosh(1 + m/(2Λ)). Both graph bounds apply to that rate when m > 0.

*Quoted from the card [LeanPool/projects/discrete-combes-thomas.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/discrete-combes-thomas.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanPool.DiscreteCombesThomas.sum_sq_exp_mul_le`](https://leanpool.github.io/lean-pool/LeanPool/DiscreteCombesThomas.html#LeanPool.DiscreteCombesThomas.sum_sq_exp_mul_le) (theorem; a main declaration), declared in [LeanPool/DiscreteCombesThomas.lean, line 115](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/DiscreteCombesThomas.lean#L115): “Let V be a finite set, a symmetric nonnegative conductances on V with Σ_y a(x,y) ≤ Λ for every x, k ≥ 0 and m > 0. Let ψ satisfy |ψ(x) − ψ(y)| ≤ 1 whenever a(x,y) ≠ 0, and μ ≥ 0 satisfy Λ (cosh μ − 1) ≤ m/2. If m u(x) + k(x) u(x) + Σ_y a(x,y)(u(x) − u(y)) = f(x) for every x, then Σ_x (e^{μψ(x)} u(x))² ≤ (2/m)² Σ_x (e^{μψ(x)} f(x))².” Its source, as the card gives it: “The finite-graph energy argument uses the exponential weights of Combes–Thomas (1973). For a related weighted-graph resolvent estimate, see Abdul-Rahman, Fischbacher, and Stolz, Proposition 3.1. https://arxiv.org/pdf/1907.11420v2\#page=11”
- [`LeanPool.DiscreteCombesThomas.abs_le_of_combesThomas`](https://leanpool.github.io/lean-pool/LeanPool/DiscreteCombesThomas.html#LeanPool.DiscreteCombesThomas.abs_le_of_combesThomas) (theorem; a main declaration), declared in [LeanPool/DiscreteCombesThomas.lean, line 220](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/DiscreteCombesThomas.lean#L220): “Under the same hypotheses, |u(x)| ≤ (2/m) e^{−μψ(x)} (Σ_y (e^{μψ(y)} f(y))²)^{1/2} for every vertex x.” Its source, as the card gives it: “Pointwise consequence of the formalized finite-graph weighted estimate. A related operator resolvent bound is Proposition 3.1 of Abdul-Rahman, Fischbacher, and Stolz. https://arxiv.org/pdf/1907.11420v2\#page=11”

## Project

- Authors: Michel Hua.
- Source: *Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators* by Jean-Michel Combes, Lawrence Thomas, [doi:10.1007/BF01646473](https://doi.org/10.1007/BF01646473).
- Mathematical source, as the card gives it: “Combes and Thomas (1973) is the historical source for the exponential-weight method. Abdul-Rahman, Fischbacher, and Stolz, Entanglement bounds in the XXZ quantum spin chain, Proposition 3.1, gives a related weighted-graph resolvent estimate under different operator assumptions. The Lean results treat a finite graph with positive mass and nonnegative killing, and use an edgewise Lipschitz weight and a sufficient cosh rate inequality. https://arxiv.org/pdf/1907.11420v2\#page=11”.
- Project repository: [mycaule/lean-pool](https://github.com/mycaule/lean-pool).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 35J10, 05C50, 47B39.
- In Lean Pool: [LeanPool/DiscreteCombesThomas](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/DiscreteCombesThomas), from the card [LeanPool/projects/discrete-combes-thomas.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/discrete-combes-thomas.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/discrete-combes-thomas.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/discrete-combes-thomas.yaml)
- [Lean Pool at 8288221d: LeanPool/DiscreteCombesThomas](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/DiscreteCombesThomas)
