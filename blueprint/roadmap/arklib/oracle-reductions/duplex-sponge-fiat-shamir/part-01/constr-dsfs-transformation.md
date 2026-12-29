---
declaration: construction
origin: cited
lean: InteractiveProver.duplexSpongeFiatShamir_sendMessage, InteractiveVerifier.duplexSpongeFiatShamir_verify, ProtocolSpec.Messages.deriveTranscriptDSFSAux, ProtocolSpec.Messages.deriveTranscriptDSFS, InteractiveProver.duplexSpongeFiatShamir, InteractiveVerifier.duplexSpongeFiatShamirForward, InteractiveVerifier.duplexSpongeFiatShamir, InteractiveProtocol.Core.duplexSpongeFiatShamir, InteractiveVerifier.duplexSpongeFiatShamirBytesForward, InteractiveProtocol.Core.duplexSpongeFiatShamirBytes, InteractiveProtocol.duplexSpongeFiatShamirUniform, InteractiveProtocol.duplexSpongeFiatShamirBytesUniform, DSFSTypedNARGString, DSFSNARGString, Prover.processRoundDSFS, Prover.runToRoundDSFS, Prover.runDSFS, Prover.duplexSpongeFiatShamir, Verifier.duplexSpongeFiatShamir, Verifier.duplexSpongeFiatShamirForward, runForwardVerifierWide
statement: formalized
---

# Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)

Given a public-coin IP $\mathrm{IP}=(\mathbf{P},\mathbf{V})$ with $\mathsf{k}$ rounds, each consisting of a prover message followed by a verifier message, a codec $\mathsf{cdc}=(\ell_{\mathbf{P}},\ell_{\mathbf{V}},\vec{\varphi},\vec{\psi})$ over $\Sigma$, and a nonnegative integer salt length $\delta$, define the duplex-sponge Fiat–Shamir argument $\mathsf{NARG}:=\mathsf{DSFS}[\mathrm{IP},\mathsf{cdc},\delta]$ as follows. The argument prover receives $(\mathbb{x},\mathbb{w})$ and returns a NARG string $\pi$; the argument verifier receives $(\mathbb{x},\pi)$ and returns a decision bit. Both have query access to $(h,p)$ sampled from [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](def-dsfs-oracle-distribution.md); inverse queries are available to adversaries. In the paper construction, the underlying IP has no external oracle access, and messages and codec components are indexed by round. The Lean compiler also permits ambient oracles and general round schedules. Its default prover runs every round, including the final verifier message handler; the optimized prover of the paper is available separately. The verifier and proof representation are shared. The byte-facing argument serializes the NARG string below and rejects failed parses before making any oracle queries, as in [NARG byte serialization](../../the-fiat-shamir-transformation/def-narg-serializer.md).

*Non-interactive argument prover $\mathcal{P}^{h,p}(\mathbb{x},\mathbb{w})$:*

1. Initialize $\mathsf{st}'_0\leftarrow\mathsf{Start}^h(\mathbb{x})$, sample $\tau\leftarrow\mathsf{U}(\Sigma^{\delta})$, and set $\mathsf{st}_0\leftarrow\mathsf{Absorb}^p(\mathsf{st}'_0,\tau)$. Initialize the private prover state $\mathsf{aux}_0:=\mathsf{input}(\mathbb{x},\mathbb{w})$.

