---
declaration: theorem
origin: cited
lean: SidorenkoConjecture.sidorenko_conjecture.variants.complete_bipartite, SidorenkoConjecture.sidorenko_conjecture.variants.even_cycle, SidorenkoConjecture.sidorenko_tree, SidorenkoConjecture.sidorenko_conjecture.variants.path_blakley_roy, SidorenkoConjecture.sidorenko_completeBipartiteGraph_graphon, SidorenkoConjecture.sidorenko_even_cycle_graphon, SidorenkoConjecture.sidorenko_tree_graphon
statement: formalized
proof: formalized
---

# Finite-graph and graphon cases of Sidorenko's conjecture

> Proves Sidorenko's homomorphism-density inequality for complete bipartite graphs, even cycles, and trees in finite target graphs and in graphons on the unit interval. Includes the finite path case, a graph consequence of the Blakley–Roy inequality, and a transfer from symmetric matrix inequalities to graphon inequalities through uniform step approximations.

*Quoted from the card [LeanPool/projects/sidorenko-cases.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/sidorenko-cases.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SidorenkoConjecture.sidorenko_conjecture.variants.complete_bipartite`](https://leanpool.github.io/lean-pool/LeanPool/SidorenkoCases.html#SidorenkoConjecture.sidorenko_conjecture.variants.complete_bipartite) (theorem; a main declaration), declared in [LeanPool/SidorenkoCases.lean, line 68](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases.lean#L68): “The density of homomorphisms from a complete bipartite graph into a nonempty finite graph is at least the target edge density to the number of edges.” Its source, as the card gives it: “Sidorenko (1993), the complete bipartite case.”
- [`SidorenkoConjecture.sidorenko_conjecture.variants.even_cycle`](https://leanpool.github.io/lean-pool/LeanPool/SidorenkoCases.html#SidorenkoConjecture.sidorenko_conjecture.variants.even_cycle) (theorem; a main declaration), declared in [LeanPool/SidorenkoCases.lean, line 77](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases.lean#L77): “The density of homomorphisms from a cycle of even length at least four into a nonempty finite graph has the same edge-density lower bound.” Its source, as the card gives it: “Sidorenko (1993), the even cycle case.”
- [`SidorenkoConjecture.sidorenko_tree`](https://leanpool.github.io/lean-pool/LeanPool/SidorenkoCases.html#SidorenkoConjecture.sidorenko_tree) (theorem; a main declaration), declared in [LeanPool/SidorenkoCases.lean, line 85](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases.lean#L85): “The edge-density lower bound holds for every finite tree into a nonempty finite graph.” Its source, as the card gives it: “Sidorenko (1993), the tree case. The Lean proof uses entropy.”
- [`SidorenkoConjecture.sidorenko_conjecture.variants.path_blakley_roy`](https://leanpool.github.io/lean-pool/LeanPool/SidorenkoCases.html#SidorenkoConjecture.sidorenko_conjecture.variants.path_blakley_roy) (theorem; a main declaration), declared in [LeanPool/SidorenkoCases.lean, line 93](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases.lean#L93): “The edge-density lower bound holds for finite paths of every order.” Its source, as the card gives it: “The adjacency-matrix consequence of Blakley and Roy (1965), DOI: 10.1090/S0002-9939-1965-0184950-9. The Lean proof specializes the tree theorem.”
- [`SidorenkoConjecture.sidorenko_completeBipartiteGraph_graphon`](https://leanpool.github.io/lean-pool/LeanPool/SidorenkoCases.html#SidorenkoConjecture.sidorenko_completeBipartiteGraph_graphon) (theorem; a main declaration), declared in [LeanPool/SidorenkoCases.lean, line 61](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases.lean#L61): “The homomorphism density of any complete bipartite graph in a graphon on the unit interval is at least the corresponding power of its edge density.” Its source, as the card gives it: “Sidorenko (1993), in the graphon formulation.”
- [`SidorenkoConjecture.sidorenko_even_cycle_graphon`](https://leanpool.github.io/lean-pool/LeanPool/SidorenkoCases.html#SidorenkoConjecture.sidorenko_even_cycle_graphon) (theorem; a main declaration), declared in [LeanPool/SidorenkoCases.lean, line 52](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases.lean#L52): “The graphon inequality holds for each even cycle of length at least four. The Lean statement also covers the two-vertex cycle graph, which is a single edge.” Its source, as the card gives it: “Sidorenko (1993), in the graphon formulation.”
- [`SidorenkoConjecture.sidorenko_tree_graphon`](https://leanpool.github.io/lean-pool/LeanPool/SidorenkoCases.html#SidorenkoConjecture.sidorenko_tree_graphon) (theorem; a main declaration), declared in [LeanPool/SidorenkoCases.lean, line 43](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases.lean#L43): “The graphon inequality holds for every finite tree.” Its source, as the card gives it: “Sidorenko (1993), in the graphon formulation. The Lean proof transfers a weighted finite entropy bound through step approximation.”

## Project

- Authors: Eonwoo Yoo.
- Source: *A correlation inequality for bipartite graphs*, [doi:10.1007/BF02988307](https://doi.org/10.1007/BF02988307).
- Project repository: [yooeonwoo/sidorenko-conjecture-cases-lean](https://github.com/yooeonwoo/sidorenko-conjecture-cases-lean), at commit [ff6b5508](https://github.com/yooeonwoo/sidorenko-conjecture-cases-lean/tree/ff6b550885f9a64971bfdcb8572c1699ab5f6b01).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C35, 05C05.
- In Lean Pool: [LeanPool/SidorenkoCases](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases), from the card [LeanPool/projects/sidorenko-cases.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/sidorenko-cases.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/sidorenko-cases.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/sidorenko-cases.yaml)
- [Lean Pool at babbe95b: LeanPool/SidorenkoCases](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SidorenkoCases)
