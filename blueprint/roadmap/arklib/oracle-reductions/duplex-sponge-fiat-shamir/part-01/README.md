---
navigation: transparent
---

# Duplex sponge in overwrite mode… to Translated prover

- [Duplex sponge in overwrite mode (Chiesa and Orrù 2025, Construction 3.3)](constr-dsfs-duplex-sponge.md)

### Duplex Sponge Formalization Details

- [Sponge state](def-dsfs-duplex-state.md)

## Duplex-Sponge Fiat–Shamir Transformation

### Codec and DSFS Formalization Details

- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](def-dsfs-codec.md)

[Surjective decoders] Lean additionally requires decoder surjectivity so every verifier message has an encoded preimage. The paper also imposes a quantitative decoder bias bound in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Definition 4.1); Lean states it separately in [Decoder bias (Chiesa and Orrù 2025, Definition 4.1)](def-dsfs-decoder-bias.md). The preimage-sampling argument in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Section 5.8) uses the surjectivity hypothesis in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Lemma 3.2).

- [Decoder bias (Chiesa and Orrù 2025, Definition 4.1)](def-dsfs-decoder-bias.md)
- [Nondegenerate rounds](def-dsfs-nondegenerate-rounds.md)
- [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](def-dsfs-oracle-distribution.md)
- [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)](constr-dsfs-transformation.md)

[Optimized prover]

The prover in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 4.3) omits the final absorb and squeeze, since no later prover message depends on them. The optimized prover follows this rule for general schedules: it stops after its last prover message and absorbs a message only if a later verifier message precedes another prover message. CO25's prover has no ambient oracle. In ArkLib the prover also runs a handler for each verifier message, and the optimized prover skips the handlers of the verifier messages it omits. With a stateful ambient oracle, this can change the state seen by the verifier: a skipped handler could set a flag required for acceptance. The optimized completeness results therefore require every omitted verifier message handler to preserve the ambient state. The condition is automatic if the final round is a prover message or the ambient state type is `Unit`. Under that condition, the optimized prover's messages and final ambient state have the same distribution as the full walk's, so the optimized argument inherits the perfect and quantitative completeness guarantees of the default full-walk prover.

Perfect completeness

- [Perfect completeness of salted DSFS](thm-dsfs-perfect-completeness.md)

[Byte-facing execution] For the protocol-facing DSFS compiler, the serialization law of [NARG byte serialization](../../the-fiat-shamir-transformation/def-narg-serializer.md) preserves honest execution of the argument in [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)](constr-dsfs-transformation.md).

- [Quantitative completeness of salted DSFS](thm-dsfs-quantitative-completeness.md)
- [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](def-dsfs-interaction-compiler.md)
- [Interaction-layer DSFS completeness at fixed salt and sponge oracles](thm-dsfs-interaction-completeness-fixed.md)
- [Interaction-layer DSFS perfect completeness with a random sponge](thm-dsfs-interaction-perfect-completeness-random.md)

## Soundness of the Interaction-Layer Compiler

This section concerns the verifier of the interaction-layer compiler of [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](def-dsfs-interaction-compiler.md). The proof specializes its native protocol input to a static schedule. Fix a finite alphabet $\Sigma$ with sponge rate $r$ and capacity $c$, a salt length $\delta$, a finite inhabited statement type, and a stateful ambient world. The codec additionally supplies a concrete partial parser for each prover-message encoding, with the round-trip law that parsing an encoded message returns that message.

- [Static codec and rate alignment](def-dsfs-interaction-static-codec.md)
- [Salted verifier](def-dsfs-interaction-salted-verifier.md)
- [Soundness budgets](def-dsfs-interaction-soundness-budget.md)
- [Ideal sponge to sampled histories](lem-dsfs-interaction-word-game.md)
- [Capacity collisions](lem-dsfs-interaction-collision.md)
- [Direct verifier](lem-dsfs-interaction-direct-verifier.md)
- [Decoder-bias hop](lem-dsfs-interaction-bias-hop.md)
- [Translated prover](lem-dsfs-interaction-translated-prover.md)