2. For $i=1,\ldots,\mathsf{k}$:

    1. Generate the next prover message and private state:

        $$
        (\alpha_i,\mathsf{aux}'_i)\leftarrow
        \mathsf{send}_i(\mathsf{aux}_{i-1}).
        $$

    2. For every $i$, including $i=\mathsf{k}$, compute

        $$
        \begin{aligned}
        \widehat{\alpha}_i&:=\varphi_i(\alpha_i),&
        \mathsf{st}'_i&\leftarrow\mathsf{Absorb}^p(\mathsf{st}_{i-1},\widehat{\alpha}_i).
        \end{aligned}
        $$

    3. Run the verifier message handler and update the private state:

        $$
        \begin{aligned}
        g_i&\leftarrow\mathsf{receive}_i(\mathsf{aux}'_i),\\
        (\widehat{\rho}_i,\mathsf{st}_i)&\leftarrow
        \mathsf{Squeeze}^p(\mathsf{st}'_i,\ell_{\mathbf{V}}(i)),\\
        \rho_i&:=\psi_i(\widehat{\rho}_i),&
        \mathsf{aux}_i&:=g_i(\rho_i).
        \end{aligned}
        $$

3. Return $\pi:=(\tau,(\alpha_i)_{i\in[\mathsf{k}]})$.

Here $\mathsf{send}_i$ and $\mathsf{receive}_i$ are the prover's `sendMessage` and `receiveChallenge` fields. The latter may query the ambient oracle before returning the function $g_i$ that consumes the verifier message. This step also runs for $i=\mathsf{k}$. The compiled verifier continues from the ambient state left by the prover. For general schedules, the prover absorbs a message whenever a later verifier message exists and runs the verifier message handler and squeeze at every verifier message position.

*Non-interactive argument verifier $\mathcal{V}^{h,p}(\mathbb{x},\pi)$:*

1. Write $\pi=(\tau,(\alpha_i)_{i\in[\mathsf{k}]})$.

2. Initialize $\mathsf{st}'_0\leftarrow\mathsf{Start}^h(\mathbb{x})$ and set $\mathsf{st}_0\leftarrow\mathsf{Absorb}^p(\mathsf{st}'_0,\tau)$.

3. For $i=1,\ldots,\mathsf{k}$, compute

    $$
    \begin{aligned}
    \widehat{\alpha}_i&:=\varphi_i(\alpha_i),&
    \mathsf{st}'_i&\leftarrow\mathsf{Absorb}^p(\mathsf{st}_{i-1},\widehat{\alpha}_i),\\
    (\widehat{\rho}_i,\mathsf{st}_i)&\leftarrow\mathsf{Squeeze}^p(\mathsf{st}'_i,\ell_{\mathbf{V}}(i)),&
    \rho_i&:=\psi_i(\widehat{\rho}_i).
    \end{aligned}
    $$

4. Return $\mathbf{V}(\mathbb{x}, (\alpha_i)_{i\in[\mathsf{k}]}, (\rho_i)_{i\in[\mathsf{k}]})$.

## Depends on

- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](def-dsfs-codec.md)
- [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](def-dsfs-oracle-distribution.md)
- [Duplex sponge in overwrite mode (Chiesa and Orrù 2025, Construction 3.3)](constr-dsfs-duplex-sponge.md)
- [Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)](../../definitions/part-01/def-public-coin-ip-structure.md)

## Lean

Stated as [`InteractiveProver.duplexSpongeFiatShamir_sendMessage`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProver.duplexSpongeFiatShamir_sendMessage), [`InteractiveVerifier.duplexSpongeFiatShamir_verify`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveVerifier.duplexSpongeFiatShamir_verify), [`ProtocolSpec.Messages.deriveTranscriptDSFSAux`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.Messages.deriveTranscriptDSFSAux), [`ProtocolSpec.Messages.deriveTranscriptDSFS`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.Messages.deriveTranscriptDSFS), [`InteractiveProver.duplexSpongeFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProver.duplexSpongeFiatShamir), [`InteractiveVerifier.duplexSpongeFiatShamirForward`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveVerifier.duplexSpongeFiatShamirForward), [`InteractiveVerifier.duplexSpongeFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveVerifier.duplexSpongeFiatShamir), [`InteractiveProtocol.Core.duplexSpongeFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.Core.duplexSpongeFiatShamir), [`InteractiveVerifier.duplexSpongeFiatShamirBytesForward`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveVerifier.duplexSpongeFiatShamirBytesForward), [`InteractiveProtocol.Core.duplexSpongeFiatShamirBytes`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.Core.duplexSpongeFiatShamirBytes), [`InteractiveProtocol.duplexSpongeFiatShamirUniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.duplexSpongeFiatShamirUniform), [`InteractiveProtocol.duplexSpongeFiatShamirBytesUniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.duplexSpongeFiatShamirBytesUniform), [`DSFSTypedNARGString`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DSFSTypedNARGString), [`DSFSNARGString`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DSFSNARGString), [`Prover.processRoundDSFS`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Prover.processRoundDSFS), [`Prover.runToRoundDSFS`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Prover.runToRoundDSFS), [`Prover.runDSFS`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Prover.runDSFS), [`Prover.duplexSpongeFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Prover.duplexSpongeFiatShamir), [`Verifier.duplexSpongeFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.duplexSpongeFiatShamir), [`Verifier.duplexSpongeFiatShamirForward`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.duplexSpongeFiatShamirForward), [`runForwardVerifierWide`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/runForwardVerifierWide); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 83](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/transformation.tex#L83)
