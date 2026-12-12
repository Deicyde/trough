---
declaration: theorem
origin: cited
lean: Zeno.zeno_limit, Zeno.norm_zeno_operator_sub_le, Zeno.tendsto_zeno_operator, Zeno.quantum_zeno, Zeno.tendsto_survival_density
statement: formalized
proof: formalized
---

# Quantum Zeno dynamics for bounded generators

> Repeated compression of small exponential steps converges in a complete normed algebra for any idempotent. Contractive idempotents admit an explicit inverse-step-count error bound. The product formula gives bounded operator dynamics on nonzero complex Hilbert spaces and finite-dimensional pure- and mixed-state survival limits at fixed total time.

*Quoted from the card [LeanPool/projects/quantum-zeno.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/quantum-zeno.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Zeno.zeno_limit`](https://leanpool.github.io/lean-pool/LeanPool/QuantumZeno/Limit.html#Zeno.zeno_limit) (theorem; a main declaration), declared in [LeanPool/QuantumZeno/Limit.lean, line 200](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/QuantumZeno/Limit.lean#L200): “In a complete real normed algebra with unit of norm one, the nth power of the step obtained by compressing exp(A/n) by an idempotent P converges to exp(PAP)P.” Its source, as the card gives it: “The pinned Zeno development generalizes the product and limit in Facchi and Pascazio (2008), Sec. 5, Eqs. (77) and (81).”
- [`Zeno.norm_zeno_operator_sub_le`](https://leanpool.github.io/lean-pool/LeanPool/QuantumZeno/Operator.html#Zeno.norm_zeno_operator_sub_le) (theorem; a main declaration), declared in [LeanPool/QuantumZeno/Operator.lean, line 52](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/QuantumZeno/Operator.lean#L52): “On a nonzero complex Hilbert space, for a bounded operator H and an orthogonal projection P, at any real time t and positive step count n the operator-norm difference between (P exp(-itH/n)P)^n and exp(-itPHP)P is at most 2 (|t| ‖H‖)² exp(|t| ‖H‖) / n.” Its source, as the card gives it: “The pinned Zeno development derives this explicit constant for the product and limit in Facchi and Pascazio (2008), Sec. 5, Eqs. (77) and (81).”
- [`Zeno.tendsto_zeno_operator`](https://leanpool.github.io/lean-pool/LeanPool/QuantumZeno/Operator.html#Zeno.tendsto_zeno_operator) (theorem; a main declaration), declared in [LeanPool/QuantumZeno/Operator.lean, line 69](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/QuantumZeno/Operator.lean#L69): “On a nonzero complex Hilbert space, for fixed real time t, bounded operator H and orthogonal projection P, (P exp(-itH/n)P)^n converges in operator norm to exp(-itPHP)P as n tends to infinity.” Its source, as the card gives it: “Facchi and Pascazio (2008), Sec. 5, Eqs. (76)–(81), for bounded self-adjoint Hamiltonians. The upstream argument also treats general bounded operators.”
- [`Zeno.quantum_zeno`](https://leanpool.github.io/lean-pool/LeanPool/QuantumZeno/Matrix.html#Zeno.quantum_zeno) (theorem; a main declaration), declared in [LeanPool/QuantumZeno/Matrix.lean, line 175](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/QuantumZeno/Matrix.lean#L175): “For a finite-dimensional Hermitian Hamiltonian and a unit vector, at each fixed total time t the survival probability after n tests spaced t/n apart tends to one as n tends to infinity.” Its source, as the card gives it: “Facchi and Pascazio (2008), Eq. (8).”
- [`Zeno.tendsto_survival_density`](https://leanpool.github.io/lean-pool/LeanPool/QuantumZeno/Density.html#Zeno.tendsto_survival_density) (theorem; a main declaration), declared in [LeanPool/QuantumZeno/Density.lean, line 100](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/QuantumZeno/Density.lean#L100): “For a finite-dimensional density matrix supported on an orthogonal projection, at each fixed total time t and with a Hermitian Hamiltonian, the survival trace for n tests spaced t/n apart lies in the unit interval and tends to one as n tends to infinity.” Its source, as the card gives it: “Facchi and Pascazio (2008), Sec. 3, Eqs. (27)–(33).”

## Project

- Authors: Zayn Blore.
- Source: *Quantum Zeno dynamics: mathematical and physical aspects*, [doi:10.1088/1751-8113/41/49/493001](https://doi.org/10.1088/1751-8113/41/49/493001), [arXiv:0903.3297](https://arxiv.org/abs/0903.3297).
- Project repository: [zblore/zeno-lean](https://github.com/zblore/zeno-lean), at commit [4f322e63](https://github.com/zblore/zeno-lean/tree/4f322e63688fef0597a8f5c0e4cb7118b093e704).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P15, 47D06, 46H30.
- In Lean Pool: [LeanPool/QuantumZeno](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/QuantumZeno), from the card [LeanPool/projects/quantum-zeno.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/quantum-zeno.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/quantum-zeno.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/quantum-zeno.yaml)
- [Lean Pool at 96955412: LeanPool/QuantumZeno](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/QuantumZeno)
