---
declaration: definition
origin: cited
lean: Spartan.spartan, Spartan.spartanAfterWitness, Spartan.spartan_eq_bind, Spartan.spartanAfterWitness_eq_bind, Spartan.matrixOracle, Spartan.residualSummand, Spartan.rowValues, Spartan.batch, Spartan.batchedSummand, Spartan.batchedFinalEval, Spartan.eval_spartan, Spartan.PublicParams.forSize
statement: formalized
---

# Spartan PIOP

The Spartan PIOP runs the following stages in order:

1. **Witness attachment** [$0$\]: the prover sends its witness table as an oracle message.
2. **Zero-check** [$\ell_m/q$\]: the verifier samples $\tau \in \mathbb{F}^{\ell_m}$, reducing the claim that every constraint holds (the multilinear extension of the residual $(Az) \circ (Bz) - Cz$ is zero on the Boolean cube) to the claim $\sum_{x \in \{0,1\}^{\ell_m}} \tilde{\text{eq}}(\tau, x)\,((Az)_x (Bz)_x - (Cz)_x) = 0$.
3. **First sum-check** [$3/q$\]: sum-check of degree $3$ in $\ell_m$ rounds, ending at a point $r_x$.
4. **Row values** [$0$\]: the prover sends $v_A, v_B, v_C$, and the verifier checks the first sum-check's final claim against $\tilde{\text{eq}}(\tau, r_x)\,(v_A v_B - v_C)$.
5. **Batching** [$1/q$\]: the verifier samples one challenge consisting of three independent coefficients $(r_A, r_B, r_C)$, forming the claim $T_2 = r_A v_A + r_B v_B + r_C v_C$.
6. **Second sum-check** [$2/q$\]: sum-check of degree $2$ in $\ell_n$ rounds, ending at a point $r_y$.
7. **Final check** [$0$\]: the verifier queries the three matrix oracles at $(r_x, r_y)$ and the witness oracle at the witness coordinates of $r_y$, and compares the value of the second summand at $r_y$ with the final claim.

The two sum-checks are the interaction-layer sum-check of Section [Sum-Check in the Interaction Layer](../the-sum-check-protocol/README.md).

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`Spartan.spartan`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartan), [`Spartan.spartanAfterWitness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartanAfterWitness), [`Spartan.spartan_eq_bind`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartan_eq_bind), [`Spartan.spartanAfterWitness_eq_bind`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartanAfterWitness_eq_bind), [`Spartan.matrixOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.matrixOracle), [`Spartan.residualSummand`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.residualSummand), [`Spartan.rowValues`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.rowValues), [`Spartan.batch`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.batch), [`Spartan.batchedSummand`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.batchedSummand), [`Spartan.batchedFinalEval`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.batchedFinalEval), [`Spartan.eval_spartan`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.eval_spartan), [`Spartan.PublicParams.forSize`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.PublicParams.forSize).

## Sources

- [ArkLib blueprint: proof_systems/spartan.tex, line 70](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/spartan.tex#L70)
