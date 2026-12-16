# Definitions

In this section, we give the basic definitions of a public-coin interactive oracle reduction (henceforth called an oracle reduction or IOR). We will define its building blocks, and various security properties.

## Probability and Oracle Computations

We write $\mathsf{U}(A)$ for the uniform distribution on a nonempty finite set $A$, and $\Delta$ for event-supremum statistical distance, including for subprobability distributions. A probabilistic algorithm uses its own private coins. An oracle superscript specifies which oracles it may query.

### Oracle Queries and Traces

Query and answer types. A query type $Q$ and answer types $A(q)$ specify the type of a function $f\in\prod_{q\in Q}A(q)$. An algorithm with query access to $f$ receives $f(q)$ when it submits $q$. In Lean, `OracleSpec` specifies only these types; it does not specify a probability distribution. In general, a random function may be sampled from independently chosen distributions $\mu_q$ on the answer types. The Lean random-oracle handler below uses uniform sampling.

The query and answer types and their probability laws are fixed before an oracle experiment begins. In particular, an oracle's output size is part of its answer type. For parameterized NARG security, these data may depend on a public security parameter $\lambda\in\mathbb N$ and instance-size bound $n\in\mathbb N$; the experiment samples from $\mathcal{D}(\lambda,n)$. A concrete construction may fix these data and write simply $\mathcal{D}$. The oracle distribution never depends on the adversary's query budget.

## [Lazy sampling table to Oracle Reduction Execution](part-01/README.md)

- [Lazy sampling table](part-01/def-lazy-sampling-table.md)
- [Oracle computation with trace](part-01/def-oracle-run.md)
- [Oracle Interface](part-01/def-oracle-interface.md)
- [Protocol Specification](part-01/def-protocol-spec.md)
- [Protocol Specification Components](part-01/def-protocol-spec-components.md)
- [Protocol Transcript](part-01/def-transcript.md)
- [Type Signature of a Prover](part-01/def-prover.md)
- [Type Signature of an Oracle Prover](part-01/def-oracle-prover.md)
- [Type Signature of a Verifier](part-01/def-verifier.md)
- [Type Signature of an Oracle Verifier](part-01/def-oracle-verifier.md)
- [Oracle Verifier to Verifier Conversion](part-01/def-oracle-verifier-to-verifier.md)
- [Interactive Reduction](part-01/def-reduction.md)
- [Interactive Oracle Reduction](part-01/def-oracle-reduction.md)
- [Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)](part-01/def-public-coin-ip-structure.md)
- [Prover Execution to Round](part-01/def-prover-run-to-round.md)
- [Complete Prover Execution](part-01/def-prover-run.md)
- [Verifier Execution](part-01/def-verifier-run.md)
- [Oracle Verifier Execution](part-01/def-oracle-verifier-run.md)
- [Interactive Reduction Execution](part-01/def-reduction-run.md)
- [Oracle Reduction Execution](part-01/def-oracle-reduction-run.md)

## [Completeness to RBR Soundness Implies Soundness](part-02/README.md)

- [Completeness](part-02/def-completeness.md)
- [Perfect Completeness](part-02/def-perfect-completeness.md)
- [Straightline Extractor](part-02/def-straightline-extractor.md)
- [Monotone Straightline Extractor](part-02/def-monotone-straightline-extractor.md)
- [Round-by-Round Extractor](part-02/def-rbr-extractor.md)
- [Rewinding Extractor](part-02/def-rewinding-extractor.md)
- [Soundness](part-02/def-soundness.md)
- [Knowledge Soundness](part-02/def-knowledge-soundness.md)
- [Unbounded Knowledge Soundness is Relation Soundness](part-02/thm-knowledge-soundness-iff-relation-soundness.md)
- [Knowledge Soundness with Measured Extraction](part-02/def-knowledge-soundness-with-resources.md)
- [State Function](part-02/def-state-function.md)
- [Knowledge State Function](part-02/def-knowledge-state-function.md)
- [Round-by-Round Soundness](part-02/def-round-by-round-soundness.md)
- [Round-by-Round Knowledge Soundness](part-02/def-round-by-round-knowledge-soundness.md)
- [Round-by-Round Knowledge Soundness with a Named Extractor](part-02/def-round-by-round-knowledge-soundness-with.md)
- [Challenge Tree](part-02/def-challenge-tree.md)
- [Tree Special Soundness](part-02/def-tree-special-soundness.md)
- [Coordinate-Wise Special Soundness Generalizes Special Soundness](part-02/thm-cwss-of-special-sound-iff.md)
- [Guarded Verifier](part-02/def-guarded-verifier.md)
- [RBR Soundness Implies Soundness](part-02/thm-rbr-soundness-implies-soundness.md)

