---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem.centerOfMass_eq_of_two_particles, ClassicalMechanics.PointParticle.NewtonianSystem.positions_eq_centerOfMass_relativePosition, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_deriv_relativePosition_of_gravity, ClassicalMechanics.PointParticle.NewtonianSystem.binarySpecificAngularMomentum, ClassicalMechanics.PointParticle.NewtonianSystem.binarySignedSweptArea, ClassicalMechanics.PointParticle.NewtonianSystem.binarySpecificAngularMomentum_eq_of_gravity, ClassicalMechanics.PointParticle.NewtonianSystem.binarySignedSweptArea_eq_of_gravity, ClassicalMechanics.PointParticle.NewtonianSystem.binarySignedSweptArea_eq_of_eq_duration
statement: formalized
proof: formalized
---

# The Newtonian two-body reduction

The module `PhyslibAlpha.ClassicalMechanics.OrbitalMechanics.BinaryStar`, [PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean): 14 declarations, 14 with a docstring; 2 private, not shown.

> The center of mass, relative displacement and reflex motion of two stars in an inertial frame.

## i. Overview

> An equivalence with `Fin 2` labels the two particle occurrences. Their center of mass moves
> uniformly in the absence of external forces. Together with the relative displacement, the center
> of mass determines both positions. If their internal forces are the pairwise Newtonian
> forces, the relative displacement from star zero to star one satisfies the Kepler equation at
> each time of positive separation. The gravitational parameter is `G` times the sum of the masses.
> For positive `G` the relative acceleration points towards zero displacement.
> In two dimensions the signed specific angular momentum remains constant on collision-free
> intervals. The relative position then sweeps out equal signed areas in equal times.
> Take the first particle to be a star and the second a companion, such as a planet. The star then
> moves about the center of mass on a reflex orbit, a copy of the relative orbit reversed and scaled
> by the companion's share of the total mass. Divided by the distance from the observer to the
> center of mass, the size of this displacement is, for small angles, the angle it subtends. For a
> circular orbit it equals the astrometric signature that astrometric planet searches look for.

## ii. Key results

> - `centerOfMass_eq_of_two_particles` gives the mass-weighted position of the binary.
> - `positions_eq_centerOfMass_relativePosition` recovers both positions from the center of mass
>   and the displacement from the first particle to the second.
> - `hasDerivAt_deriv_relativePosition_of_gravity` gives the relative acceleration.
> - `binarySignedSweptArea_eq_of_eq_duration` gives Kepler's second law for a planar binary.
> - `reflexPosition_eq_neg_smul_relativePosition` gives the star's reflex displacement from the
>   relative displacement.
> - `norm_reflexPosition` gives the size of the reflex displacement.
> - `norm_reflexPosition_eq_reflexRadius` derives the reflex radius of `VisViva` from the center of
>   mass.
> - `angularReflexDisplacement_eq` gives the angle of the reflex displacement in terms of the masses,
>   the separation and the distance.

## iv. References

> * [ref: goldstein\_classicalmechanics], Chapter 3.
> * Perryman, The Exoplanet Handbook, 2nd ed., chapter 3 (Astrometry).
>   [ref: perryman\_exoplanet\_handbook]
> * Perryman, Hartman, Bakos & Lindegren, Astrometric exoplanet detection with Gaia, ApJ 797, 14
>   (2014), section 2.2, equations 5 and 6 (https://arxiv.org/pdf/1411.1173#page=4), and section 2.3,
>   footnote 2 (https://arxiv.org/pdf/1411.1173#page=5). [ref: perryman2014\_astrometric\_gaia]

## A. The center of mass of a binary

**`ClassicalMechanics.PointParticle.NewtonianSystem.centerOfMass_eq_of_two_particles`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L84).

> The center of mass of two labelled particles, in the system's frame coordinates.

```lean
lemma centerOfMass_eq_of_two_particles (t : ℝ) :
    system.centerOfMass t = ((e 0).mass.val + (e 1).mass.val)⁻¹ •
      ((e 0).mass.val • (e 0).pos t + (e 1).mass.val • (e 1).pos t)
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.positions_eq_centerOfMass_relativePosition`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L93).

