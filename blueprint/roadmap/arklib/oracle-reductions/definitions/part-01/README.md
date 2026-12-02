---
navigation: transparent
---

# Lazy sampling table to Oracle Reduction Execution

- [Lazy sampling table](def-lazy-sampling-table.md)
- [Oracle computation with trace](def-oracle-run.md)

## Format

An **(interactive) oracle reduction (IOR)** is an interactive protocol between two parties, a *prover* $\mathcal{P}$ and a *verifier* $\mathcal{V}$. In ArkLib, IORs are defined in the following setting:

1. We work in an ambient dependent type theory (in our case, Lean).

2. The protocol flow is fixed and defined by a given *type signature*, which describes in each round which party sends a message to the other, and the type of that message.

3. The prover and verifier has access to some inputs (called the *(oracle) context*) at the beginning of the protocol. These inputs are classified as follows:

    - *Public inputs* (or *statement*) $\mathbb{x}$: available to both parties;
    - *Private inputs* (or *witness*) $\mathbb{w}$: available only to the prover;
    - *Oracle inputs* (or *oracle statement*) $\mathbb{ox}$: the underlying data is available to the prover, but it's only exposed as an oracle to the verifier. See [Oracle Interface](def-oracle-interface.md) for more information.
    - *Shared oracle* $\mathcal O$: the oracle is available to both parties via an interface; in most cases, it is either empty, a probabilistic sampling oracle, a random oracle, or a group oracle (for the Algebraic Group Model). See [The VCVio Library](../../../supporting-theories/the-vcvio-library/README.md) for more information on oracle computations.

4. The messages sent from the prover may either: 1) be seen directly by the verifier, or 2) only available to a verifier through an *oracle interface* (which specifies the type for the query and response, and the oracle's behavior given the underlying message).

    Currently, in the oracle reduction setting, we *only* allow messages sent to be available through oracle interfaces. In the (non-oracle) reduction setting, all messages are available directly. Future extensions may allow for mixed visibility for prover's messages.

5. $\mathcal{V}$ is assumed to be *public-coin*, meaning that its challenges are chosen uniformly at random from the finite type corresponding to that round, and it uses no randomness otherwise, except from those coming from the shared oracle.

6. At the end of the protocol, the prover and verifier outputs a new (oracle) context, which consists of:

    - The verifier takes in the input statement and the challenges, performs an *oracle* computation on the input oracle statements and the oracle messages, and outputs a new output statement.

        The verifier also outputs the new oracle statements, in one of two representations. Either each output oracle is an embedded copy of an input oracle statement or an oracle message, or the output family is *virtual*: each query to it is answered by queries to the input oracle statements and oracle messages, and this answer is certified against an explicit map that materializes the output data. The virtual form covers derived outputs such as a linear combination of input polynomials.

    - The prover takes in some final private state (maintained during protocol execution), and outputs a new output statement, new output oracle statement, and new output witness.

[Literature Comparison] In the literature, our definition corresponds to the notion of *functional* IORs. Historically, (vector) IOPs were the first notion to be introduced by (Ben-Sasson et al. 2016); these are IORs where the output statement is true/false, all oracle statements and messages are vectors over some alphabet $\Sigma$, and the oracle interfaces are for querying specific positions in the vector. More recent works have considered other oracle interfaces, e.g., polynomial oracles (Chiesa et al. 2020, Bünz et al. 2020), generalized proofs to reductions (Kothapalli and Parno 2023, Bünz et al. 2025, Bünz et al. 2024, Baweja et al. 2025), and considered general oracle interfaces (Arnon et al. 2025). Most of the IOP theory has been distilled in the textbook ([Chiesa and Yogev 2024](https://snargsbook.org/)).

We have not seen any work that considers our most general setting, of IORs with arbitrary oracle interfaces.

We now go into more details on these objects, and how they are represented in Lean. Our description will aim to be as close as possible to the Lean code, and hence may differ somewhat from “mainstream” mathematical & cryptographic notation.

- [Oracle Interface](def-oracle-interface.md)

See `OracleInterface.lean` for common instances of $\mathsf{OracleInterface}$.

- [Protocol Specification](def-protocol-spec.md)

We define some supporting definitions for a protocol specification.

- [Protocol Specification Components](def-protocol-spec-components.md)
- [Protocol Transcript](def-transcript.md)

[Design Decision] We do not enforce a particular interaction flow in the definition of an interactive (oracle) reduction. This is done so that we can capture all protocols in the most generality. Also, we want to allow the prover to send multiple messages in a row, since each message may have a different oracle representation (for instance, in the Plonk protocol, the prover's first message is a 3-tuple of polynomial commitments.)

- [Type Signature of a Prover](def-prover.md)
- [Type Signature of an Oracle Prover](def-oracle-prover.md)

After the interaction phase, the verifier may then run some verification procedure to check the validity of the prover's responses. In this procedure, the verifier gets access to the public part of the context, and oracle access to either the shared oracle, or the oracle inputs.

- [Type Signature of a Verifier](def-verifier.md)
- [Type Signature of an Oracle Verifier](def-oracle-verifier.md)
- [Oracle Verifier to Verifier Conversion](def-oracle-verifier-to-verifier.md)

An oracle reduction then consists of a type signature for the interaction, and a pair of prover and verifier for that type signature.

- [Interactive Reduction](def-reduction.md)
- [Interactive Oracle Reduction](def-oracle-reduction.md)

### Public-Coin Interactive Proofs

The following is the ordinary interactive-proof specialization of the reduction framework: the verifier returns an acceptance bit rather than a new statement.

- [Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)](def-public-coin-ip-structure.md)

Transcript notation. A full transcript ([Protocol Transcript](def-transcript.md)) records both parties' messages in protocol order. Let $I_P$ and $I_V$ be the prover- and verifier-message positions. Write the transcript as $T=(\boldsymbol{\alpha},\boldsymbol{\rho})$, where $\boldsymbol{\alpha}=(\alpha_i)_{i\in I_P}$ and $\boldsymbol{\rho}=(\rho_i)_{i\in I_V}$ are the prover- and verifier-message tuples; the fixed schedule determines their interleaving. In the paper's alternating schedule, this is $((\alpha_1,\rho_1),\ldots,(\alpha_{\mathsf{k}},\rho_{\mathsf{k}}))$, where $\mathsf{k}$ is the round count. The instance $\mathbb{x}$ is separate from $T$, and recording $T$ does not require running the verifier's final decision procedure. This notation applies whether verifier messages are sampled during an interaction or derived from an oracle.

## Execution Semantics

We now define what it means to execute an oracle reduction. This is essentially achieved by first executing the prover, interspersed with oracle queries to get the verifier's challenges (these will be given uniform random probability semantics later on), and then executing the verifier's checks. Any message exchanged in the protocol will be added to the context. We may also log information about the execution, such as the log of oracle queries for the shared oracles, for analysis purposes (i.e. feeding information into the extractor).

- [Prover Execution to Round](def-prover-run-to-round.md)
- [Complete Prover Execution](def-prover-run.md)
- [Verifier Execution](def-verifier-run.md)
- [Oracle Verifier Execution](def-oracle-verifier-run.md)
- [Interactive Reduction Execution](def-reduction-run.md)
- [Oracle Reduction Execution](def-oracle-reduction-run.md)
