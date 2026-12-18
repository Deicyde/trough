---
declaration: theorem
origin: cited
lean: IrregularRegular.exact_degree_histogram, IrregularRegular.degree_histogram_within_one
statement: formalized
proof: formalized
---

# Irregular subgraphs of regular graphs

> Realizes prescribed nearly uniform degree histograms by spanning subgraphs of finite regular graphs. The proof develops finite binomial convolution bounds, concentration for dependent edge counts, and vertex-disjoint edge corrections.

*Quoted from the card [LeanPool/projects/irregular-regular-graphs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/irregular-regular-graphs.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`IrregularRegular.exact_degree_histogram`](https://leanpool.github.io/lean-pool/LeanPool/IrregularRegular/MainTheorems.html#IrregularRegular.exact_degree_histogram) (theorem; a main declaration), declared in [LeanPool/IrregularRegular/MainTheorems.lean, line 23](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/IrregularRegular/MainTheorems.lean#L23): “For every positive ε and all sufficiently large n, every d-regular graph on n vertices with 2 ≤ d ≤ n^(1/12 − ε) has a spanning subgraph realizing any nonnegative degree histogram on 0 through d whose total is n, whose weighted sum is even, and whose entries differ from n/(d+1) by at most one.” Its source, as the card gives it: “Cao, Tang, and Wu, Theorem 2.1.”
- [`IrregularRegular.degree_histogram_within_one`](https://leanpool.github.io/lean-pool/LeanPool/IrregularRegular/MainTheorems.html#IrregularRegular.degree_histogram_within_one) (theorem; a main declaration), declared in [LeanPool/IrregularRegular/MainTheorems.lean, line 41](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/IrregularRegular/MainTheorems.lean#L41): “Under the same size and degree hypotheses, a spanning subgraph exists whose degree histogram differs from n/(d+1) by at most one in each entry.” Its source, as the card gives it: “Cao, Tang, and Wu, Theorem 2.1 and its additive-one consequence.”

## Project

- Authors: Quanyu Tang.
- Source: *Irregular subgraph in a regular graph*, [arXiv:2607.06465v1](https://arxiv.org/abs/2607.06465v1).
- Project repository: [QuanyuTang-alt/irregular-regular-graphs-palomar](https://github.com/QuanyuTang-alt/irregular-regular-graphs-palomar), at commit [a0eb96f1](https://github.com/QuanyuTang-alt/irregular-regular-graphs-palomar/tree/a0eb96f111693d7546164584198627f74fe9dede).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C07, 05D40, 05C35.
- In Lean Pool: [LeanPool/IrregularRegular](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/IrregularRegular), from the card [LeanPool/projects/irregular-regular-graphs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/irregular-regular-graphs.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/irregular-regular-graphs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/irregular-regular-graphs.yaml)
- [Lean Pool at 8288221d: LeanPool/IrregularRegular](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/IrregularRegular)
