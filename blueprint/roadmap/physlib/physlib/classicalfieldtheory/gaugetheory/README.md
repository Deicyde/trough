# GaugeTheory

The folder [Physlib/ClassicalFieldTheory/GaugeTheory/](https://github.com/leanprover-community/physlib/tree/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory): 4 modules, an article each, in path order with Basic.lean first in its folder.

The repository's API map for this folder, *Gauge theory* ([Physlib/ClassicalFieldTheory/GaugeTheory/API-map.md](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/API-map.md)): its Content section, with the sentences it marks as not yet formalized left out (…). A citation \[n\] links the module its n-th Lean reference names.

*Content (Alpha)*

> ### Geometric formulation
>
> Geometrically, a gauge theory is described in terms of a principal bundle with the gauge group G as its fiber, whose gauge transformations are the continuous, fiber-preserving maps of the bundle that commute with the right action of G. \[19\] Gauge transformations form a group. \[20\] …
>
> Over spacetime we work with the trivial bundle, the product of spacetime with the gauge group. \[21\] On the trivial bundle a connection is determined by its restriction to the identity section, the gauge potential A, a one-form on spacetime with values in the Lie algebra of the gauge group. \[22\] The gauge transformations of the trivial bundle are exactly the continuous maps from spacetime to the gauge group. \[23\] Transporting the connection by a smooth gauge transformation U and restricting it again gives the transformation law A ↦ Ad\_U A − (∂U) U⁻¹, an action of the smooth gauge transformations on potentials. \[24\] For a unitary gauge group A is anti-Hermitian, so a = −i A is Hermitian. \[25\] In terms of a the law reads a ↦ U a U⁻¹ + i (∂U) U⁻¹. \[26\]
>
> ### Local formulation
>
> Despite the geometric formulation being global, in practice gauge theories are often described locally. This local formulation is what is commonly used in physics, particularly in the context of electromagnetism and the Standard Model. Here one is much less reliant on certain choices one has to make regarding for example the regularity of the fields associated with the principal bundle.
>
> #### The abelian theory
>
> In electromagnetism the gauge field is the electromagnetic potential \{1}, a Lorentz-vector-valued field on spacetime, and its field strength is built from that potential. [\[2\]](../../electromagnetism/kinematics/empotential.md)[\[3\]](../../electromagnetism/kinematics/fieldstrength.md) A gauge transformation shifts the potential by the gradient of a scalar \{2}, and the pure-gauge potential is the shift of zero. [\[4\]](../../electromagnetism/kinematics/gaugetransformation.md) Gauge transformations leave the field strength invariant. [\[5\]](../../electromagnetism/kinematics/gaugetransformation.md) In particular a pure-gauge potential has vanishing field strength, and this relies on raising the index of the gradient with the Minkowski metric: the bare gradient of a scalar can have nonzero field strength. [\[6\]](../../electromagnetism/kinematics/gaugetransformation.md) Gauge transformations compose: the trivial shift is the identity and successive shifts add. [\[7\]](../../electromagnetism/kinematics/gaugetransformation.md) They commute with the action of the Lorentz group. [\[8\]](../../electromagnetism/kinematics/gaugetransformation.md)
>
> #### Global gauge groups
>
> We define a global gauge group of a gauge theory as a closed group of invertible complex matrices, a matrix Lie group, whose elements are the global gauge transformations. [\[15\]](globalgaugegroup-basic.md) A group cut out of the matrices by closed conditions, such as unitarity or a fixed determinant, is built from the closed submonoid those conditions define. For unitary conditions an invertible matrix lies in the group exactly when it satisfies them. \[16\] SU(n) is such a group, the special unitary n × n matrices acting on the n components of a field in the fundamental representation. [\[17\]](globalgaugegroup-su.md) U(1) is the group of unitary 1 × 1 matrices, the phases acting on a charged field. [\[27\]](globalgaugegroup-u1.md) The product of two global gauge groups is the group of block-diagonal matrices diag(g₁, g₂), with g₁ and g₂ in the two groups. [\[18\]](globalgaugegroup-prod.md)
>
> #### Gauge jets
>
> A local Lagrangian sees a gauge transformation only through its action on the fields and finitely many of their derivatives at a point x, and so only through its Taylor series at x, its jet. For a global gauge group G with Lie algebra 𝔤, a Lie algebra jet is a matrix of formal Taylor series whose derivatives at x all lie in 𝔤, and these jets form a Lie algebra 𝔤\_J over ℝ. \[9\] A gauge jet is an invertible matrix of formal Taylor series U whose value at x lies in G and for which (∂\_μ U) U⁻¹ is a Lie algebra jet, and the gauge jets form a group G\_J. \[10\] Evaluation at x is a homomorphism from G\_J to G, and a global gauge transformation g ∈ G gives a constant jet whose value at x is g. \[11\] In the same way a Lie algebra jet has a value in 𝔤, and c ∈ 𝔤 gives a constant jet with value c. \[12\]
>
> When a gauge field transforms, the right Maurer–Cartan form ω\_μ = (∂\_μ U) U⁻¹ supplies the inhomogeneous term. Its cocycle law describes how that term combines under successive gauge transformations. \[13\] Its structure equation ∂\_μ ω\_ν − ∂\_ν ω\_μ = [ω\_μ, ω\_ν] says that a pure-gauge field has vanishing field strength. \[14\]
>
> On four-dimensional spacetime, taking the Taylor series at x defines a group homomorphism J from the smooth gauge transformations of the geometric formulation to G\_J. The jet J(U) has value U(x) at x and Maurer–Cartan form ω\_μ(J(U)) = J((∂\_μ U) U⁻¹). \[29\]
>
> Each component A\_μ of a smooth gauge potential gives a Lie algebra jet J(A\_μ). Transforming the potential by U and then taking its jet gives the same result as transforming the jet by J(U): J(A\_μ) ↦ J(U) J(A\_μ) J(U)⁻¹ − ω\_μ(J(U)). The same law holds for a connection on the trivial bundle via its potential on the identity section. \[30\]
>
> … Progress on this identification is tracked in a GitHub issue \{6}.
>
> #### The Standard Model gauge group
>
> The Standard Model gauge group \{3} is SU(3) × SU(2) × U(1), with its projections onto the three factors and a central discrete subgroup of sixth roots of unity. [\[1\]](../../particles/standardmodel/gaugegroup/basic.md) Its elements act on ℂ³ ⊕ ℂ² ⊕ ℂ by the block-diagonal matrices diag(g₃, g₂, u), which form a global gauge group. \[28\]
>
> #### The non-abelian theory
>
> … Progress on this API is tracked in a GitHub issue \{5}.

Its references:

> - \{1\} Electromagnetic Potential API map — [Physlib/Electromagnetism/Kinematics/API-map.md](../../electromagnetism/kinematics/README.md)
> - \{2\} Wikipedia, Mathematical descriptions of the electromagnetic field, [Gauge freedom](https://en.wikipedia.org/wiki/Mathematical\_descriptions\_of\_the\_electromagnetic\_field#Gauge\_freedom)
> - \{3\} Standard Model gauge group API map — [Physlib/Particles/StandardModel/GaugeGroup/API-map.md](../../particles/standardmodel/gaugegroup/README.md)
> - \{4\} Wikipedia, Gauge theory, <https://en.wikipedia.org/wiki/Gauge_theory>
> - \{5\} Physlib GitHub issue #859, <https://github.com/leanprover-community/physlib/issues/859>
> - \{6\} Physlib GitHub issue #1978, <https://github.com/leanprover-community/physlib/issues/1978>

Modules in [GlobalGaugeGroup/](https://github.com/leanprover-community/physlib/tree/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup):

- [Global gauge groups](globalgaugegroup-basic.md)
- [The product of global gauge groups](globalgaugegroup-prod.md)
- [The global gauge group SU(n)](globalgaugegroup-su.md)
- [The global gauge group U(1)](globalgaugegroup-u1.md)
