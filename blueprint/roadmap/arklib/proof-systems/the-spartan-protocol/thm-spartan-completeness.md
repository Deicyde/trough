---
declaration: theorem
origin: cited
lean: Spartan.r1csRelation, Spartan.spartan_perfectlyComplete
statement: formalized
---

# Perfect completeness

If the witness $w$ satisfies the R1CS instance with public input $x$ and the matrices that the index oracle presents, every honest run of the Spartan PIOP makes the verifier accept.

## Depends on

- [Spartan PIOP](def-spartan-reduction.md)
- [Interaction-layer sum-check security](../the-sum-check-protocol/thm-sumcheck-interaction.md)

## Lean

Stated as [`Spartan.r1csRelation`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.r1csRelation), [`Spartan.spartan_perfectlyComplete`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartan_perfectlyComplete); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/spartan.tex, line 103](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/spartan.tex#L103)
