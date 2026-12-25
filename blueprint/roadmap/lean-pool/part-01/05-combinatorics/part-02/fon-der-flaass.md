---
declaration: theorem
origin: cited
lean: FonDerFlaassV2.fdf_exact_all_N, FonDerFlaassV2.balanced_complement_card, FonDerFlaassV2.balanced_representation_of_multipartite_extremizer
statement: formalized
proof: formalized
---

# Exact Fon-Der-Flaass bounds at every order

> An oriented graph with no induced directed four-cycle determines a family of triples with no isolated vertex and no vertex of outdegree two within the triple. This project proves exact finite upper bounds, with attainment, for this family at every order. It also proves the complementary Turán bound, local stability and structural results for extremizers, including balanced representation by at most two vertex transfers for complete multipartite shadows.

*Quoted from the card [LeanPool/projects/fon-der-flaass.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/fon-der-flaass.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`FonDerFlaassV2.fdf_exact_all_N`](https://leanpool.github.io/lean-pool/LeanPool/FonDerFlaass/AllOrders/Main.html#FonDerFlaassV2.fdf_exact_all_N) (theorem; a main declaration), declared in [LeanPool/FonDerFlaass/AllOrders/Main.lean, line 69](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FonDerFlaass/AllOrders/Main.lean#L69): “At every order, an oriented graph without an induced directed four-cycle satisfies the exact doubled upper bound on the number of selected triples.” Its source, as the card gives it: “Exact bound at every order”
- [`FonDerFlaassV2.balanced_complement_card`](https://leanpool.github.io/lean-pool/LeanPool/FonDerFlaass/AllOrders/Complement.html#FonDerFlaassV2.balanced_complement_card) (theorem; a main declaration), declared in [LeanPool/FonDerFlaass/AllOrders/Complement.lean, line 64](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FonDerFlaass/AllOrders/Complement.lean#L64): “A balanced cyclic tripartite orientation attains the complementary bound at every order.” Its source, as the card gives it: “Attainment and blow-up optimality”
- [`FonDerFlaassV2.balanced_representation_of_multipartite_extremizer`](https://leanpool.github.io/lean-pool/LeanPool/FonDerFlaass/AllOrders/BalancedRepresentation.html#FonDerFlaassV2.balanced_representation_of_multipartite_extremizer) (theorem; a main declaration), declared in [LeanPool/FonDerFlaass/AllOrders/BalancedRepresentation.lean, line 858](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FonDerFlaass/AllOrders/BalancedRepresentation.lean#L858): “Starting from a complete multipartite extremizer on at least seven vertices, at most two uniform single-vertex transfers produce a clean balanced tripartite orientation with the same family of labelled triples.” Its source, as the card gives it: “Balanced representation”

## Project

- Authors: Haozun Huang.
- Source: *Exact Fon-Der-Flaass Bounds at Every Order* by Haozun Huang, [doi:10.5281/zenodo.25372749](https://doi.org/10.5281/zenodo.25372749), [https://github.com/u5n/fon-der-flaass-conjecture/blob/3c2df05819d45a7952403be15322b87024e4fe89/paper/fon-der-flaass-conjecture.pdf](https://github.com/u5n/fon-der-flaass-conjecture/blob/3c2df05819d45a7952403be15322b87024e4fe89/paper/fon-der-flaass-conjecture.pdf).
- Project repository: [u5n/fon-der-flaass-conjecture](https://github.com/u5n/fon-der-flaass-conjecture), at commit [3c2df058](https://github.com/u5n/fon-der-flaass-conjecture/tree/3c2df05819d45a7952403be15322b87024e4fe89).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C35, 05C65.
- In Lean Pool: [LeanPool/FonDerFlaass](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FonDerFlaass), from the card [LeanPool/projects/fon-der-flaass.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/fon-der-flaass.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/fon-der-flaass.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/fon-der-flaass.yaml)
- [Lean Pool at 51313807: LeanPool/FonDerFlaass](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FonDerFlaass)
