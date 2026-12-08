---
declaration: definition
origin: cited
lean: IP.Verifier
statement: formalized
---

# Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)

For input statement $\mathbb{x}$ and witness $\mathbb{w}$, write $\boldsymbol{\alpha}=(\alpha_{i})_{i\in[\mathsf{k}]}$ and $\boldsymbol{\rho}=(\rho_{i})_{i\in[\mathsf{k}]}$ for the complete prover- and verifier-message tuples in the alternating schedule with $\mathsf{k}$ rounds. An ordinary public-coin IP consists of:

- a round count $\mathsf{k}$;
- prover message spaces $\mathcal M_{\mathbf{P},i}$ and verifier message spaces $\mathcal M_{\mathbf{V},i}$ for each round;
- a probabilistic, possibly stateful prover transition that produces the next prover message from the instance, witness, previous prover state, and previous verifier message;
- a deterministic verifier predicate $\mathbf{V}(\mathbb{x},\boldsymbol{\alpha},\boldsymbol{\rho})\in\{0,1\}$.

The public-coin property is represented by sampling verifier messages uniformly and independently from their round message spaces. The predicate $\mathbf{V}$ is the final decision procedure, not the source of these messages. The public-coin view below records the message exchange without evaluating that predicate. The prover uses private randomness, and the IP has no additional oracle access. The Lean specialization uses a Boolean verifier with an empty external-oracle interface; an implementation that returns no verifier result is treated as rejecting. The general reduction interfaces remain available internally.

## Depends on

- [Type Signature of a Prover](def-prover.md)
- [Type Signature of a Verifier](def-verifier.md)

## Lean

Formalized as [`IP.Verifier`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.Verifier).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 380](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/defs.tex#L380)
