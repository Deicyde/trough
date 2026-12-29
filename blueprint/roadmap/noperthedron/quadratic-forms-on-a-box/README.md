# Quadratic forms on a box

Fix a normal and an inner point. The comparison depends only on the two free face coordinates and the radius $\rho$. We lift these three coordinates to $p=(1,r_x,r_y,r_z,\rho)$ where $r=\rho c$. Although the lift is nonlinear, it is affine in each variable separately.

- [Polarization of the gap](def-polar-gap.md)

The two normals share a single vector calculation. Write $p=(\alpha,u,\rho)$ and $p'=(\beta,v,\rho')$. The polarization of $D$ is $d=\alpha \beta+u\cdot v$. Polarizing the numerator of $\mathrm{Cay}(r)\hat S$ gives

$$
(\alpha \beta -u\cdot v)\hat S+u(v\cdot\hat S)+v(u\cdot\hat S)
+(\alpha v+\beta u)\times\hat S.
$$

At contact subtract $d\hat S$ from this vector and replace the factor $2\rho$ in the margin by $\alpha \rho'+\beta \rho$. The checker applies $B_j$ once and uses the resulting vector for both dot products.

- [Corner interpolation](lem-lift-cube.md)
- [Packed Bernstein coefficients](lem-polar-packed.md)
- [Nonnegativity on the box](thm-polar-bound.md)
