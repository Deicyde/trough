---
catalog: module
lean: Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.lc_l, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.lc_refl, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.lc_r, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.of_cbn_step, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.cbn_step_trans, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.cbn_trans, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.of_cbn, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.isAbs_r, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.head_leftmost, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.cbn_head, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_abs, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_noAbs, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.le_countRedexes_of_ne, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_l_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_l_cong_of_ne, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_tail, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_trans, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.subst, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.of_beta_step, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.to_redex, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.abs_inv, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.abs_subst, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.trans_step, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.trans_redex, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.trans, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.standardization, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.iff_redex, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.lc_r, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.abs_close, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.abs_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.to_redex, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.to_seq, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.to_standard, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.iff_seq
statement: formalized
proof: formalized
---

# Standard Reduction and the Standardization Theorem

`Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.StandardReduction`, in [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean), by Maximiliano Onofre Martínez.

> ## References
>
> * [B. Calisto, *Formalization in Coq of the Standardization Theorem for λ-calculus*][Calisto2022]
> * [M. Copes, *A machine-checked proof of the Standardization Theorem in λ-calculus*][Copes2018]

> ## Main definitions

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq` (inductive type, [line 38](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L38))

> A standard β-reduction sequence contracts redexes at non-decreasing positions. The index
> `n` is the last position contracted.

```lean
inductive StandardSeq : Nat → Term Var → Term Var → Prop
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard` (inductive type, [line 46](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L46))

> The Standard reduction relation.

```lean
inductive Standard : Term Var → Term Var → Prop
```

> ## Basic properties

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.lc_l` (lemma, [line 62](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L62))

> The left side of a standard reduction is locally closed.

```lean
lemma Standard.lc_l (step : M ⭢ₛ N) : LC M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.lc_refl` (lemma, [line 68](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L68))

> Standard reduction is reflexive for locally closed terms.

```lean
lemma Standard.lc_refl (M : Term Var) (lc : LC M) : M ⭢ₛ M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.lc_r` (lemma, [line 73](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L73))

> The right side of a standard reduction is locally closed.

```lean
lemma Standard.lc_r (step : M ⭢ₛ N) : LC N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.of_cbn_step` (lemma, [line 79](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L79))

> A single Call-by-Name step is a standard reduction.

```lean
lemma Standard.of_cbn_step (step : M ⭢ₙ N) (lc_N : LC N) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.cbn_step_trans` (lemma, [line 89](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L89))

> A Call-by-Name step followed by a standard reduction is a standard reduction.

```lean
lemma Standard.cbn_step_trans (step : M ⭢ₙ P) (std : P ⭢ₛ N) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.cbn_trans` (lemma, [line 100](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L100))

> A Call-by-Name reduction followed by a standard reduction is a standard reduction.

```lean
lemma Standard.cbn_trans (h1 : M ↠ₙ P) (h2 : P ⭢ₛ N) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.of_cbn` (lemma, [line 106](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L106))

> Call-by-Name reduction is contained in standard reduction.

```lean
lemma Standard.of_cbn (step : M ↠ₙ N) (lc_N : LC N) : M ⭢ₛ N
```

