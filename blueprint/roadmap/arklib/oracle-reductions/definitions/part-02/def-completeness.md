---
declaration: definition
origin: cited
lean: Reduction.completeness
statement: formalized
---

# Completeness

A reduction satisfies **completeness** with error $\epsilon \geq 0$ and with respect to input relation $\mathcal{R}_{\mathrm{in}}$ and output relation $\mathcal{R}_{\mathrm{out}}$, if for all valid statement-witness pair $(\mathbb{x}_{\text{in}}, \mathbb{w}_{\text{in}})$ for $\mathcal{R}_{\mathrm{in}}$, the execution between the honest prover and the honest verifier will result in a tuple $((\mathbb{x}_{\text{out}}^P, \mathbb{w}_{\text{out}}), \mathbb{x}_{\text{out}}^V)$ such that:

- $\mathcal{R}_{\mathrm{out}}(\mathbb{x}_{\text{out}}^V, \mathbb{w}_{\text{out}}) = \text{True}$ (the output statement-witness pair is valid), and
- $\mathbb{x}_{\text{out}}^P = \mathbb{x}_{\text{out}}^V$ (the output statements are the same from both prover and verifier)

except with probability $\epsilon$.

## Depends on

- [Interactive Reduction](../part-01/def-reduction.md)
- [Interactive Reduction Execution](../part-01/def-reduction-run.md)

## Lean

Formalized as [`Reduction.completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.completeness).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 552](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L552)
