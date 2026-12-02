---
navigation: transparent
---

# Completeness to RBR Soundness Implies Soundness

## Security Properties

We can now define security properties: completeness, various notions of soundness, and zero knowledge.

Each security notion specifies protocol and message spaces, statement and witness spaces, a relation or language, honest algorithms, and any oracle sampling, answering, and programming procedures. In parameterized NARG definitions the public parameters $(\lambda,n)$ may index the oracle model and algorithms; the entire family is fixed before the adversary is chosen. Error bounds display the varying parameters, such as $(\lambda,n,t)$. A concrete theorem may fix the model and give a bound depending only on the query or move budget, uniform over all its allowed statements. Such bounds imply their size-restricted specializations.

First, for completeness, this is essentially probabilistic Hoare-style conditions on the execution of the oracle reduction (with the honest prover and verifier). In other words, given a predicate on the initial context, and a predicate on the final context, we require that if the initial predicate holds, then the final predicate holds with high probability (except for some *completeness* error).

### Completeness

- [Completeness](def-completeness.md)
- [Perfect Completeness](def-perfect-completeness.md)

Almost all oracle reductions we consider actually satisfy *perfect completeness*, which simplifies the proof obligation. In particular, this means we only need to show that no matter what challenges are chosen, the verifier will always accept given messages from the honest prover.

### Extractors

For knowledge soundness, we need to consider different types of extractors that can recover witnesses from malicious provers.

- [Straightline Extractor](def-straightline-extractor.md)
- [Monotone Straightline Extractor](def-monotone-straightline-extractor.md)
- [Round-by-Round Extractor](def-rbr-extractor.md)
- [Rewinding Extractor](def-rewinding-extractor.md)

### Soundness Definitions

For soundness, we need to consider different notions. These notions differ in two main aspects:

- Whether we consider the plain soundness, or knowledge soundness. The latter relies on the notion of an *extractor*.
- Whether we consider plain, state-restoration, round-by-round, or tree-based (special) soundness.

State-restoration knowledge soundness is necessary for the security of the SNARK obtained from an oracle reduction after composing with a commitment scheme and applying the Fiat–Shamir transform. Round-by-round knowledge certificates in the interaction layer imply it (State-Restoration Security). Special soundness is the other classical source of knowledge soundness, via a rewinding extractor; its tree-based definitions are given in Tree-Based Special Soundness, but the rewinding argument from them to knowledge soundness is not yet formalized.

- [Soundness](def-soundness.md)
- [Knowledge Soundness](def-knowledge-soundness.md)

[Extraction cost] The extractor in [Knowledge Soundness](def-knowledge-soundness.md) is unconstrained: it may be noncomputable and may pick a witness by classical choice. With that extractor, knowledge soundness is equivalent to *relation soundness*, which bounds the probability that the prover outputs a valid output pair from an input statement with no valid input witness ([Unbounded Knowledge Soundness is Relation Soundness](thm-knowledge-soundness-iff-relation-soundness.md)). Knowledge soundness in the cryptographic sense is the game for a named extractor together with a cost bound for that extractor. The measured contract $\mathsf{knowledgeSoundnessWithResources}$ adds this bound: the extractor's run is the execution of a named measured program, without querying the shared oracle, and every execution path of the program costs at most a stated budget.

- [Unbounded Knowledge Soundness is Relation Soundness](thm-knowledge-soundness-iff-relation-soundness.md)
- [Knowledge Soundness with Measured Extraction](def-knowledge-soundness-with-resources.md)

### Round-by-Round Security

To define round-by-round (knowledge) soundness, we need to define the notion of a *state function*. This is a (possibly inefficient) function $\mathsf{StateF}$ that, for every challenge sent by the verifier, takes in the transcript of the protocol so far and outputs whether the state is doomed or not. Roughly speaking, the requirement of round-by-round soundness is that, for any (possibly malicious) prover $P$, if the state function outputs that the state is doomed on some partial transcript of the protocol, then the verifier will reject with high probability.

- [State Function](def-state-function.md)
- [Knowledge State Function](def-knowledge-state-function.md)

Both round-by-round notions below bound a bad transition at every *fixed* transcript prefix, with the probability taken over the fresh challenge alone. This fixed-prefix form is the only round-by-round notion in the library. Bounds averaged over prefixes reached with honestly sampled earlier challenges follow from it with the same error, but they do not survive Fiat–Shamir or state restoration, where the adversary chooses the prefix to extend.

- [Round-by-Round Soundness](def-round-by-round-soundness.md)
- [Round-by-Round Knowledge Soundness](def-round-by-round-knowledge-soundness.md)
- [Round-by-Round Knowledge Soundness with a Named Extractor](def-round-by-round-knowledge-soundness-with.md)

### Tree-Based Special Soundness

Special soundness and its relatives extract a witness from a tree of accepting transcripts that share every message before the round where their challenges diverge.

- [Challenge Tree](def-challenge-tree.md)
- [Tree Special Soundness](def-tree-special-soundness.md)
- [Coordinate-Wise Special Soundness Generalizes Special Soundness](thm-cwss-of-special-sound-iff.md)

### Implications Between Security Notions

- [Guarded Verifier](def-guarded-verifier.md)

Round-by-round soundness implies soundness, and round-by-round knowledge soundness implies knowledge soundness, for guarded verifiers. A state function's terminal condition is checked from a fresh oracle state, while the ordinary games run the verifier from whatever oracle state the prover left behind, so without the guard the implications fail. The library states no implication from knowledge soundness to soundness: the knowledge game fixes the output witness before a randomized verifier runs, so the usual argument does not apply.

- [RBR Soundness Implies Soundness](thm-rbr-soundness-implies-soundness.md)
