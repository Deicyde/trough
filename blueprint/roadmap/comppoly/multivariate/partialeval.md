---
catalog: module
lean: CPoly.CMvPolynomial.partialEvalFirst, CPoly.CMvPolynomial.partialEvalFirstHom, CPoly.CMvPolynomial.partialEvalFirstHom_apply, CPoly.CMvPolynomial.partialEvalFirst_zero, CPoly.CMvPolynomial.partialEvalFirst_one, CPoly.CMvPolynomial.partialEvalFirst_add, CPoly.CMvPolynomial.partialEvalFirst_mul, CPoly.CMvPolynomial.partialEvalFirst_C, CPoly.CMvPolynomial.partialEvalFirst_X_zero, CPoly.CMvPolynomial.partialEvalFirst_X_succ, CPoly.CMvPolynomial.partialEvalFirst_neg, CPoly.CMvPolynomial.partialEvalFirst_sub, CPoly.CMvPolynomial.partialEvalFirst_eval, CPoly.CMvPolynomial.partialEvalFirst_degreeOf_le, CPoly.CMvPolynomial.degreeOf_partialEvalFirst_le
statement: formalized
proof: formalized
---

# Partial evaluation of the first variable of a `CMvPolynomial`

`CompPoly.Multivariate.PartialEval`, in [CompPoly/Multivariate/PartialEval.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean), by Cody Gunton.

> `partialEvalFirst a p` fixes variable `0` of a multivariate computable
> polynomial to a scalar value, together with its evaluation lemma and the
> per-variable degree-bound lemmas.
>
> ## Ring structure
>
> `partialEvalFirstHom a` bundles `partialEvalFirst a` as a ring homomorphism. It is
> `eval₂Hom CHom (Fin.cons (C a) X)`, and `partialEvalFirstHom_apply` shows that it agrees with
> `partialEvalFirst a`, which stays the computable `bind₁` substitution. The lemmas
> `partialEvalFirst_zero`, `partialEvalFirst_one`, `partialEvalFirst_add`, `partialEvalFirst_mul`,
> `partialEvalFirst_neg` and `partialEvalFirst_sub` are `map_*` of this homomorphism. A
> homomorphism keeps these lemmas valid if `bind₁` changes, and gives the rest of the `map_*` API
> (`map_pow`, `map_sum`, `map_prod`) through `partialEvalFirstHom_apply`. It is a ring
> homomorphism rather than an algebra homomorphism because the `Algebra R (CMvPolynomial n R)`
> instance is noncomputable, while `eval₂Hom` and `CHom` are computable.

> ## Core operation

`CPoly.CMvPolynomial.partialEvalFirst` (definition, [line 126](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L126))

> Fix variable 0 of a multivariate polynomial to a scalar value `a`.

```lean
def partialEvalFirst (a : R) (p : CMvPolynomial (n + 1) R) : CMvPolynomial n R
```

`CPoly.CMvPolynomial.partialEvalFirstHom` (definition, [line 130](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L130))

> `partialEvalFirst a` bundled as a ring homomorphism.

```lean
def partialEvalFirstHom (a : R) : CMvPolynomial (n + 1) R →+* CMvPolynomial n R
```

`CPoly.CMvPolynomial.partialEvalFirstHom_apply` (theorem, [line 139](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L139))

> The ring homomorphism `partialEvalFirstHom a` computes `partialEvalFirst a`.
>
> It has low `simp` priority, following the Mathlib library note «hom simp lemma priority».
> `simp` then first applies `map_pow`, `map_sum` and the other `map_*` lemmas to
> `partialEvalFirstHom a`, and only then unfolds it to `partialEvalFirst a`.

```lean
theorem partialEvalFirstHom_apply (a : R) (p : CMvPolynomial (n + 1) R) :
    partialEvalFirstHom a p = partialEvalFirst a p
```

> ## Action on ring operations and generators

`CPoly.CMvPolynomial.partialEvalFirst_zero` (theorem, [line 148](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L148))

> Fixing variable `0` sends `0` to `0`.

```lean
theorem partialEvalFirst_zero (a : R) :
    partialEvalFirst a (0 : CMvPolynomial (n + 1) R) = 0
```

`CPoly.CMvPolynomial.partialEvalFirst_one` (theorem, [line 154](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L154))

> Fixing variable `0` sends `1` to `1`.

```lean
theorem partialEvalFirst_one (a : R) :
    partialEvalFirst a (1 : CMvPolynomial (n + 1) R) = 1
```