> ## Standard sequences

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.isAbs_r` (lemma, [line 112](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L112))

> Standard sequences preserve being an abstraction.

```lean
lemma StandardSeq.isAbs_r (h : StandardSeq n M N) (ha : IsAbs M) : IsAbs N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.head_leftmost` (lemma, [line 118](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L118))

> A standard sequence preceded by a step at position `0` remains standard.

```lean
lemma StandardSeq.head_leftmost (seq : StandardSeq n P N) :
    ∀ {M}, BetaAt 0 M P → ∃ k, k ≤ n ∧ StandardSeq k M N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.cbn_head` (lemma, [line 128](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L128))

> A standard sequence stays standard when preceded by a Call-by-Name reduction.

```lean
lemma StandardSeq.cbn_head (h : M ↠ₙ P) (hseq : StandardSeq n P N) :
    ∃ k, StandardSeq k M N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_abs` (lemma, [line 137](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L137))

> Right congruence for standard sequences when the operator is an abstraction.

```lean
lemma StandardSeq.app_r_abs (h : StandardSeq n M M') (ha : IsAbs L) :
    StandardSeq (n + countRedexes L + 1) (app L M) (app L M')
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_noAbs` (lemma, [line 144](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L144))

> Right congruence for standard sequences when the operator is a non-abstraction.

```lean
lemma StandardSeq.app_r_noAbs (h : StandardSeq n M M') (hna : ¬IsAbs L) :
    StandardSeq (n + countRedexes L) (app L M) (app L M')
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_cong` (lemma, [line 151](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L151))

> Right application congruence for standard sequences.

```lean
lemma StandardSeq.app_r_cong (h : StandardSeq n M M') :
    ∃ k, StandardSeq k (app L M) (app L M') ∧
      k ≤ n + countRedexes L + (if IsAbs L then 1 else 0)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.le_countRedexes_of_ne` (lemma, [line 164](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L164))

> The final position of a nonempty standard sequence is at most its target's redex count.

```lean
lemma StandardSeq.le_countRedexes_of_ne (h : StandardSeq n M N) (hne : M ≠ N) :
    n ≤ countRedexes N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_l_cong` (lemma, [line 173](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L173))

> Reducing the operator of an application yields a standard sequence, with the final position
> bounded.

```lean
lemma StandardSeq.app_l_cong (h : StandardSeq n L L') :
    ∃ k, StandardSeq k (app L M) (app L' M) ∧
      k ≤ n + (if IsAbs L' then 1 else 0)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_l_cong_of_ne` (lemma, [line 189](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L189))

> A nonempty operator reduction lifts to the application, bounded by the operator's redex
> count.

```lean
lemma StandardSeq.app_l_cong_of_ne (h : StandardSeq n L L') (hne : L ≠ L') :
    ∃ k, StandardSeq k (app L M) (app L' M) ∧
      k ≤ countRedexes L' + (if IsAbs L' then 1 else 0)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_tail` (lemma, [line 198](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L198))

> Append an operand step to a standard sequence of applications.

```lean
lemma StandardSeq.app_r_tail (h : StandardSeq n (app L M) (app L' N))
    (step : BetaAt i N N')
    (hle : n ≤ i + countRedexes L' + (if IsAbs L' then 1 else 0)) :
    StandardSeq (i + countRedexes L' + (if IsAbs L' then 1 else 0))
      (app L M) (app L' N')
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_r_trans` (lemma, [line 207](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L207))

> Compose an application sequence with a standard reduction of its operand.

```lean
lemma StandardSeq.app_r_trans (h : StandardSeq n M M')
    (happ : StandardSeq i (app L M) (app L' M))
    (hc : i ≤ countRedexes L' + (if IsAbs L' then 1 else 0)) :
    ∃ d, StandardSeq d (app L M) (app L' M') ∧
      d ≤ n + countRedexes L' + (if IsAbs L' then 1 else 0)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.app_cong` (lemma, [line 220](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L220))

> If operator and operand each reduce by a standard sequence, so does the application.

```lean
lemma StandardSeq.app_cong (hL : StandardSeq n L L') (hM : StandardSeq b M M') :
    ∃ k, StandardSeq k (app L M) (app L' M')
```

> ## Standardization

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.subst` (lemma, [line 235](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L235))

> Standard reduction is preserved by substitution.

```lean
lemma Standard.subst (hM : M ⭢ₛ M') (hN : N ⭢ₛ N') (x : Var) (lc_N : LC N) (lc_N' : LC N') :
    (M[x := N]) ⭢ₛ (M'[x := N'])
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.of_beta_step` (lemma, [line 254](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L254))

> A single full β-step is a standard reduction.

```lean
lemma Standard.of_beta_step (step : M ⭢βᶠ N) (lc_M : LC M) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.to_redex` (lemma, [line 270](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L270))

> Standard reduction is contained in full β-reduction.

```lean
lemma Standard.to_redex (step : M ⭢ₛ N) : M ↠βᶠ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.abs_inv` (lemma, [line 283](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L283))

> If a standard reduction reaches an abstraction, then its leading Call-by-Name
> reduction reaches an abstraction that standardly reduces to the same target.

```lean
lemma Standard.abs_inv (h : M ⭢ₛ N) (M' : Term Var) (eq : N = Term.abs M') :
    ∃ M'', M ↠ₙ Term.abs M'' ∧ Term.abs M'' ⭢ₛ Term.abs M'
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.abs_subst` (lemma, [line 298](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L298))

> Standard reduction of abstractions is preserved by opening.

```lean
lemma Standard.abs_subst
    (h_abs : Term.abs M ⭢ₛ Term.abs M') (hN : N ⭢ₛ N') (lc_N : LC N) (lc_N' : LC N') :
    (M ^ N) ⭢ₛ (M' ^ N')
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.trans_step` (lemma, [line 308](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L308))

> A standard reduction followed by a full β-step is a standard reduction.

```lean
lemma Standard.trans_step (h1 : M ⭢ₛ P) (h2 : P ⭢βᶠ N) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.trans_redex` (lemma, [line 330](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L330))

> A standard reduction followed by a full β-reduction is a standard reduction.

```lean
lemma Standard.trans_redex (h1 : M ⭢ₛ P) (h2 : P ↠βᶠ N) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.trans` (lemma, [line 336](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L336))

> Standard reduction is transitive.

```lean
lemma Standard.trans (h1 : M ⭢ₛ P) (h2 : P ⭢ₛ N) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.standardization` (theorem, [line 349](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L349))

> The standardization theorem: every full β-reduction is a standard reduction.

```lean
theorem Standard.standardization (lc_M : LC M) (step : M ↠βᶠ N) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.iff_redex` (theorem, [line 355](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L355))

> Standard reduction coincides with full β-reduction on locally closed terms.

```lean
theorem Standard.iff_redex (lc_M : LC M) : M ⭢ₛ N ↔ M ↠βᶠ N
```

> ## Equivalence with standard sequences

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.lc_r` (lemma, [line 361](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L361))

> Standard sequences preserve local closure.

```lean
lemma StandardSeq.lc_r (h : StandardSeq n M N) (lc : LC M) : LC N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.abs_close` (lemma, [line 367](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L367))

> Closing a variable and abstracting preserves a standard sequence.

```lean
lemma StandardSeq.abs_close {x : Var} (h : StandardSeq n M M') (lc : LC M) :
    StandardSeq n (M⟦0 ↜ x⟧.abs) (M'⟦0 ↜ x⟧.abs)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.abs_cong` (lemma, [line 374](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L374))

> Abstraction congruence for standard sequences.

```lean
lemma StandardSeq.abs_cong (xs : Finset Var)
    (cofin : ∀ x ∉ xs, ∃ n, StandardSeq n (M ^ fvar x) (M' ^ fvar x))
    (lc : LC (abs M)) : ∃ n, StandardSeq n (abs M) (abs M')
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.to_redex` (lemma, [line 386](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L386))

> A standard sequence is a full β-reduction.

```lean
lemma StandardSeq.to_redex (h : StandardSeq n M N) (lc_M : LC M) : M ↠βᶠ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.to_seq` (theorem, [line 392](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L392))

> A standard reduction gives a standard β-reduction sequence.

```lean
theorem Standard.to_seq (h : M ⭢ₛ N) : ∃ n, StandardSeq n M N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.StandardSeq.to_standard` (theorem, [line 407](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L407))

> A standard β-reduction sequence gives a standard reduction.

```lean
theorem StandardSeq.to_standard (h : StandardSeq n M N) (lc_M : LC M) : M ⭢ₛ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Standard.iff_seq` (theorem, [line 413](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean#L413))

> Standard reduction coincides with the existence of a standard β-reduction sequence.

```lean
theorem Standard.iff_seq (lc_M : LC M) : M ⭢ₛ N ↔ ∃ n, StandardSeq n M N
```

## Depends on

- [Redex Positions](betaat.md)

## Sources

- [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/StandardReduction.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.StandardReduction.json)
