---
declaration: definition
origin: cited
lean: Plonk.plonk, Plonk.wireRelation
statement: formalized
---

# Plonk polynomial IOP

The input relation holds for a public input $x$ and a wire table when the gate residual built from the table and $\mathit{PI}(x)$ vanishes on $H$, and the wire values on $H$ satisfy every copy constraint of the prepared system. The protocol is the sequential composition of five stages.

1. **Wire reveal.** The prover sends the wire table as one polynomial oracle.
2. **Copy fingerprint.** The verifier sends the permutation challenges $(\beta,\gamma)$ jointly.
3. **Grand product.** The prover sends the accumulator polynomial $Z$ of degree less than $N$. The claim becomes that the gate, permutation and boundary residuals vanish on $H$.
4. **Power batch.** The verifier sends one challenge $\alpha$, and the three residuals are combined with the coefficients $1,\alpha,\alpha^2$ into one polynomial $B$.
5. **Quotient.** The prover sends the quotient $t$ of $B$ by $X^N-1$, the verifier sends a point $\zeta$, queries $a_0(\zeta),a_1(\zeta),a_2(\zeta),Z(\zeta),Z(\omega\zeta)$ and $t(\zeta)$, and checks $B(\zeta)=t(\zeta)\,(\zeta^N-1)$ (Definition [Quotient Zero Test](../simple-oracle-reductions/part-01/def-quotient-zero-test.md)). The output relation accepts every output.

The wire table and the accumulator remain available as oracles up to the final check.

## Depends on

- [Quotient Zero Test](../simple-oracle-reductions/part-01/def-quotient-zero-test.md)

## Lean

Formalized as [`Plonk.plonk`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk), [`Plonk.wireRelation`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.wireRelation).

## Sources

- [ArkLib blueprint: proof_systems/plonk.tex, line 19](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/plonk.tex#L19)
