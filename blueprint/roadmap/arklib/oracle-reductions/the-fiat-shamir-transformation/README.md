# The Fiat–Shamir Transformation

The Fiat–Shamir transformation converts a public-coin interactive protocol into a non-interactive argument by deriving verifier messages from oracle queries. The argument prover returns a NARG string, and the verifier returns an acceptance bit. Neither algorithm returns a reduced statement or witness.

We use the public-coin IP of [Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)](../definitions/part-01/def-public-coin-ip-structure.md). For the salted transformations below, the NARG string consists of a salt and the prover messages.

- [NARG byte serialization](def-narg-serializer.md)

Lean correspondence. The security proofs use the general reduction definitions below. The conversion to a reduction supplies a dummy terminal prover output, which NARG-string generation never executes, and embeds the verifier's Boolean decision without adding oracle queries. After these output conversions, the protocol execution and both transformations agree with their reduction formulations, including oracle queries. The security hypotheses are unchanged. The Lean correspondence lemmas are linked from [Basic Fiat–Shamir (Chiesa and Orrù 2025, Construction 3.17) (Chiesa and Yogev 2024, Construction 14.1.1)](constr-basic-fiat-shamir.md) and [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)](../duplex-sponge-fiat-shamir/part-01/constr-dsfs-transformation.md).

In the reduction formulation, the prover computes all prover messages at once, and the verifier reconstructs the verifier messages from oracle queries on the statement and the preceding prover messages.

## Oracle Interface for Fiat–Shamir Verifier Messages

The key insight of the Fiat–Shamir transformation is to replace interactive verifier messages with deterministic computations based on the protocol messages so far.

- [Fiat–Shamir Oracle Specification](def-fiat-shamir-spec.md)

## Completeness and Security

Canonical Fiat–Shamir preserves interactive completeness under the hypotheses of [Completeness of basic Fiat–Shamir](thm-basic-fs-completeness.md). State-restoration soundness and straightline knowledge soundness imply their adaptive NARG counterparts with the same error and query budget, as stated in [Basic Fiat–Shamir soundness (Chiesa and Orrù 2025, Theorem 3.18) (Chiesa and Yogev 2024, Theorem 14.3.1)](thm-basic-fs-soundness.md) and [Straightline basic Fiat–Shamir knowledge soundness adapted from (Chiesa and Orrù 2025, Theorem 3.19) (Chiesa and Yogev 2024, Theorem 14.4.1, straightline case)](thm-fiat-shamir-straightline-knowledge-soundness.md). [Duplex-Sponge Fiat–Shamir](../duplex-sponge-fiat-shamir/README.md) gives the duplex-sponge construction and proves its perfect completeness.

[Implementation Considerations] Our formalization models the "theoretical" version of Fiat–Shamir where the statement context and preceding prover-message prefix are hashed to derive each verifier message. In practice, more efficient variants use cryptographic sponges or other techniques to incrementally absorb transcript elements and squeeze out verifier messages. Our theoretical model provides the foundation for analyzing these practical variants.

## Basic Fiat–Shamir

Non-Interactive Arguments and Fiat–Shamir

For a fixed protocol and fixed statement and salt spaces, the oracle distribution $\mathcal{D}_{\mathrm{IP}}$ of [Basic Fiat–Shamir oracle distribution (Chiesa and Orrù 2025, Eq. (4))](def-basic-fs-oracle-distribution.md) samples the function list $\boldsymbol{f}$ used by the non-interactive argument.

The security theorems allow the protocol and oracle distribution to depend on the public security parameter $\lambda$ and instance-size bound $n$. Both the state-restoration and NARG failure events require $|\mathbb{x}|\le n$. At each configuration the two experiments use the same distribution of round functions. The distribution in [Basic Fiat–Shamir oracle distribution (Chiesa and Orrù 2025, Eq. (4))](def-basic-fs-oracle-distribution.md) is the independent uniform choice.

Basic Fiat–Shamir Formalization Details

- [Basic Fiat–Shamir oracle distribution (Chiesa and Orrù 2025, Eq. (4))](def-basic-fs-oracle-distribution.md)
- [Basic Fiat–Shamir (Chiesa and Orrù 2025, Construction 3.17) (Chiesa and Yogev 2024, Construction 14.1.1)](constr-basic-fiat-shamir.md)
- [Completeness of basic Fiat–Shamir](thm-basic-fs-completeness.md)

The following security statements allow public parameters $(\lambda,n)$. Fix the relation $\mathcal{R}$, the size function $|\cdot|$, and an IP family indexed by these parameters. For each salt size $s$, also fix the salt space and verifier message function distribution. The basic-FS argument uses salt size $s(\lambda,n)$ and the same distribution as its state-restoration premise. For these security statements, the distribution may be any joint distribution of round functions; the quantitative completeness bound above uses the independent uniform distribution. All these families are fixed before the query budget and malicious prover are chosen. In Lean, fix the security parameter first and apply the soundness and knowledge-soundness theorems at salt size $s(\lambda,n)$, instance-size bound $n$, and query budget $t$. The salt is supplied separately from the IP statement, as in [IP state-restoration game (Chiesa and Orrù 2025, Definition 3.12) (Chiesa and Yogev 2024, Definition 13.2.1)](../definitions/part-04/def-ip-state-restoration-game.md).

- [Basic Fiat–Shamir soundness (Chiesa and Orrù 2025, Theorem 3.18) (Chiesa and Yogev 2024, Theorem 14.3.1)](thm-basic-fs-soundness.md)
- [Basic Fiat–Shamir extractor from a state-restoration extractor](def-basic-fs-straightline-extractor.md)
- [Straightline basic Fiat–Shamir knowledge soundness adapted from (Chiesa and Orrù 2025, Theorem 3.19) (Chiesa and Yogev 2024, Theorem 14.4.1, straightline case)](thm-fiat-shamir-straightline-knowledge-soundness.md)
