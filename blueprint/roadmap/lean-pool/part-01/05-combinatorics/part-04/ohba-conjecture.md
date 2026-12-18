---
declaration: theorem
origin: cited
lean: OhbaNRW.ohba, OhbaNRW.ohba_chromatic_choosable, OhbaNRW.ohba_core, OhbaNRW.K33_not_two_choosable, OhbaNRW.cocktailParty_choosable, OhbaNRW.K222_three_choosable
statement: formalized
proof: formalized
---

# Ohba's theorem on list colouring

> Proves the Noel–Reed–Wu theorem that a finite graph on at most 2χ(G)+1 vertices has list chromatic number χ(G). The development formalizes the reduction to complete multipartite graphs, the minimal counterexample, and the construction of near-acceptable colourings. The graph K₃,₃ shows that the bound is sharp.

*Quoted from the card [LeanPool/projects/ohba-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ohba-conjecture.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`OhbaNRW.ohba`](https://leanpool.github.io/lean-pool/LeanPool/OhbaNRW/Main.html#OhbaNRW.ohba) (theorem; a main declaration), declared in [LeanPool/OhbaNRW/Main.lean, line 37](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OhbaNRW/Main.lean#L37): “Every k-colourable finite graph on at most 2k+1 vertices is k-choosable over any colour type.” Its source, as the card gives it: “Noel–Reed–Wu, arXiv:1211.1999v2, The proof of Conjecture 1.1.”
- [`OhbaNRW.ohba_chromatic_choosable`](https://leanpool.github.io/lean-pool/LeanPool/OhbaNRW/Main.html#OhbaNRW.ohba_chromatic_choosable) (theorem; a main declaration), declared in [LeanPool/OhbaNRW/Main.lean, line 82](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OhbaNRW/Main.lean#L82): “At most 2χ(G)+1 vertices guarantee equality of chromatic and list chromatic number.” Its source, as the card gives it: “Noel–Reed–Wu, arXiv:1211.1999v2, The proof of Conjecture 1.1 in chromatic-number form.”
- [`OhbaNRW.ohba_core`](https://leanpool.github.io/lean-pool/LeanPool/OhbaNRW/Main.html#OhbaNRW.ohba_core) (theorem; a main declaration), declared in [LeanPool/OhbaNRW/Main.lean, line 29](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OhbaNRW/Main.lean#L29): “For a nonempty colour type, a complete multipartite graph with at most k parts and at most 2k+1 vertices is k-choosable.” Its source, as the card gives it: “Noel–Reed–Wu, arXiv:1211.1999v2, Section 1, the complete multipartite restatement of Conjecture 1.1. The Lean version refines to k parts or applies a direct colouring when there are fewer than k vertices.”
- [`OhbaNRW.K33_not_two_choosable`](https://leanpool.github.io/lean-pool/LeanPool/OhbaNRW/Sanity.html#OhbaNRW.K33_not_two_choosable) (theorem; a main declaration), declared in [LeanPool/OhbaNRW/Sanity.lean, line 30](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OhbaNRW/Sanity.lean#L30): “The complete bipartite graph K₃,₃ is not 2-choosable.” Its source, as the card gives it: “Erdős, Rubin and Taylor, Choosability in graphs (1980), p. 127, with k = 2. The pinned upstream OhbaNRW/Sanity.lean implements the three two-element lists.”
- [`OhbaNRW.cocktailParty_choosable`](https://leanpool.github.io/lean-pool/LeanPool/OhbaNRW/Sanity.html#OhbaNRW.cocktailParty_choosable) (theorem; a main declaration), declared in [LeanPool/OhbaNRW/Sanity.lean, line 61](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OhbaNRW/Sanity.lean#L61): “The complete k-partite graph with two vertices in each part is k-choosable.” Its source, as the card gives it: “Erdős, Rubin and Taylor, Choosability in graphs (1980), pp. 152–153, the complete multipartite graph with two vertices per part. Noel–Reed–Wu cite this result as reference [4] in Section 1.”
- [`OhbaNRW.K222_three_choosable`](https://leanpool.github.io/lean-pool/LeanPool/OhbaNRW/Sanity.html#OhbaNRW.K222_three_choosable) (theorem; a main declaration), declared in [LeanPool/OhbaNRW/Sanity.lean, line 68](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OhbaNRW/Sanity.lean#L68): “The complete tripartite graph K₂,₂,₂ is 3-choosable for lists of natural numbers.” Its source, as the card gives it: “Erdős, Rubin and Taylor, Choosability in graphs (1980), pp. 152–153, specialized to three parts and lists of natural numbers.”

## Project

- Authors: Juan Pablo Traverso Gianini.
- Source: *A proof of a conjecture of Ohba* by Jonathan A. Noel, Bruce A. Reed, Hehui Wu, [doi:10.1002/jgt.21819](https://doi.org/10.1002/jgt.21819), [arXiv:1211.1999v2](https://arxiv.org/abs/1211.1999v2).
- Project repository: [jtraverso/ohba-conjecture-noel-reed-wu](https://github.com/jtraverso/ohba-conjecture-noel-reed-wu), at commit [98dcae82](https://github.com/jtraverso/ohba-conjecture-noel-reed-wu/tree/98dcae82a3cb294cfcf131118dbba1af7701e6de).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C15.
- In Lean Pool: [LeanPool/OhbaNRW](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OhbaNRW), from the card [LeanPool/projects/ohba-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ohba-conjecture.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/ohba-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ohba-conjecture.yaml)
- [Lean Pool at 8288221d: LeanPool/OhbaNRW](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OhbaNRW)
