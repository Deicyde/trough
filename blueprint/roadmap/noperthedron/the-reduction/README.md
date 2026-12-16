# The reduction

This chapter shows that if $\operatorname{\mathbf{P}}$ is Rupert, then there is a Rupert pair of a special form, with coordinates in a bounded set.

Lemma [exists_rup_pair](../rupert-pairs/shadows-and-the-separation-criterion/lem-exists-rup-pair.md) has already removed the translation, leaving two rotations with three parameters each. Rotating both shadows together in the screen preserves containment, so one of these six parameters is redundant. We use two parameters for the outer viewing direction and three for the relative rotation of the inner copy. We keep the outer rotation $R_o$ and record only

$$
R_o^T e_z = d\,n(u,v), \qquad R_i = R_o B_j \mathrm{Cay}(r), \qquad d>0.
$$

Here $(u,v)$ specifies the outer view (Lemma [outer_view](../cayley-coordinates/projective-views/lem-outer-view.md)), $r=(r_0,r_1,r_2)$ specifies the relative rotation within a chart, and $j\in\{0,1\}$ is the chart label (Definition [charts](two-alignment-charts/def-charts.md)). The symmetries and chart choices below restrict these five coordinates to a bounded domain while preserving a representative of every possible Rupert pair. Coordinates need not be unique on chart boundaries or at ties in the symmetry reduction.

Throughout, $g_k = R_z(2\pi k/15)$ for $k = 0, \dots, 14$; these are the rotations in $\mathcal{C}_{30}$, and $\operatorname{\mathbf{P}} = -\operatorname{\mathbf{P}}$.

- [Moves that preserve Rupert pairs](moves-that-preserve-rupert-pairs/README.md)
- [Step A: the outer view](step-a-the-outer-view/README.md)
- [Step B: the relative rotation](step-b-the-relative-rotation/README.md)
- [Two alignment charts](two-alignment-charts/README.md)
- [The reduced domain](the-reduced-domain/README.md)
- [Blowing up the alignments](blowing-up-the-alignments/README.md)
