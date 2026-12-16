---
navigation: transparent
---

# State-restoration prover… to State-restoration knowledge…

### State-restoration security

State-restoration (SR) security allows a prover to explore several continuations of an interactive execution. We consider an ordinary public-coin IP: the prover is probabilistic, every verifier message is sampled independently and uniformly, and the final verifier decision is deterministic given the statement and full transcript. The single-salt game below includes a salt from $\mathsf{Salt}$ separately in every query, while the original IP statement and verifier remain unchanged. The challenge functions below implement the restoration game. They are not an additional oracle available to the underlying IP. The family of verifier message function distributions $\mathcal{D}_{\mathrm{sr}}(s,n)$, indexed by salt-size parameter $s$ and instance-size bound $n$, is fixed for each SR security notion. The basic FS and DSFS reductions sample these functions independently and uniformly. In the probability displays below, the left column states the event and the right column specifies the experiment; the separator does not denote conditioning. The salt parameter indexes the specified carrier: for bit strings one takes $\mathsf{Salt}(s,n)=\{0,1\}^{s}$. In the DSFS specialization, $s=\delta$ measures alphabet symbols and the encoding embeds $\Sigma^{\delta}$ into the chosen salt carrier; an injective bit-string encoding requires at least $\lceil\delta\log_2|\Sigma|\rceil$ bits.

- [State-restoration prover (Chiesa and Yogev 2024, Definition 13.2.1)](def-sr-prover.md)
- [IP state-restoration game (Chiesa and Orrù 2025, Definition 3.12) (Chiesa and Yogev 2024, Definition 13.2.1)](def-ip-state-restoration-game.md)
- [State-restoration soundness (Chiesa and Orrù 2025, Definition 3.13) (Chiesa and Yogev 2024, Definition 13.2.2)](def-ip-state-restoration-soundness.md)
- [State-restoration knowledge soundness (Chiesa and Yogev 2024, Definition 13.2.3), adapted from (Chiesa and Orrù 2025, Definition 3.14)](def-sr-knowledge-soundness.md)
