# RectangularBarrier

The folder [Physlib/QuantumMechanics/RectangularBarrier/](https://github.com/leanprover-community/physlib/tree/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/RectangularBarrier): 1 module, with an article.

The repository's API map for this folder, *Rectangular potential barrier* ([Physlib/QuantumMechanics/RectangularBarrier/API-map.md](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/RectangularBarrier/API-map.md)): its Content section, with the sentences it marks as not yet formalized left out (…). A citation \[n\] links the module its n-th Lean reference names.

*Content (Alpha)*

> ### Barrier and stationary current
>
> A rectangular barrier has positive particle mass, ordered interfaces, and a potential equal to its height between the interfaces and zero outside. \[1\] The probability current of a stationary wave is the reduced Planck constant divided by the particle mass, multiplied by the imaginary part of the conjugate wavefunction times its spatial derivative. \[2\] A stationary wave is continuously differentiable across the interfaces and satisfies the time-independent Schrödinger equation in each open region. \[3\] Its current is equal at any two positions, including positions on opposite sides of the barrier. \[4\]
>
> ### Reflection and transmission
>
> For a stationary wave incident from the left, the net current on the left is the incident current minus the reflected current; on the right, it is the transmitted current. \[5\]\[6\] If the exterior wave number is positive, the wave has the stated plane-wave forms outside the barrier, and the incident amplitude is nonzero, current conservation gives the incident squared modulus as the sum of the reflected and transmitted squared moduli: $|A|^2=|B|^2+|C|^2$, where $|A|^2=A\overline{A}$, and likewise for $B$ and $C$. Dividing by $|A|^2$ gives the reflection and transmission fractions summing to one. \[7\]

- [The rectangular potential barrier](basic.md)
