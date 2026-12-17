# WaveVectorSpace

The folder [Physlib/SpaceAndTime/WaveVectorSpace/](https://github.com/leanprover-community/physlib/tree/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace): 6 modules, an article each, in path order with Basic.lean first in its folder.

The repository's API map for this folder, *Wavevector space* ([Physlib/SpaceAndTime/WaveVectorSpace/API-map.md](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/API-map.md)): its Content section, with the sentences it marks as not yet formalized left out (…). A citation \[n\] links the module its n-th Lean reference names.

*Content (Alpha)*

> ### Wavevectors and their basic structure
>
> A wavevector is identified by its $d$ real coordinates. [\[1\]](basic.md) Wavevector space has a distinguished zero and is a vector space over the reals: wavevectors may be added, subtracted and multiplied by real numbers. [\[2\]](basic.md) It has both a norm and inner product structure with which it is isometric to standard $d$-dimensional Euclidean space. [\[3\]](basic.md) It has an orthonormal set of basis vectors, and for each basis vector there is a corresponding coordinate function given by orthogonal projection. [\[4\]](basic.md) Wavevectors carry units of inverse-length and are rescaled under a change of inverse-length unit. [\[5\]](basic.md)
>
> ### Derivatives
>
> Functions from wavevector space into a normed space can be differentiated along the coordinate directions; the partial derivatives satisfy the usual linearity properties, product rule and power rule. [\[6\]](derivatives-basic.md) …
>
> ### Duality with Space
>
> There is a natural pairing of wavevector space with spatial displacements in Space \{1}: for a given wavevector $k$ and point in space $x$ the pairing $k\cdot x = \sum_i k_ix^i$ gives the phase difference relative to some fixed reference point. [\[7\]](dualpairing.md) Fixing a wavevector $k$ gives its dual functional $x \mapsto k\cdot x$ on space and similarly fixing a displacement $x$ gives its dual functional $k \mapsto k\cdot x$ on wavevector space. [\[8\]](dualpairing.md) …
>
> ### Fourier transforms
>
> The Fourier transform (FT) takes a suitably nice function of space to a function of wavevector, resolving its spatial dependence into plane-wave components; the inverse Fourier transform (IFT) reconstructs the spatial function from those components. \[9\] Under suitable regularity and integrability assumptions, the FT maps derivatives with respect to space to multiplication by wavevector and *vice versa* [\[10\]](fourier-basic.md) , the FT and IFT are in fact left and right inverses with a consistent choice of normalization \[11\] , and the FT and IFT are continuously differentiable [\[12\]](fourier-basic.md) . The FT and IFT between Schwartz spaces are continuous linear maps, and together comprise a continuous linear equivalence when the target space is complete. [\[13\]](fourier-schwartzmap.md) The FT and IFT between $L^2$ spaces are bundled as a continuous linear equivalence which preserves inner products up to a multiplicative constant. [\[14\]](fourier-l2space.md) For a certain choice of parameter the Fourier transform between $L^2$ spaces is upgraded to a linear isometry equivalence. [\[15\]](fourier-l2space.md)

Its references:

> - \{1\} Space API map — [Physlib/SpaceAndTime/Space/API-map.md](../space/README.md)

- [Wave Vector Space](basic.md)
- [Duality of `Space` and `WaveVectorSpace`](dualpairing.md)

Modules in [Derivatives/](https://github.com/leanprover-community/physlib/tree/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Derivatives):

- [Derivatives on `WaveVectorSpace`](derivatives-basic.md)

Modules in [Fourier/](https://github.com/leanprover-community/physlib/tree/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Fourier):

- [Fourier transforms between `Space` and `WaveVectorSpace`](fourier-basic.md)
- [Fourier transforms between `L²(Space d, E)` and `L²(WaveVectorSpace d, E)`](fourier-l2space.md)
- [Fourier transforms between `𝓢(Space d, E)` and `𝓢(WaveVectorSpace d, E)`](fourier-schwartzmap.md)
