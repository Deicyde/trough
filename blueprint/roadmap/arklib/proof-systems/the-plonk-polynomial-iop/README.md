# The Plonk Polynomial IOP

ArkLib formalizes the polynomial IOP underlying Plonk ([Gabizon et al. 2019](https://eprint.iacr.org/2019/953.pdf)), without blinding, as one protocol block of the interaction layer. The block composes five stages. The result concerns the polynomial IOP; it does not include a polynomial commitment scheme or Fiat–Shamir.

Fix a field $\mathbb{F}$ with decidable equality and a constraint system with $m$ variables, $n$ gates and $\ell\leq m$ public inputs. Each gate constrains a left, right and output wire, and copy constraints identify wires that carry the same variable. Preparing the constraint system prepends $\ell$ public-equality rows, which gives $N=\ell+n$ rows. Assume $N\geq 2$. Fix a primitive $N$-th root of unity $\omega$, take $H=\{1,\omega,\ldots,\omega^{N-1}\}$ as the row domain, and fix coset labels for the three wire columns. The public constants of the prepended rows are cleared, and a public input $x\in\mathbb{F}^{\ell}$ enters through the public-input polynomial $\mathit{PI}(x)$. A wire table is three polynomials $a_0,a_1,a_2$ of degree less than $N$.

- [Plonk polynomial IOP](def-plonk-assembly.md)
- [Plonk completeness](thm-plonk-completeness.md)
- [Plonk knowledge soundness](thm-plonk-knowledge-soundness.md)

The circuit relation. The Plonk relation holds for a public input $x\in\mathbb{F}^{\ell}$ and a private witness $w\in\mathbb{F}^{m-\ell}$ when the assignment $(x,w)$ satisfies every gate and copy constraint of the constraint system. In the circuit protocol, the prover holds $w$, interpolates the wire table of $(x,w)$ on the prepared system, and runs the protocol of Definition [Plonk polynomial IOP](def-plonk-assembly.md). Its verifier is the verifier of that protocol.

- [Plonk knowledge soundness for the circuit relation](thm-plonk-circuit-knowledge-soundness.md)
