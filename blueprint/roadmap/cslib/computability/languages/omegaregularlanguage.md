---
catalog: module
lean: Cslib.ωLanguage.IsRegular, Cslib.ωLanguage.isRegular_iff, Cslib.ωLanguage.IsRegular.of_da_buchi, Cslib.ωLanguage.IsRegular.not_da_buchi, Cslib.ωLanguage.IsRegular.regular_omegaLim, Cslib.ωLanguage.IsRegular.bot, Cslib.ωLanguage.IsRegular.top, Cslib.ωLanguage.IsRegular.sup, Cslib.ωLanguage.IsRegular.inf, Cslib.ωLanguage.IsRegular.iSup, Cslib.ωLanguage.IsRegular.iInf, Cslib.ωLanguage.IsRegular.hmul, Cslib.ωLanguage.IsRegular.omegaPow, Cslib.ωLanguage.IsRegular.eq_fin_iSup_hmul_omegaPow, Cslib.ωLanguage.IsRegular.fin_cover_saturates, Cslib.ωLanguage.IsRegular.fin_cover_saturates_compl, Cslib.ωLanguage.IsRegular.compl, Cslib.ωLanguage.IsRegular.of_da_rabin
statement: formalized
proof: formalized
---

# ω-Regular languages

`Cslib.Computability.Languages.OmegaRegularLanguage`, in [Cslib/Computability/Languages/OmegaRegularLanguage.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean), by Ching-Tsun Chou.

> This file defines ω-regular languages and proves some properties of them.

`Cslib.ωLanguage.IsRegular` (definition, [line 45](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L45))

> An ω-language is ω-regular iff it is accepted by a
> finite-state nondeterministic Buchi automaton.

```lean
def IsRegular (p : ωLanguage Symbol)
```

`Cslib.ωLanguage.isRegular_iff` (theorem, [line 59](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L59))

> The state space of the accepting finite-state nondeterministic Buchi automaton
> can in fact be universe-polymorphic.

```lean
theorem isRegular_iff {p : ωLanguage Symbol} :
    p.IsRegular ↔ ∃ (σ : Type v) (_ : Finite σ) (na : NA.Buchi σ Symbol), language na = p
```

`Cslib.ωLanguage.IsRegular.of_da_buchi` (theorem, [line 64](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L64))

> The ω-language accepted by a finite-state deterministic Buchi automaton is ω-regular.

```lean
theorem IsRegular.of_da_buchi {State : Type} [Finite State] (da : DA.Buchi State Symbol) :
    (language da).IsRegular
```

`Cslib.ωLanguage.IsRegular.not_da_buchi` (theorem, [line 70](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L70))

> There is an ω-regular language that is not accepted by any deterministic Buchi automaton,
> where the automaton is not even required to be finite-state.

```lean
theorem IsRegular.not_da_buchi :
  ∃ (Symbol : Type) (p : ωLanguage Symbol), p.IsRegular ∧
    ¬ ∃ (State : Type) (da : DA.Buchi State Symbol), language da = p
```

`Cslib.ωLanguage.IsRegular.regular_omegaLim` (theorem, [line 82](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L82))

> The ω-limit of a regular language is ω-regular.

```lean
theorem IsRegular.regular_omegaLim {l : Language Symbol}
    (h : l.IsRegular) : (l↗ω).IsRegular
```

`Cslib.ωLanguage.IsRegular.bot` (theorem, [line 90](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L90))

> The empty language is ω-regular.

```lean
theorem IsRegular.bot : (⊥ : ωLanguage Symbol).IsRegular
```

`Cslib.ωLanguage.IsRegular.top` (theorem, [line 102](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L102))

> The language of all ω-sequences is ω-regular.

```lean
theorem IsRegular.top : (⊤ : ωLanguage Symbol).IsRegular
```

`Cslib.ωLanguage.IsRegular.sup` (theorem, [line 118](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L118))

> The union of two ω-regular languages is ω-regular.

```lean
theorem IsRegular.sup {p1 p2 : ωLanguage Symbol}
    (h1 : p1.IsRegular) (h2 : p2.IsRegular) : (p1 ⊔ p2).IsRegular
```

`Cslib.ωLanguage.IsRegular.inf` (theorem, [line 139](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L139))

> The intersection of two ω-regular languages is ω-regular.

```lean
theorem IsRegular.inf {p1 p2 : ωLanguage Symbol}
    (h1 : p1.IsRegular) (h2 : p2.IsRegular) : (p1 ⊓ p2).IsRegular
```

`Cslib.ωLanguage.IsRegular.iSup` (theorem, [line 159](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L159))

> The union of any finite number of ω-regular languages is ω-regular.

```lean
theorem IsRegular.iSup {I : Type*} [Finite I] {s : Set I} {p : I → ωLanguage Symbol}
    (h : ∀ i ∈ s, (p i).IsRegular) : (⨆ i ∈ s, p i).IsRegular
```

