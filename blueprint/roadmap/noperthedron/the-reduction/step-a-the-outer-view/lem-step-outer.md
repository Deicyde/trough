---
declaration: lemma
origin: cited
lean: Cayley.step_flip, Cayley.step_azimuth, Cayley.step_wedge
statement: formalized
proof: formalized
---

# step_outer

If there is a Rupert pair in $SO(3)$, then there is one with $R_o^T e_z=d\,n(u,v)$ for some $d>0$ and $u,v\in[0,1]$.

## Depends on

- [Common left factor](../moves-that-preserve-rupert-pairs/lem-move-left.md)
- [Symmetries](../moves-that-preserve-rupert-pairs/lem-move-sym.md)
- [outer_view](../../cayley-coordinates/projective-views/lem-outer-view.md)
- [sin_wedge](../../irrational-data/lem-sin-wedge.md)

## Proof

Let $n$ be the view (third row) of $R_o$. Applying $R_x(\pi)$ on the left if necessary (Lemma [Common left factor](../moves-that-preserve-rupert-pairs/lem-move-left.md)) makes $n_z \ge 0$. Let $(x_k,y_k)$ be the first two coordinates of the view of $R_o g_k$, and write $\theta=2\pi/15$. Choose $k$ maximizing $x_k+x_{k+1}$ among the 15 adjacent pairs of symmetry rays. Comparing with the previous pair gives $x_{k+1}\ge x_{k-1}$, and comparing with the next gives $x_k\ge x_{k+2}$. Since $x_{k+1}-x_{k-1}=2\sin(\theta)\,y_k$, we have $y_k\ge0$ and $y_{k+1}\le0$. Thus

$$
0\le y_k\cos\theta\le x_k\sin\theta.
$$

This gives $x_k\ge0$ and $y_k\le\tfrac{57}{128}x_k$ (Lemma [sin_wedge](../../irrational-data/lem-sin-wedge.md)), including at the pole. By Lemma [Symmetries](../moves-that-preserve-rupert-pairs/lem-move-sym.md) we may replace $R_o$ by $R_o g_k$. Apply Lemma [outer_view](../../cayley-coordinates/projective-views/lem-outer-view.md) to the resulting third row.

## Lean

Formalized as [`Cayley.step_flip`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.step_flip), [`Cayley.step_azimuth`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.step_azimuth), [`Cayley.step_wedge`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.step_wedge).

## Sources

- [Noperthedron blueprint: chapters/reduction.tex, line 72](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/reduction.tex#L72)
