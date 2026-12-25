---
declaration: theorem
origin: cited
lean: ThreePrimitiveRoot.three_primitive_root, ThreePrimitiveRoot.three_primitive_root.variants.not_qth_power_residue, ThreePrimitiveRoot.three_not_isSquare
statement: formalized
---

# $3$ is a primitive root modulo primes of the form $16 q^4 + 1$

> *Reference:*
> * [Open Problem Garden](http://www.openproblemgarden.org/op/primes_p_such_that_3_is_a_primitive_root_modulo_p)
>
> Let $q > 3$ be a prime such that $p = 16 q^4 + 1$ is also prime. The conjecture states that $3$
> is a primitive root modulo $p$, that is, the multiplicative order of $3$ modulo $p$ is $p - 1$.
>
> Since $p - 1 = 2^4 q^4$, the order of $3$ is $p - 1$ exactly when $3$ is neither a quadratic
> residue nor a $q$-th power residue modulo $p$. By quadratic reciprocity $3$ is never a quadratic
> residue modulo $p$ (`three_not_isSquare`), so the conjecture is equivalent to
> $3^{16 q^3} \not\equiv 1 \pmod p$. This reduction is sketched in a comment on the Open Problem
> Garden page, which gives no bibliography for the conjecture.

*Quoted from [FormalConjectures/Other/ThreePrimitiveRoot.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/ThreePrimitiveRoot.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 textbook result. It also has 1 test statement, counted here but not shown.

## `ThreePrimitiveRoot.three_primitive_root`

Open: stated without proof.

> **Conjecture.** If $q > 3$ is prime and $p = 16 q^4 + 1$ is prime, then $3$ is a primitive root
> modulo $p$.

```lean
theorem three_primitive_root (p q : ℕ) (hq : q.Prime) (hq3 : 3 < q) (hp : p.Prime)
    (hpq : p = 16 * q ^ 4 + 1) : orderOf (3 : ZMod p) = p - 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Other/ThreePrimitiveRoot.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/ThreePrimitiveRoot.lean#L45).

## `ThreePrimitiveRoot.three_primitive_root.variants.not_qth_power_residue`

Open: stated without proof.

> **Equivalent form.** If $q > 3$ is prime and $p = 16 q^4 + 1$ is prime, then $3$ is not a $q$-th
> power residue modulo $p$, that is, $3^{16 q^3} \not\equiv 1 \pmod p$.

```lean
theorem three_primitive_root.variants.not_qth_power_residue (p q : ℕ) (hq : q.Prime)
    (hq3 : 3 < q) (hp : p.Prime) (hpq : p = 16 * q ^ 4 + 1) :
    (3 : ZMod p) ^ (16 * q ^ 3) ≠ 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Other/ThreePrimitiveRoot.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/ThreePrimitiveRoot.lean#L54).

## `ThreePrimitiveRoot.three_not_isSquare`

Textbook result, proved here.

> If $q > 3$ is prime and $p = 16 q^4 + 1$ is prime, then $3$ is a quadratic non-residue modulo
> $p$. Indeed $p \equiv 1 \pmod 4$ and $p \equiv 2 \pmod 3$, so by quadratic reciprocity
> $\left(\frac{3}{p}\right) = \left(\frac{p}{3}\right) = -1$.

```lean
theorem three_not_isSquare (p q : ℕ) (hq : q.Prime) (hq3 : 3 < q) (hp : p.Prime)
    (hpq : p = 16 * q ^ 4 + 1) : ¬ IsSquare (3 : ZMod p)
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Other/ThreePrimitiveRoot.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/ThreePrimitiveRoot.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/ThreePrimitiveRoot.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/ThreePrimitiveRoot.lean)
- [Open Problem Garden](http://www.openproblemgarden.org/op/primes_p_such_that_3_is_a_primitive_root_modulo_p)
