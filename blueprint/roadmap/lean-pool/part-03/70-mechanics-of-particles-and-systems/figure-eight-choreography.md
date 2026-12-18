---
declaration: theorem
origin: cited
lean: Figure8.chenciner_montgomery, Figure8.figure_eight_convex_lobes, Figure8.figure_eight_near_demo
statement: formalized
proof: formalized
---

# The figure-eight choreography of the three-body problem

> Constructs a figure-eight choreography of three equal masses in the plane at a positive period, with the figure-eight specified by its symmetries, a right lobe in the right half-plane and a simple loop. The proof is computer-assisted and checked entirely by the Lean kernel. Symmetric shooting from the Euler configuration reduces existence to a zero of a four-dimensional map. Integer fixed-point interval arithmetic with a validated Taylor integrator and a secant layer encloses that map, and a Krawczyk test with an exact rational inverse finds the zero. Kernel-checked curvature bounds and a planar argument show the lobes are convex. A third theorem shows the orbit stays within 1/100 of a published Fourier curve. The Lagrange circle is checked as a sanity test of the conventions.

*Quoted from the card [LeanPool/projects/figure-eight-choreography.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/figure-eight-choreography.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Figure8.chenciner_montgomery`](https://leanpool.github.io/lean-pool/LeanPool/FigureEight/ChencinerMontgomery.html#Figure8.chenciner_montgomery) (theorem; a main declaration), declared in [LeanPool/FigureEight/ChencinerMontgomery.lean, line 54](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FigureEight/ChencinerMontgomery.lean#L54): “There is a periodic figure-eight choreography of three equal masses in the plane under Newtonian gravity, collision-free for all time, with the symmetries of the figure-eight and with each lobe a simple loop on one side of the vertical axis.” Its source, as the card gives it: “Chenciner and Montgomery, Ann. of Math. 152 (2000), §2. Lean formalizes the existence conclusion at some positive period by computer-assisted shooting. The paper's variational theorem allows a prescribed period and states the zero center of mass and zero total angular momentum conditions explicitly.”
- [`Figure8.figure_eight_convex_lobes`](https://leanpool.github.io/lean-pool/LeanPool/FigureEight/ConvexLobes.html#Figure8.figure_eight_convex_lobes) (theorem; a main declaration), declared in [LeanPool/FigureEight/ConvexLobes.lean, line 49](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FigureEight/ConvexLobes.lean#L49): “There is such a figure-eight whose right lobe is the boundary of a convex set with nonempty interior.” Its source, as the card gives it: “Fujiwara and Montgomery, Pacific J. Math. 219 (2005), Theorem 1 and §2, prove convexity for the variational orbit. Lean proves convexity for the orbit constructed by shooting.”
- [`Figure8.figure_eight_near_demo`](https://leanpool.github.io/lean-pool/LeanPool/FigureEight/NearDemo.html#Figure8.figure_eight_near_demo) (theorem; a main declaration), declared in [LeanPool/FigureEight/NearDemo.lean, line 46](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FigureEight/NearDemo.lean#L46): “There is such a figure-eight that stays within 1/100 of the truncated Fourier series drawn for it by Dan Gries' n-body choreography demo, run at the matching speed.” Its source, as the card gives it: “Statement and certificate in the source repository (theorem Figure8.figure_eight_near_demo).”

## Project

- Authors: Xuanji.
- Source: *A remarkable periodic solution of the three-body problem in the case of equal masses*, [doi:10.2307/2661357](https://doi.org/10.2307/2661357), [arXiv:math/0011268](https://arxiv.org/abs/math/0011268), [https://github.com/ldct/choreography/tree/e45bb65](https://github.com/ldct/choreography/tree/e45bb65).
- Project repository: [ldct/choreography](https://github.com/ldct/choreography), at commit [e45bb651](https://github.com/ldct/choreography/tree/e45bb6517cafa45c76b741a892fd17562aae415a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 70F07, 37C27, 65G40.
- In Lean Pool: [LeanPool/FigureEight](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FigureEight), from the card [LeanPool/projects/figure-eight-choreography.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/figure-eight-choreography.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/figure-eight-choreography.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/figure-eight-choreography.yaml)
- [Lean Pool at 8288221d: LeanPool/FigureEight](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FigureEight)