## [RBR Knowledge Soundness Implies… to Adaptive NARG knowledge…](part-03/README.md)

- [RBR Knowledge Soundness Implies RBR Soundness](part-03/thm-rbr-knowledge-soundness-implies-rbr-soundnes.md)
- [RBR Soundness and RBR Knowledge Soundness Coincide](part-03/thm-rbr-soundness-iff-rbr-knowledge-soundness.md)
- [RBR Knowledge Soundness Implies Knowledge Soundness](part-03/thm-rbr-knowledge-soundness-implies-knowledge-so.md)
- [Simulator](part-03/def-simulator.md)
- [Honest-verifier view (public-coin case) (Chiesa and Orrù 2025, Definition 7.2) (Chiesa and Yogev 2024, Definition 13.1.6)](part-03/def-ip-verifier-view.md)
- [Honest-verifier zero knowledge (public-coin case) (Chiesa and Orrù 2025, Definition 7.3) (Chiesa and Yogev 2024, Definition 13.1.7)](part-03/def-hvzk.md)
- [Adaptive NARG zero knowledge (Chiesa and Orrù 2025, Definition 7.4) (Chiesa and Yogev 2024, Definition 7.1.8)](part-03/def-adaptive-zk.md)
- [Oracle Reduction Completeness](part-03/def-oracle-reduction-completeness.md)
- [Oracle Verifier Soundness](part-03/def-oracle-verifier-soundness.md)
- [Oracle Verifier Knowledge Soundness](part-03/def-oracle-verifier-knowledge-soundness.md)
- [Oracle Verifier RBR Soundness](part-03/def-oracle-verifier-rbr-soundness.md)
- [Oracle Verifier RBR Knowledge Soundness](part-03/def-oracle-verifier-rbr-knowledge-soundness.md)
- [State-Restoration Experiment](part-03/def-sr-experiment.md)
- [State-Restoration Soundness and Knowledge Soundness](part-03/def-interaction-sr-notions.md)
- [Round-by-Round Knowledge Certificate in the Interaction Layer](part-03/def-interaction-knowledge-certificate.md)
- [Round-by-Round Soundness Implies State-Restoration Soundness](part-03/thm-sr-soundness.md)
- [State-Restoration Knowledge Soundness](part-03/thm-sr-knowledge-soundness.md)
- [Counted prover queries](part-03/def-counted-queries.md)
- [Adaptive NARG soundness (Chiesa and Orrù 2025, Definition 3.5) (Chiesa and Yogev 2024, Definition 7.1.4)](part-03/def-narg-adaptive-soundness.md)
- [Adaptive NARG knowledge soundness (Chiesa and Yogev 2024, Definition 7.1.5), adapted from (Chiesa and Orrù 2025, Definition 3.6)](part-03/def-adaptive-narg-knowledge-soundness.md)

## [State-restoration prover… to State-restoration knowledge…](part-04/README.md)

- [State-restoration prover (Chiesa and Yogev 2024, Definition 13.2.1)](part-04/def-sr-prover.md)
- [IP state-restoration game (Chiesa and Orrù 2025, Definition 3.12) (Chiesa and Yogev 2024, Definition 13.2.1)](part-04/def-ip-state-restoration-game.md)
- [State-restoration soundness (Chiesa and Orrù 2025, Definition 3.13) (Chiesa and Yogev 2024, Definition 13.2.2)](part-04/def-ip-state-restoration-soundness.md)
- [State-restoration knowledge soundness (Chiesa and Yogev 2024, Definition 13.2.3), adapted from (Chiesa and Orrù 2025, Definition 3.14)](part-04/def-sr-knowledge-soundness.md)
