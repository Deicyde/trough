---
declaration: theorem
origin: cited
lean: KPS2603.atMostOne_lower_bound
statement: formalized
proof: formalized
---

# The asymptotic clause lower bound for AtMostOne in 2-CNF

> Proves the conjectured asymptotic lower bound of 2n + (4 − ε)√n clauses for every 2-CNF encoding of AtMostOne on sufficiently many inputs, allowing any finite number of auxiliary variables. The proof uses majority closure of 2-CNF satisfiability, clause-counting reductions, and a real-valued induction bound for the resulting recurrence.

*Quoted from the card [LeanPool/projects/at-most-one-cnf.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/at-most-one-cnf.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`KPS2603.atMostOne_lower_bound`](https://leanpool.github.io/lean-pool/LeanPool/AtMostOneCNF/LowerBound.html#KPS2603.atMostOne_lower_bound) (theorem; a main declaration), declared in [LeanPool/AtMostOneCNF/LowerBound.lean, line 39](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/AtMostOneCNF/LowerBound.lean#L39): “For every ε > 0, sufficiently large n, and any finite number of auxiliary Boolean variables, every 2-CNF whose satisfying assignments project exactly to AtMostOne on the n input variables has at least 2n + (4 − ε)√n distinct clauses.” Its source, as the card gives it: “Le, Every 2-CNF Encoding of AtMostOne Has at Least 2n + 4 sqrt(n) - o(sqrt(n)) Clauses, NOTE.pdf at the pinned revision. The conjecture and definition of encoding are in Krapivin, Przybocki, and Subercaseaux, arXiv:2603.28954v2, Section 6 and Definition 1.”

## Project

- Authors: Linh V. H. Le.
- Source: *Every 2-CNF Encoding of AtMostOne Has at Least 2n + 4 sqrt(n) - o(sqrt(n)) Clauses*.
- Project repository: [linh-math-proofs/krapivin-2cnf-at-most-one](https://github.com/linh-math-proofs/krapivin-2cnf-at-most-one), at commit [248ddbb1](https://github.com/linh-math-proofs/krapivin-2cnf-at-most-one/tree/248ddbb15c9d0af7827a100b18d832f546772bf5).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 68Q17, 03B05.
- In Lean Pool: [LeanPool/AtMostOneCNF](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/AtMostOneCNF), from the card [LeanPool/projects/at-most-one-cnf.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/at-most-one-cnf.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/at-most-one-cnf.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/at-most-one-cnf.yaml)
- [Lean Pool at 8288221d: LeanPool/AtMostOneCNF](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/AtMostOneCNF)
