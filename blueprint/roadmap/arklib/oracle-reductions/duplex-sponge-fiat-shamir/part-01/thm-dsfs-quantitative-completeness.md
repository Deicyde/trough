---
declaration: theorem
origin: cited
lean: DuplexSpongeFS.duplex_sponge_fiat_shamir_payload_completeness, DuplexSpongeFS.duplex_sponge_fiat_shamir_completeness
statement: formalized
proof: formalized
---

# Quantitative completeness of salted DSFS

Suppose the public-coin protocol has completeness error $\epsilon$ for $\mathcal{R}$, its message schedule has nondegenerate rounds, and each verifier-message decoder has total-variation bias at most $\varepsilon_{\mathrm{cdc},i}$. The interactive verifier samples each message uniformly from its finite nonempty message space. The compiled prover draws a uniform salt from private coins and derives verifier messages by squeezing the sponge and decoding its output. Use the same stateful ambient handler and initial-state distribution in both experiments. For the ideal sponge oracle distribution, the salted DSFS argument has completeness error at most

$$
\epsilon + \min\left(1,\frac{L^2}{|\Sigma|^{c}}\right)
+ \sum_{i\in I_V}\varepsilon_{\mathrm{cdc},i}.
$$

Here $L$ is $\lceil\delta/r\rceil$ plus $\lceil\ell/r\rceil$ for each encoded message of length $\ell$. The budget also charges terminal prover messages whose absorption the compiled prover skips. The payload and its byte serialization satisfy the same bound. This is an ArkLib result; ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536)) states no DSFS completeness theorem. For $\epsilon=0$ and zero decoder bias the bound is weaker than [Perfect completeness of salted DSFS](thm-dsfs-perfect-completeness.md), which assumes neither nondegenerate rounds nor a decoder bias.

## Depends on

- [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)](constr-dsfs-transformation.md)
- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](def-dsfs-codec.md)
- [Decoder bias (Chiesa and Orrù 2025, Definition 4.1)](def-dsfs-decoder-bias.md)
- [Nondegenerate rounds](def-dsfs-nondegenerate-rounds.md)
- [Completeness](../../definitions/part-02/def-completeness.md)
- [NARG byte serialization](../../the-fiat-shamir-transformation/def-narg-serializer.md)

## Proof

Fix a related instance and witness, initial ambient state, and hash function. Compare the joint law of the recorded transcript and final ambient state under a uniform permutation with the law produced by independent uniform squeezing. The capacity-collision bound limits this distance by $\min(1,L^2/|\Sigma|^{c})$. For nondegenerate rounds, comparing the decoded output with independent uniform verifier messages adds at most the sum of decoder biases. The verifier reconstruction law transfers this distance to the acceptance probabilities; averaging over the ambient initialization and hash function establishes the payload bound. Serialization preserves honest execution.

## Lean

Formalized as [`DuplexSpongeFS.duplex_sponge_fiat_shamir_payload_completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSpongeFS.duplex_sponge_fiat_shamir_payload_completeness), [`DuplexSpongeFS.duplex_sponge_fiat_shamir_completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSpongeFS.duplex_sponge_fiat_shamir_completeness).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 230](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/transformation.tex#L230)
