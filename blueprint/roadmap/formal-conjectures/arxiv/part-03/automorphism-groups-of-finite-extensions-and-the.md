---
declaration: theorem
origin: cited
lean: Arxiv.«2408.12441».exists_extension_ramified_at_most_one_place
statement: formalized
---

# Automorphism groups of finite extensions and the minimal ramification problem

> Entin asks, for a number field $F$ and a finite group $G$, for a finite extension $K / F$ with
> $\mathrm{Aut}(K/F) \cong G$ that is ramified at as few places of $F$ as possible. Places are
> finite primes and infinite places. The conjecture is that one place always suffices. Entin
> proves this assuming Schinzel's Hypothesis H, and proves the bound $4 [F : \mathbb{Q}]$
> unconditionally.
>
> *Reference:* [Automorphism Groups of Finite Extensions of Fields and the Minimal Ramification Problem](https://arxiv.org/abs/2408.12441)
>
> **Automorphism Groups of Finite Extensions of Fields and the Minimal Ramification Problem**
> by *Alexei Entin*

*Quoted from [FormalConjectures/Arxiv/2408.12441/MinimalRamificationAutomorphismGroups.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2408.12441/MinimalRamificationAutomorphismGroups.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2408.12441».exists_extension_ramified_at_most_one_place`

Open: stated without proof.

> **Conjecture 1.1.** For every number field $F$ and finite group $G$, there is a finite
> extension $K / F$ with $\mathrm{Aut}(K/F) \cong G$ that is ramified over at most one place
> of $F$.

```lean
theorem exists_extension_ramified_at_most_one_place (F : Type) [Field F] [NumberField F]
    (G : Type) [Group G] [Finite G] :
    ∃ (K : Type) (_ : Field K) (_ : Algebra F K) (_ : Module.Finite F K),
      Nonempty ((K ≃ₐ[F] K) ≃* G) ∧
        haveI := NumberField.of_module_finite F K
        ramifiedPlaces F K ≤ 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Arxiv/2408.12441/MinimalRamificationAutomorphismGroups.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2408.12441/MinimalRamificationAutomorphismGroups.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2408.12441/MinimalRamificationAutomorphismGroups.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2408.12441/MinimalRamificationAutomorphismGroups.lean)
- [Automorphism Groups of Finite Extensions of Fields and the Minimal Ramification Problem](https://arxiv.org/abs/2408.12441)