> The two positions are recovered from their center of mass and relative displacement.
> Each offset from the center of mass is weighted by the other particle's mass.

```lean
lemma positions_eq_centerOfMass_relativePosition (t : ℝ) :
    let r := (e 1).pos t - (e 0).pos t
    let M := (e 0).mass.val + (e 1).mass.val
    (e 0).pos t = system.centerOfMass t - ((e 1).mass.val / M) • r ∧
      (e 1).pos t = system.centerOfMass t + ((e 0).mass.val / M) • r
```

## B. Relative motion under gravity

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_deriv_relativePosition_of_gravity`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L129).

> At a collision-free time the relative displacement of two mutually gravitating particles
> satisfies the Kepler equation with gravitational parameter `G` times their total mass.

```lean
lemma hasDerivAt_deriv_relativePosition_of_gravity
    (hi : system.internalForces = gravityForces G system.particles)
    (he : system.externalForces = 0) {t : ℝ} (hne : (e 1).pos t ≠ (e 0).pos t) :
    let r := fun s => (e 1).pos s - (e 0).pos s
    HasDerivAt (deriv r)
      (-(G * ((e 0).mass.val + (e 1).mass.val) / ‖r t‖ ^ 3) • r t) t
```

## C. Kepler's second law

**`ClassicalMechanics.PointParticle.NewtonianSystem.binarySpecificAngularMomentum`**, a def, [line 170](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L170).

> The signed angular momentum per unit reduced mass of the relative motion.

```lean
def binarySpecificAngularMomentum (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.binarySignedSweptArea`**, a def, [line 178](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L178).

> The signed area swept by the relative displacement over the oriented time interval.

```lean
def binarySignedSweptArea (u v : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.binarySpecificAngularMomentum_eq_of_gravity`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L213).

> The signed specific angular momentum is constant on a collision-free interval.

```lean
lemma binarySpecificAngularMomentum_eq_of_gravity {a b t : ℝ}
    (hsep : ∀ s ∈ Icc a b, (e 1).pos s ≠ (e 0).pos s) (ht : t ∈ Icc a b) :
    system.binarySpecificAngularMomentum e t = system.binarySpecificAngularMomentum e a
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.binarySignedSweptArea_eq_of_gravity`**, a lemma, [line 225](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L225).

> On a collision-free interval, the area swept per unit time is half the signed specific
> angular momentum.

```lean
lemma binarySignedSweptArea_eq_of_gravity {a b u v : ℝ}
    (hsep : ∀ t ∈ Icc a b, (e 1).pos t ≠ (e 0).pos t) (hu : u ∈ Icc a b) (hv : v ∈ Icc a b) :
    system.binarySignedSweptArea e u v =
      (v - u) * (system.binarySpecificAngularMomentum e a / 2)
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.binarySignedSweptArea_eq_of_eq_duration`**, a lemma, [line 241](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L241).

> Kepler's second law for a binary. Equal time intervals of the same collision-free motion
> sweep out equal signed areas.

```lean
lemma binarySignedSweptArea_eq_of_eq_duration {a b u v u' v' : ℝ}
    (hsep : ∀ t ∈ Icc a b, (e 1).pos t ≠ (e 0).pos t)
    (hu : u ∈ Icc a b) (hv : v ∈ Icc a b) (hu' : u' ∈ Icc a b) (hv' : v' ∈ Icc a b)
    (hduration : v - u = v' - u') :
    system.binarySignedSweptArea e u v = system.binarySignedSweptArea e u' v'
```

## D. Astrometric reflex motion

> The first particle is the star and the second its companion. The results hold at each instant
> and use the full displacement. Projection onto the plane of the sky and the orbital elements are
> not modelled here.

**`ClassicalMechanics.PointParticle.NewtonianSystem.reflexPosition`**, a def, [line 265](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L265).

> The reflex displacement of the first particle, the star, from the center of mass of the
> binary. Astrometry measures the projection of this displacement on the plane of the sky.

```lean
def reflexPosition (t : ℝ) : system.Vector
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.reflexPosition_eq_neg_smul_relativePosition`**, a lemma, [line 269](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L269).

> The star's reflex displacement points opposite to the relative displacement, scaled by the
> companion's share of the total mass.

```lean
lemma reflexPosition_eq_neg_smul_relativePosition (t : ℝ) :
    system.reflexPosition e t = -(((e 1).mass.val / ((e 0).mass.val + (e 1).mass.val)) •
      ((e 1).pos t - (e 0).pos t))
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.norm_reflexPosition`**, a lemma, [line 281](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L281).

> The size of the star's reflex displacement is the separation times the companion's share of
> the total mass, `‖x⋆‖ = m₁ r / (m₀ + m₁)`, with `r` the star-companion separation at that instant.
> Perryman et al. (2014, equation 5 and footnote 2) give the same proportion for the semi-major axes,
> `a⋆ : aₚ : a_rel = m₁ : m₀ : (m₀ + m₁)`.

```lean
lemma norm_reflexPosition (t : ℝ) :
    ‖system.reflexPosition e t‖ =
      (e 1).mass.val / ((e 0).mass.val + (e 1).mass.val) * ‖(e 1).pos t - (e 0).pos t‖
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.norm_reflexPosition_eq_reflexRadius`**, a lemma, [line 289](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L289).

> The reflex radius that `VisViva` takes as a definition follows from the two-body center of
> mass, when its central and orbiting masses are the star and its companion.

```lean
lemma norm_reflexPosition_eq_reflexRadius (sys : VisViva) (hM : sys.M = (e 0).mass.val)
    (hm : sys.m = (e 1).mass.val) (t : ℝ) :
    ‖system.reflexPosition e t‖ = sys.reflexRadius { r := ‖(e 1).pos t - (e 0).pos t‖ }
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.angularReflexDisplacement`**, a def, [line 301](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L301).

> The angle of the star's reflex displacement seen from a distance `distance` to the center of
> mass, assumed positive, the size of the displacement divided by the distance. It is the angle in
> radians in the small-angle approximation `tan θ ≈ θ`, when the displacement is perpendicular to the
> line of sight. Displacement and distance are in the same unit. It changes along the orbit. For a
> circular orbit it is constant and equals the astrometric signature `α` of Perryman et al. (2014,
> equation 6).

```lean
def angularReflexDisplacement (distance t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.angularReflexDisplacement_eq`**, a lemma, [line 307](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean#L307).

> The angle of the reflex displacement is `θ = m₁ r / ((m₀ + m₁) distance)`. At a fixed
> positive separation and a positive distance it grows with the companion's mass and falls with the
> star's mass and the distance. Perryman et al. (2014, equation 6) write the astrometric signature in
> arcseconds with lengths in au and distances in pc, since 1 au at 1 pc subtends 1 arcsec.

```lean
lemma angularReflexDisplacement_eq (distance t : ℝ) :
    system.angularReflexDisplacement e distance t =
      (e 1).mass.val * ‖(e 1).pos t - (e 0).pos t‖ /
        (((e 0).mass.val + (e 1).mass.val) * distance)
```

## Depends on

- [Vis viva for circular orbits and the escape speed](../../../../physlib/classicalmechanics/orbitalmechanics/visviva.md)
- [Center of mass of a Newtonian system](../../../../physlib/classicalmechanics/pointparticle/newtoniansystem/centerofmass.md)
- [Pairwise Newtonian gravitation](newtoniangravity.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/OrbitalMechanics/BinaryStar.lean)
