---
declaration: theorem
origin: cited
lean: IndependentDominationCKKO.independentDominationEven, IndependentDominationCKKO.independentDominationOdd
statement: formalized
proof: formalized
---

# Independent domination in graphs with bounded maximum degree

> Proves the even and odd maximum-degree forms of Cho, Kim, Kim and Oum's bound on the independent domination number of a finite simple graph with positive minimum degree. The proof uses edge reductions that lift independent dominating sets and a neighborhood-deletion argument that counts newly isolated vertices.

*Quoted from the card [LeanPool/projects/independent-domination-ckko.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/independent-domination-ckko.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`IndependentDominationCKKO.independentDominationEven`](https://leanpool.github.io/lean-pool/LeanPool/IndependentDominationCKKO.html#IndependentDominationCKKO.independentDominationEven) (theorem; a main declaration), declared in [LeanPool/IndependentDominationCKKO.lean, line 33](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/IndependentDominationCKKO.lean#L33): “For a finite simple graph with positive minimum degree, if the maximum degree D is even, the independent domination number i and the order n satisfy (D + 2)^2 times i at most (D^2 + 4) times n.” Its source, as the card gives it: “Corollary 1.3, bound for even maximum degree”
- [`IndependentDominationCKKO.independentDominationOdd`](https://leanpool.github.io/lean-pool/LeanPool/IndependentDominationCKKO.html#IndependentDominationCKKO.independentDominationOdd) (theorem; a main declaration), declared in [LeanPool/IndependentDominationCKKO.lean, line 40](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/IndependentDominationCKKO.lean#L40): “For a finite simple graph with positive minimum degree, if the maximum degree D is odd, the independent domination number i and the order n satisfy (D + 1)(D + 3) times i at most (D^2 + 3) times n.” Its source, as the card gives it: “Corollary 1.3, bound for odd maximum degree”

## Project

- Authors: Eonwoo Yoo.
- Source: *Independent domination of graphs with bounded maximum degree* by Eun-Kyung Cho, Jinha Kim, Minki Kim, Sang-il Oum, [doi:10.1016/j.jctb.2022.10.004](https://doi.org/10.1016/j.jctb.2022.10.004), [arXiv:2202.09594v2](https://arxiv.org/abs/2202.09594v2).
- Project repository: [yooeonwoo/independent-domination-ckko-lean](https://github.com/yooeonwoo/independent-domination-ckko-lean), at commit [1a5f1d59](https://github.com/yooeonwoo/independent-domination-ckko-lean/tree/1a5f1d5928a86473b16ddc08cf84f3cd13dc30d1).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C69.
- In Lean Pool: [LeanPool/IndependentDominationCKKO](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/IndependentDominationCKKO), from the card [LeanPool/projects/independent-domination-ckko.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/independent-domination-ckko.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/independent-domination-ckko.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/independent-domination-ckko.yaml)
- [Lean Pool at babbe95b: LeanPool/IndependentDominationCKKO](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/IndependentDominationCKKO)
