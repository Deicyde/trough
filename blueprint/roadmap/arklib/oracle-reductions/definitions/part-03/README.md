---
navigation: transparent
---

# RBR Knowledge Soundness Implies… to State-restoration prover…

- [RBR Knowledge Soundness Implies RBR Soundness](thm-rbr-knowledge-soundness-implies-rbr-soundnes.md)
- [RBR Soundness and RBR Knowledge Soundness Coincide](thm-rbr-soundness-iff-rbr-knowledge-soundness.md)
- [RBR Knowledge Soundness Implies Knowledge Soundness](thm-rbr-knowledge-soundness-implies-knowledge-so.md)

### Zero-Knowledge

- [Simulator](def-simulator.md)

[Zero-Knowledge Definition] *Honest-verifier* zero-knowledge asks for a simulator whose transcripts, on every valid input, are (statistically) indistinguishable from those of the interaction between the honest prover and the honest verifier. Full zero-knowledge asks the same against every (malicious) verifier. Public-coin honest-verifier zero-knowledge is formalized below ([Honest-verifier zero knowledge (public-coin case) (Chiesa and Orrù 2025, Definition 7.3) (Chiesa and Yogev 2024, Definition 13.1.7)](def-hvzk.md)); full interactive zero-knowledge is not.

Let $\mathcal X,\mathcal W$ be statement and witness spaces and $\mathcal{R}\subseteq\mathcal X\times\mathcal W$ be a relation. Write $\boldsymbol{\alpha}=(\alpha_{i})_{i\in[\mathsf{k}]}$ and $\boldsymbol{\rho}=(\rho_{i})_{i\in[\mathsf{k}]}$. Each verifier-message space $\mathcal M_{\mathbf{V},i}$ is finite and nonempty. Write $\mathsf{Tr}$ for the space of these complete transcripts and $\Delta$ to denote statistical distance between distributions.

- [Honest-verifier view (public-coin case) (Chiesa and Orrù 2025, Definition 7.2) (Chiesa and Yogev 2024, Definition 13.1.6)](def-ip-verifier-view.md)
- [Honest-verifier zero knowledge (public-coin case) (Chiesa and Orrù 2025, Definition 7.3) (Chiesa and Yogev 2024, Definition 13.1.7)](def-hvzk.md)
- [Adaptive NARG zero knowledge (Chiesa and Orrù 2025, Definition 7.4) (Chiesa and Yogev 2024, Definition 7.1.8)](def-adaptive-zk.md)

[Limitations] The Lean predicates impose no computational bound on the simulator. In cases this is undesirable, for instance: if each valid instance has a unique witness, a simulator can select that witness and run the honest prover. The same holds for adaptive NARG zero knowledge.

### Oracle-Specific Security

For oracle reductions, the security definitions are analogous to those for standard reductions, but adapted to work with oracle interfaces:

- [Oracle Reduction Completeness](def-oracle-reduction-completeness.md)
- [Oracle Verifier Soundness](def-oracle-verifier-soundness.md)
- [Oracle Verifier Knowledge Soundness](def-oracle-verifier-knowledge-soundness.md)
- [Oracle Verifier RBR Soundness](def-oracle-verifier-rbr-soundness.md)
- [Oracle Verifier RBR Knowledge Soundness](def-oracle-verifier-rbr-knowledge-soundness.md)

### State-Restoration Security

State-restoration security is developed in the interaction layer (`ArkLib/Interactive`), which is meant to replace the legacy oracle-reduction layer used in the rest of this chapter. It covers a fixed-round public-coin oracle protocol: $k$ rounds, in each of which the prover sends an oracle message from a finite type and the verifier replies with a uniform challenge from a finite nonempty type. In the state-restoration setting the adversary may query challenges for any transcript prefix it likes, in any order and repeatedly, before it commits to one transcript.

- [State-Restoration Experiment](def-sr-experiment.md)
- [Round-by-Round Knowledge Certificate in the Interaction Layer](def-interaction-knowledge-certificate.md)
- [State-Restoration Knowledge Soundness](thm-sr-knowledge-soundness.md)
- [State-Restoration Knowledge Soundness with Per-Round Errors](thm-sr-knowledge-soundness-nonuniform.md)

The interaction layer states state-restoration security only in this knowledge form. The bound concerns the interaction-layer verifier; its transfer to the Fiat–Shamir transform is discussed in [Completeness and Security](../../the-fiat-shamir-transformation/README.md). `docs/design/00-current-status.md` records the status of the interaction layer.

