# Cayley coordinates

Angles make rotation matrices transcendental functions of the coordinates. Cayley coordinates make them rational, so that every quantity in the case analysis becomes a polynomial after clearing positive denominators.

- [cayley](def-cayley.md)

The numerator $N(r)$ is a polynomial with integer coefficients, defined over any commutative ring, and the denominator is positive.

Geometrically, if $a$ is a unit vector and $-\pi < \theta < \pi$, then $r = \tan(\theta/2)\,a$ gives the rotation through angle $\theta$ about $a$. In particular, $r = 0$ gives the identity, and small $r$ describes a small rotation. A single Cayley chart misses rotations through angle $\pi$; the chart bases in Definition [charts](../the-reduction/two-alignment-charts/def-charts.md) allow the reduction to cover each symmetry orbit using bounded Cayley coordinates.

- [cayley_so3](lem-cayley-so3.md)
- [Rodrigues form](lem-cayley-rodrigues.md)

Substitute $r=\rho c$ in the Rodrigues formula. Both terms of $D(r)(\mathrm{Cay}(r) S - S)$ contain a factor $\rho$. This gives the contact identity in Lemma [Paired contact](../boxes-and-leaf-certificates/witness-leaves/lem-paired.md).

- [cayley_trace](lem-cayley-trace.md)
- [cayley_surj](thm-cayley-surj.md)
- [Projective views](projective-views/README.md)
