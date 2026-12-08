---
declaration: construction
origin: cited
lean: InteractiveProtocol.Core.toReduction_verdict, InteractiveProver.compileFiatShamir_eq_sendMessage, InteractiveVerifier.compileFiatShamir_eq_verify, InteractiveProtocol.Core.compileFiatShamir, InteractiveProtocol.Core.compileFiatShamirBytes, InteractiveProtocol.compileFiatShamirUniform, InteractiveProtocol.compileFiatShamirBytesUniform, Prover.compileFiatShamir, Verifier.compileFiatShamir, Reduction.compileFiatShamir, ProtocolSpec.Messages.deriveTranscriptFS, ProtocolSpec.Messages.deriveTranscriptSR, ProtocolSpec.MessagesUpTo.deriveTranscriptSRAux
statement: formalized
---

# Basic Fiat–Shamir (Chiesa and Orrù 2025, Construction 3.17) (Chiesa and Yogev 2024, Construction 14.1.1)

Given a public-coin IP $\mathrm{IP}=(\mathbf{P},\mathbf{V})$ and a salt length $\delta$, define the argument $\mathsf{NARG}=\mathsf{FS}[\mathrm{IP},\delta]$ as follows. Both algorithms have query access to $\boldsymbol{f}=(f_i)_i$ sampled from [Basic Fiat–Shamir oracle distribution (Chiesa and Orrù 2025, Eq. (4))](def-basic-fs-oracle-distribution.md), with $\mathsf{Salt}=\{0,1\}^{\delta}$. Write $\mathsf{k}_{\mathrm P}$ and $\mathsf{k}_{\mathrm V}$ for the numbers of prover and verifier messages, respectively, and retain the preceding-message counts $m_i$ from that definition.

*Non-interactive argument prover $\mathcal{P}^{\boldsymbol{f}}(\mathbb{x},\mathbb{w})$:*

1. Sample $\tau\leftarrow\mathsf{U}(\{0,1\}^{\delta})$.

2. Run $\mathbf{P}(\mathbb{x},\mathbb{w})$ through the protocol's message schedule. At each prover position, compute and record its next message. At the $i$-th verifier position, compute

    $$
    \rho_i:=f_i(\mathbb{x},\tau,
    \alpha_1,\ldots,\alpha_{m_i})
    $$

    and supply this message to the prover. The Lean prover runs the full schedule, including verifier positions after the last prover message. In ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 3.17), the prover stops after its last message.

3. Return $\pi=(\tau,(\alpha_j)_{j\in[\mathsf{k}_{\mathrm P}]})$.

*Non-interactive argument verifier $\mathcal{V}^{\boldsymbol{f}}(\mathbb{x},\pi)$:*

1. Write $\pi=(\tau,(\alpha_j)_{j\in[\mathsf{k}_{\mathrm P}]})$.

2. For $i=1,\ldots,\mathsf{k}_{\mathrm V}$, compute

    $$
    \rho_i:=f_i(\mathbb{x},\tau,
    \alpha_1,\ldots,\alpha_{m_i}).
    $$

3. Return $\mathbf{V}(\mathbb{x}, (\alpha_j)_{j\in[\mathsf{k}_{\mathrm P}]}, (\rho_i)_{i\in[\mathsf{k}_{\mathrm V}]})$.

The verifier reconstructs the full IP transcript from the supplied prover messages and these verifier messages, in their protocol order. This is the same reconstruction used in the single-salt state-restoration game. The byte-facing compiler serializes the NARG string as in [NARG byte serialization](def-narg-serializer.md).

## Depends on

- [Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)](../definitions/part-01/def-public-coin-ip-structure.md)
- [Basic Fiat–Shamir oracle distribution (Chiesa and Orrù 2025, Eq. (4))](def-basic-fs-oracle-distribution.md)
- [IP state-restoration game (Chiesa and Orrù 2025, Definition 3.12) (Chiesa and Yogev 2024, Definition 13.2.1)](../definitions/part-04/def-ip-state-restoration-game.md)
- [Protocol Transcript](../definitions/part-01/def-transcript.md)

## Lean

Stated as [`InteractiveProtocol.Core.toReduction_verdict`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.Core.toReduction_verdict), [`InteractiveProver.compileFiatShamir_eq_sendMessage`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProver.compileFiatShamir_eq_sendMessage), [`InteractiveVerifier.compileFiatShamir_eq_verify`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveVerifier.compileFiatShamir_eq_verify), [`InteractiveProtocol.Core.compileFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.Core.compileFiatShamir), [`InteractiveProtocol.Core.compileFiatShamirBytes`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.Core.compileFiatShamirBytes), [`InteractiveProtocol.compileFiatShamirUniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.compileFiatShamirUniform), [`InteractiveProtocol.compileFiatShamirBytesUniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.compileFiatShamirBytesUniform), [`Prover.compileFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Prover.compileFiatShamir), [`Verifier.compileFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.compileFiatShamir), [`Reduction.compileFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.compileFiatShamir), [`ProtocolSpec.Messages.deriveTranscriptFS`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.Messages.deriveTranscriptFS), [`ProtocolSpec.Messages.deriveTranscriptSR`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.Messages.deriveTranscriptSR), [`ProtocolSpec.MessagesUpTo.deriveTranscriptSRAux`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.MessagesUpTo.deriveTranscriptSRAux); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir_basic.tex, line 29](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/fiat_shamir_basic.tex#L29)