### Query bounds

- [Counted prover queries](def-counted-queries.md)

### Adaptive NARG soundness and knowledge soundness

A non-interactive argument (NARG) consists of an argument prover and an argument verifier $\mathcal{V}$, which accepts or rejects. Let $\mathcal{R}\subseteq\mathcal X\times\mathcal W$ be the relation being proved, with language $L(\mathcal{R}):=\{\mathbb{x}:\exists\mathbb{w},\ (\mathbb{x},\mathbb{w})\in\mathcal{R}\}$. An adaptive malicious argument prover $\tilde{\mathcal{P}}$ is a probabilistic algorithm that chooses both the statement $\mathbb{x}$ and its NARG string $\pi$.

As in ([Chiesa and Yogev 2024](https://snargsbook.org/), Section 7.1, Definition 7.1.1) (version 1.2), let $\lambda\in\mathbb N$ be a security parameter and $n\in\mathbb N$ an instance-size bound, for a specified size function $|\cdot|:\mathcal X\to\mathbb N$. An oracle distribution $\mathcal{D}(\lambda,n)$ samples the public oracles for these parameters. The query and answer types, oracle interpretation, NARG-string space, and algorithms may also depend on $(\lambda,n)$. Both parameters are public inputs to every algorithm, including the extractor; we suppress these inputs in the displays. The entire family is fixed before the query budget and adversary are chosen. In Lean there is no separate definition for the family: a theorem quantifies over $\lambda$, $n$, and the query budget itself, and the size condition $|\mathbb{x}|\le n$ is part of the failure event.

Write $\boldsymbol{f}$ for the public oracles specified by the NARG's model. For DSFS these are the sampled hash function, permutation and inverse $(h,p,p^{-1})\leftarrow\mathcal{D}_{\mathfrak S}$; for basic Fiat–Shamir they are the independent round functions $(f_i)_i$. These are the only public oracles in the experiment. An assignment $z\leftarrow A^{\boldsymbol{f}}$ means run $A$ with query access to these oracles. The prover and verifier use the same initialized public-oracle state, continuing that state between their executions when the specified model is stateful. The prover is a probabilistic algorithm with private randomness; the verifier uses only the public oracles. We write $b=1$ for acceptance; rejection or an absent returned bit does not satisfy this event. The symbol $\bot$ denotes a missing output or witness; by convention, $(\mathbb{x},\bot)\notin\mathcal{R}$ for every statement $\mathbb{x}$ and witness relation $\mathcal{R}$. In the probability displays below, the left column states the event and the right column specifies the experiment; the separator does not denote conditioning. Probabilities include the oracle initialization and the algorithms' private randomness.

- [Adaptive NARG soundness (Chiesa and Orrù 2025, Definition 3.5) (Chiesa and Yogev 2024, Definition 7.1.4)](def-narg-adaptive-soundness.md)
- [Adaptive NARG knowledge soundness (Chiesa and Yogev 2024, Definition 7.1.5), adapted from (Chiesa and Orrù 2025, Definition 3.6)](def-adaptive-narg-knowledge-soundness.md)

### State-restoration security

State-restoration (SR) security allows a prover to explore several continuations of an interactive execution. We consider an ordinary public-coin IP: the prover is probabilistic, every verifier message is sampled independently and uniformly, and the final verifier decision is deterministic given the statement and full transcript. The single-salt game below includes a salt from $\mathsf{Salt}$ separately in every query, while the original IP statement and verifier remain unchanged. The challenge functions below implement the restoration game. They are not an additional oracle available to the underlying IP. The family of verifier message function distributions $\mathcal{D}_{\mathrm{sr}}(s,n)$, indexed by salt-size parameter $s$ and instance-size bound $n$, is fixed for each SR security notion. The basic FS and DSFS reductions sample these functions independently and uniformly. In the probability displays below, the left column states the event and the right column specifies the experiment; the separator does not denote conditioning. The salt parameter indexes the specified carrier: for bit strings one takes $\mathsf{Salt}(s,n)=\{0,1\}^{s}$. In the DSFS specialization, $s=\delta$ measures alphabet symbols and the encoding embeds $\Sigma^{\delta}$ into the chosen salt carrier; an injective bit-string encoding requires at least $\lceil\delta\log_2|\Sigma|\rceil$ bits.

- [State-restoration prover (Chiesa and Yogev 2024, Definition 13.2.1)](def-sr-prover.md)
