---
declaration: theorem
origin: cited
lean: LeastQuadraticNonresidue.leastQuadNonresidue_lt_rpow
statement: formalized
---

# Vinogradov's least quadratic nonresidue conjecture

> For an odd prime $p$, let $n(p)$ denote the least positive quadratic nonresidue modulo $p$, i.e.
> the smallest positive integer $a$ that is not a square in $\mathbb{Z}/p\mathbb{Z}$.
>
> Finding a quadratic nonresidue modulo $p$ is the single non-deterministic step in the
> Tonelli–Shanks algorithm for computing modular square roots (used in elliptic-curve point
> decompression for TLS/SSH/X.509 certificates, Rabin decryption, and hash-to-curve standards such
> as RFC 9380). Burgess (1957) proved unconditionally that
> $n(p) \ll_\varepsilon p^{1/(4\sqrt{e}) + \varepsilon}$, and Ankeny (1952) proved under GRH that
> $n(p) = O((\log p)^2)$. Unconditionally, Vinogradov's conjecture that
> $n(p) = O_\varepsilon(p^\varepsilon)$ for every $\varepsilon > 0$ remains open (without assuming
> unverified claims of GRH). Tao states the conjecture explicitly as $n(p) \ll p^\varepsilon$ for
> every fixed $\varepsilon > 0$ [Ta15, Conjecture 1.1]. Here $n(p)$ is `Nat.leastNonresidue 2 p`.
>
> *References:*
> - [Wikipedia: Quadratic residue](https://en.wikipedia.org/wiki/Quadratic_residue)
> - [MathWorld: Vinogradov's Conjecture](https://mathworld.wolfram.com/VinogradovsConjecture.html)
> - [Bu57] Burgess, D. A., *The distribution of quadratic residues and non-residues*,
>   Mathematika **4** (1957), 106–112.
> - [An52] Ankeny, N. C., *The least quadratic non residue*,
>   Ann. of Math. (2) **55** (1952), 65–72.
> - [Ta15] Tao, T., *The Elliott–Halberstam conjecture implies the Vinogradov least quadratic
>   nonresidue conjecture*, Algebra & Number Theory **9** (2015), no. 4, 1005–1034.
>   [arXiv:1410.7073](https://arxiv.org/abs/1410.7073).
> - [OEIS A053760](https://oeis.org/A053760)

*Quoted from [FormalConjectures/Wikipedia/LeastQuadraticNonresidue.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LeastQuadraticNonresidue.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `LeastQuadraticNonresidue.leastQuadNonresidue_lt_rpow`

Open: stated without proof.

> **Vinogradov's least quadratic nonresidue conjecture**: for every $\varepsilon > 0$, the least
> positive quadratic nonresidue $n(p)$ modulo an odd prime $p$, given by `Nat.leastNonresidue 2 p`,
> satisfies $n(p) < p^\varepsilon$ for all sufficiently large primes $p$. Tao states the conjecture
> as $n(p) \ll p^\varepsilon$ for every fixed $\varepsilon > 0$ [Ta15, Conjecture 1.1].

```lean
theorem leastQuadNonresidue_lt_rpow (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ p in atTop, p.Prime → p ≠ 2 → (Nat.leastNonresidue 2 p : ℝ) < (p : ℝ) ^ ε
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LeastQuadraticNonresidue.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LeastQuadraticNonresidue.lean#L60).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LeastQuadraticNonresidue.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LeastQuadraticNonresidue.lean)
- [Wikipedia: Quadratic residue](https://en.wikipedia.org/wiki/Quadratic_residue)
