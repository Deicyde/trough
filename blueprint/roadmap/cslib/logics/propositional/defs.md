---
catalog: module
lean: Cslib.Logic.PL.Proposition, Cslib.Logic.PL.instBotProposition, Cslib.Logic.PL.Proposition.neg, Cslib.Logic.PL.Proposition.verum, Cslib.Logic.PL.instTopProposition, Cslib.Logic.PL.Proposition.not_eq, Cslib.Logic.PL.Proposition.subst, Cslib.Logic.PL.IPL, Cslib.Logic.PL.CPL, Cslib.Logic.PL.dne_mem_cpl, Cslib.Logic.PL.LEM, Cslib.Logic.PL.mem_lem, Cslib.Logic.PL.Peirce, Cslib.Logic.PL.mem_peirce
statement: formalized
proof: formalized
---

# Propositions and theories

`Cslib.Logics.Propositional.Defs`, in [Cslib/Logics/Propositional/Defs.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean), by Thomas Waring.

> ## Main definitions
>
> - `Proposition` : the type of propositions over a given type of atom.
> - `IsIntuitionistic` : an inference system on `Proposition Atom` is intuitionistic if it
> derives the principle of explosion.
> - `IsClassical` : an inference is classical if it derives double negation elimination.
> - `Proposition.subst` : replace `atom x` in a `A : Proposition Atom` with `f x`, for a function
>   `f : Atom → Proposition Atom'`. This induces a monad structure on `Proposition`, with
>   `pure := Proposition.atom`.
>
> ## Notation
>
> We instantiate the notation classes `HasAnd`, `HasOr`, `HasImpl`, `HasNot`, `Bot` and `Top` for
> `Proposition Atom` to give access to, respectively, the notations `∧, ∨, →`, `¬`, `⊥` and `⊤` for
> propositional connectives.
>
> ## References
>
> * [J. Avigad, *Mathematical Logic and Computation*][Avigad2022]

`Cslib.Logic.PL.Proposition` (inductive type, [line 43](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L43))

> Propositions.

```lean
inductive Proposition (Atom : Type u) : Type u where
  /-- Propositional atoms -/
  | atom (x : Atom)
  /-- Falsum. -/
  | falsum
  /-- Conjunction -/
  | and (a b : Proposition Atom)
  /-- Disjunction -/
  | or (a b : Proposition Atom)
  /-- Implication -/
  | imp (a b : Proposition Atom)
deriving DecidableEq
```

`Cslib.Logic.PL.instBotProposition` (instance, [line 56](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L56))

```lean
instance instBotProposition : Bot (Proposition Atom)
```

`Cslib.Logic.PL.Proposition.neg` (abbreviation, [line 58](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L58))

> We view negation as a defined connective ¬A := A → ⊥

```lean
abbrev Proposition.neg : Proposition Atom → Proposition Atom
```

`Cslib.Logic.PL.Proposition.verum` (abbreviation, [line 61](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L61))

> A fixed choice of a derivable proposition (of course any two are equivalent).

```lean
abbrev Proposition.verum : Proposition Atom
```

`Cslib.Logic.PL.instTopProposition` (instance, [line 63](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L63))

```lean
instance instTopProposition : Top (Proposition Atom)
```

`Cslib.Logic.PL.Proposition.not_eq` (lemma, [line 73](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L73))

```lean
lemma Proposition.not_eq (A : Proposition Atom) : (A → ⊥) = ¬ A
```

`Cslib.Logic.PL.Proposition.subst` (definition, [line 77](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L77))

> Substitute each atom in a proposition for a proposition, possibly changing the atomic
> language.

```lean
def Proposition.subst {Atom Atom' : Type*} (f : Atom → Proposition Atom') :
    Proposition Atom → Proposition Atom'
```

`Cslib.Logic.PL.IPL` (abbreviation, [line 91](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L91))

> The empty collection of axioms corresponds to intuitionistic propositional logic.

```lean
abbrev IPL (Atom : Type u) : Set (Proposition Atom)
```

`Cslib.Logic.PL.CPL` (abbreviation, [line 94](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L94))

> Classical logic adds double negation elimination.

```lean
abbrev CPL (Atom : Type u) : Set (Proposition Atom)
```

`Cslib.Logic.PL.dne_mem_cpl` (lemma, [line 98](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L98))

```lean
lemma dne_mem_cpl (A : Proposition Atom) : (¬¬A → A) ∈ CPL Atom
```

`Cslib.Logic.PL.LEM` (definition, [line 101](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L101))

> The axiom system consisting of instances of LEM.

```lean
def LEM (Atom : Type u) : Set (Proposition Atom)
```

`Cslib.Logic.PL.mem_lem` (lemma, [line 105](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L105))

```lean
lemma mem_lem (A : Proposition Atom) : (A ∨ ¬ A) ∈ LEM Atom
```

`Cslib.Logic.PL.Peirce` (definition, [line 108](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L108))

> The axiom system consisting of instances of Peirce's law.

```lean
def Peirce (Atom : Type u) : Set (Proposition Atom)
```

`Cslib.Logic.PL.mem_peirce` (lemma, [line 113](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean#L113))

```lean
lemma mem_peirce (A B : Proposition Atom) : (((A → B) → A) → A) ∈ Peirce Atom
```

## Depends on

- [Logical operators](../../foundations/logic/operators.md)

## Sources

- [Cslib/Logics/Propositional/Defs.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Logics/Propositional/Defs.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Logics.Propositional.Defs.json)