`CPoly.CMvPolynomial.partialEvalFirst_add` (theorem, [line 160](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L160))

> Fixing variable `0` commutes with addition.

```lean
theorem partialEvalFirst_add (a : R) (p q : CMvPolynomial (n + 1) R) :
    partialEvalFirst a (p + q) = partialEvalFirst a p + partialEvalFirst a q
```

`CPoly.CMvPolynomial.partialEvalFirst_mul` (theorem, [line 166](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L166))

> Fixing variable `0` commutes with multiplication.

```lean
theorem partialEvalFirst_mul (a : R) (p q : CMvPolynomial (n + 1) R) :
    partialEvalFirst a (p * q) = partialEvalFirst a p * partialEvalFirst a q
```

`CPoly.CMvPolynomial.partialEvalFirst_C` (theorem, [line 172](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L172))

> Fixing variable `0` leaves a constant unchanged.

```lean
theorem partialEvalFirst_C (a c : R) :
    partialEvalFirst a (C c : CMvPolynomial (n + 1) R) = C c
```

`CPoly.CMvPolynomial.partialEvalFirst_X_zero` (theorem, [line 178](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L178))

> Fixing variable `0` to `a` turns `X 0` into the constant `a`.

```lean
theorem partialEvalFirst_X_zero (a : R) :
    partialEvalFirst a (X 0 : CMvPolynomial (n + 1) R) = C a
```

`CPoly.CMvPolynomial.partialEvalFirst_X_succ` (theorem, [line 184](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L184))

> Fixing variable `0` shifts every other variable down by one.

```lean
theorem partialEvalFirst_X_succ (a : R) (j : Fin n) :
    partialEvalFirst a (X j.succ : CMvPolynomial (n + 1) R) = X j
```

`CPoly.CMvPolynomial.partialEvalFirst_neg` (theorem, [line 194](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L194))

> Fixing variable `0` commutes with negation.

```lean
theorem partialEvalFirst_neg (a : R) (p : CMvPolynomial (n + 1) R) :
    partialEvalFirst a (-p) = -partialEvalFirst a p
```

`CPoly.CMvPolynomial.partialEvalFirst_sub` (theorem, [line 200](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L200))

> Fixing variable `0` commutes with subtraction.

```lean
theorem partialEvalFirst_sub (a : R) (p q : CMvPolynomial (n + 1) R) :
    partialEvalFirst a (p - q) = partialEvalFirst a p - partialEvalFirst a q
```

> ## Evaluation lemma

`CPoly.CMvPolynomial.partialEvalFirst_eval` (theorem, [line 209](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L209))

> `partialEvalFirst a p` correctly implements partial evaluation.

```lean
theorem partialEvalFirst_eval (a : R) (p : CMvPolynomial (n + 1) R) (v : Fin n → R) :
    (partialEvalFirst a p).eval v = p.eval (Fin.cons a v)
```

> ## Degree preservation

`CPoly.CMvPolynomial.partialEvalFirst_degreeOf_le` (theorem, [line 236](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L236))

> `partialEvalFirst` preserves degree bounds for each remaining variable.

```lean
theorem partialEvalFirst_degreeOf_le [Nontrivial R] {deg : ℕ} (a : R)
    (i : Fin n) (p : CMvPolynomial (n + 1) R)
    (hDeg : ∀ mono ∈ Lawful.monomials p, mono.degreeOf i.succ ≤ deg) :
    ∀ mono ∈ Lawful.monomials (partialEvalFirst a p), mono.degreeOf i ≤ deg
```

`CPoly.CMvPolynomial.degreeOf_partialEvalFirst_le` (theorem, [line 276](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean#L276))

> Fixing variable `0` does not raise the degree of a remaining variable: the degree of
> `partialEvalFirst a p` in variable `j` is at most the degree of `p` in variable `j.succ`.

```lean
theorem degreeOf_partialEvalFirst_le (a : R) (j : Fin n) (p : CMvPolynomial (n + 1) R) :
    (partialEvalFirst a p).degreeOf j ≤ p.degreeOf j.succ
```

## Depends on

- [Computable multivariate polynomials (extended operations)](operations.md)

## Sources

- [CompPoly/Multivariate/PartialEval.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Multivariate/PartialEval.lean)
- [Declaration ledger](../../../sources/comppoly/CompPoly.Multivariate.PartialEval.json)