`Cslib.ωLanguage.IsRegular.iInf` (theorem, [line 173](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L173))

> The intersection of any finite number of ω-regular languages is ω-regular.

```lean
theorem IsRegular.iInf {I : Type*} [Finite I] {s : Set I} {p : I → ωLanguage Symbol}
    (h : ∀ i ∈ s, (p i).IsRegular) : (⨅ i ∈ s, p i).IsRegular
```

`Cslib.ωLanguage.IsRegular.hmul` (theorem, [line 187](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L187))

> The concatenation of a regular language and an ω-regular language is ω-regular.

```lean
theorem IsRegular.hmul {l : Language Symbol} {p : ωLanguage Symbol}
    (h1 : l.IsRegular) (h2 : p.IsRegular) : (l * p).IsRegular
```

`Cslib.ωLanguage.IsRegular.omegaPow` (theorem, [line 196](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L196))

> The ω-power of a regular language is an ω-regular language.

```lean
theorem IsRegular.omegaPow [Inhabited Symbol] {l : Language Symbol}
    (h : l.IsRegular) : (l^ω).IsRegular
```

`Cslib.ωLanguage.IsRegular.eq_fin_iSup_hmul_omegaPow` (theorem, [line 204](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L204))

> An ω-language is regular iff it is the finite union of ω-languages of the form `L * M^ω`,
> where all `L`s and `M`s are regular languages.

```lean
theorem IsRegular.eq_fin_iSup_hmul_omegaPow [Inhabited Symbol] (p : ωLanguage Symbol) :
    p.IsRegular ↔ ∃ n : ℕ, ∃ l m : Fin n → Language Symbol,
      (∀ i, (l i).IsRegular ∧ (m i).IsRegular) ∧ p = ⨆ i, (l i) * (m i)^ω
```

`Cslib.ωLanguage.IsRegular.fin_cover_saturates` (theorem, [line 233](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L233))

> If an ω-language has a finite saturating cover made of ω-regular languages,
> then it is an ω-regular language.

```lean
theorem IsRegular.fin_cover_saturates {I : Type*} [Finite I]
    {p : I → ωLanguage Symbol} {q : ωLanguage Symbol}
    (hs : Saturates (fun i ↦ (p i).toSet) q.toSet)
    (hc : ⨆ i, p i = ⊤) (hr : ∀ i, (p i).IsRegular) : q.IsRegular
```

`Cslib.ωLanguage.IsRegular.fin_cover_saturates_compl` (theorem, [line 249](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L249))

> If an ω-language has a finite saturating cover made of ω-regular languages,
> then its complement is an ω-regular language.

```lean
theorem IsRegular.fin_cover_saturates_compl {I : Type*} [Finite I]
    {p : I → ωLanguage Symbol} {q : ωLanguage Symbol}
    (hs : Saturates (fun i ↦ (p i).toSet) q.toSet)
    (hc : ⨆ i, p i = ⊤) (hr : ∀ i, (p i).IsRegular) : (qᶜ).IsRegular
```

`Cslib.ωLanguage.IsRegular.compl` (theorem, [line 258](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L258))

> The complementation of an ω-regular language is ω-regular.

```lean
theorem IsRegular.compl {Symbol : Type} [Inhabited Symbol] {p : ωLanguage Symbol}
    (h : p.IsRegular) : (pᶜ).IsRegular
```

`Cslib.ωLanguage.IsRegular.of_da_rabin` (theorem, [line 269](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean#L269))

> The ω-language accepted by a finite-state deterministic Rabin automaton is ω-regular.

```lean
theorem IsRegular.of_da_rabin {State : Type} [Finite State] (da : DA.Rabin State Symbol) :
    (language da).IsRegular
```

## Depends on

- [Deterministic Automata](../automata/da/basic.md)
- [Nondeterministic Automaton](../automata/na/basic.md)
- [Saturation](../../foundations/data/set/saturation.md)

## Proof depends on

- [Deterministic Buchi automata](../automata/da/buchi.md)
- [Deterministic Rabin automaton with a single pair of accept-reject states](../automata/da/rabinpair.md)
- [Intersection of nondeterministic Buchi automata](../automata/na/buchiinter.md)
- [Concatenation of nondeterministic automata](../automata/na/concat.md)
- [Loop construction on nondeterministic automata](../automata/na/loop.md)
- [Sum of nondeterministic automata](../automata/na/sum.md)
- [Buchi Congruence](congruences/buchicongruence.md)
- [An ω-regular language that is not accepted by any deterministic Buchi automaton](exampleeventuallyzero.md)

## Sources

- [Cslib/Computability/Languages/OmegaRegularLanguage.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Languages/OmegaRegularLanguage.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Computability.Languages.OmegaRegularLanguage.json)
