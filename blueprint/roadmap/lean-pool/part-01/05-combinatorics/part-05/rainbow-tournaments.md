---
declaration: theorem
origin: cited
lean: RainbowTournaments.counterexample, RainbowTournaments.not_conjecture
statement: formalized
proof: formalized
---

# Rainbow-connected tournaments without Hamilton transversals

> Disproves the conjecture in Section 5 of Chakraborti, Kim, Lee, and Seo. For each n ≥ 7 there is a color-indexed family of n tournaments on the same n vertices, with repetitions allowed, which has rainbow directed paths between every distinct ordered pair but admits no transversal Hamilton cycle. The proof removes loops from rainbow walks and analyzes the two possible color matchings across the cuts of an explicit family of tournament orientations.

*Quoted from the card [LeanPool/projects/rainbow-tournaments.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/rainbow-tournaments.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`RainbowTournaments.counterexample`](https://leanpool.github.io/lean-pool/LeanPool/RainbowTournaments/Main.html#RainbowTournaments.counterexample) (theorem; a main declaration), declared in [LeanPool/RainbowTournaments/Main.lean, line 20](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RainbowTournaments/Main.lean#L20): “For every n ≥ 7, there is a family indexed by Fin n of tournaments on Fin n that is strongly rainbow-connected and has no transversal directed Hamilton cycle.” Its source, as the card gives it: “Le’s pinned note, Theorem 1, combining the connectivity and cut arguments.”
- [`RainbowTournaments.not_conjecture`](https://leanpool.github.io/lean-pool/LeanPool/RainbowTournaments/Main.html#RainbowTournaments.not_conjecture) (theorem; a main declaration), declared in [LeanPool/RainbowTournaments/Main.lean, line 27](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RainbowTournaments/Main.lean#L27): “There is no eventual threshold guaranteeing a transversal directed Hamilton cycle for every strongly rainbow-connected family of n tournaments on n vertices.” Its source, as the card gives it: “Chakraborti, Kim, Lee, and Seo, Section 5, with the negative answer in Le’s Theorem 1.”

## Project

- Authors: Linh V. H. Le.
- Source: *Strongly rainbow-connected tournament systems without a transversal Hamilton cycle*, [https://github.com/linh-math-proofs/chakraborti-kim-lee-seo-strongly-rainbow-connected/blob/448013ba31fce57abc47eee8cce50e60c49015f5/NOTE.pdf](https://github.com/linh-math-proofs/chakraborti-kim-lee-seo-strongly-rainbow-connected/blob/448013ba31fce57abc47eee8cce50e60c49015f5/NOTE.pdf).
- Project repository: [linh-math-proofs/chakraborti-kim-lee-seo-strongly-rainbow-connected](https://github.com/linh-math-proofs/chakraborti-kim-lee-seo-strongly-rainbow-connected), at commit [448013ba](https://github.com/linh-math-proofs/chakraborti-kim-lee-seo-strongly-rainbow-connected/tree/448013ba31fce57abc47eee8cce50e60c49015f5).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C20, 05C38, 05C70.
- In Lean Pool: [LeanPool/RainbowTournaments](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RainbowTournaments), from the card [LeanPool/projects/rainbow-tournaments.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/rainbow-tournaments.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/rainbow-tournaments.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/rainbow-tournaments.yaml)
- [Lean Pool at e17b2049: LeanPool/RainbowTournaments](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RainbowTournaments)
