---
declaration: theorem
origin: cited
lean: NavarroTiepCharacterFieldsConjecture.navarro_tiep_character_fields_conjecture
statement: formalized
---

# The Navarro–Tiep Conjecture on Character Fields of $p'$-Degree Characters

> Let $p$ be a prime and let $\chi$ be an irreducible complex character of a finite group $G$.
> The field of values $\mathbb{Q}(\chi)$ is the smallest subfield of $\mathbb{C}$ containing every
> value of $\chi$. Its conductor $c(\chi)$ is the least positive integer $n$ such that
> $\mathbb{Q}(\chi)$ lies in the cyclotomic field $\mathbb{Q}_n = \mathbb{Q}(e^{2\pi i/n})$.
>
> Navarro and Tiep (2021) classified the fields of values of irreducible characters of odd degree.
> For an odd prime $p$, the analogous classification of fields of values of irreducible characters
> of degree not divisible by $p$ is reduced to the following statement about quasi-simple groups.
> Let $G$ be finite and quasi-simple, let $p$ be an odd prime, and let $\chi$ be an irreducible
> character of $G$ with $p \nmid \chi(1)$. Write $c(\chi) = p^a m$ with $p \nmid m$. Then there
> exists a $p$-element $g \in G$ such that
>
> $$\mathbb{Q}(\chi(g)) \subseteq \mathbb{Q}_{p^a}
>   \qquad\text{and}\qquad
>   p \nmid [\mathbb{Q}_{p^a} : \mathbb{Q}(\chi(g))].$$
>
> This is Conjecture B3 of Navarro–Tiep. If it holds, their Theorems B1 and B2 determine the
> fields of values of $p'$-degree irreducible characters for every odd prime $p$.
>
> The conjecture remains open. Albert (2026) proved it for several infinite families of
> quasi-simple groups, including $\mathrm{PSL}_2(q)$, $\mathrm{PSL}_3(q)$, $\mathrm{PSU}_3(q)$,
> $\mathrm{PSp}_4(q)$, $G_2(q)$, and ${}^3D_4(q)$. Hung, Navarro, and Tiep (2026) extended the
> question to characters whose degrees are divisible by higher powers of $p$, and recorded that
> Conjecture B3 itself is still unproved.
>
> *References:*
> - G. Navarro and P. H. Tiep, *The fields of values of characters of degree not divisible by
>   $p$*, Forum Math. Pi **9** (2021), e2, Conjecture B3.
> - M. Albert, *On a conjecture of Navarro and Tiep on character fields*, Comm. Algebra
>   **54** (2026), 2516–2539; [arXiv:2501.08158](https://arxiv.org/abs/2501.08158).
> - N. N. Hung, G. Navarro, and P. H. Tiep, *Primes and the field of values of characters*,
>   [arXiv:2601.15987](https://arxiv.org/abs/2601.15987), 2026.

*Quoted from [FormalConjectures/Paper/NavarroTiepCharacterFieldsConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/NavarroTiepCharacterFieldsConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements and 1 API statement, counted here but not shown.

## `NavarroTiepCharacterFieldsConjecture.navarro_tiep_character_fields_conjecture`

Open: stated without proof.

> **Navarro–Tiep Conjecture B3** (2021). Let $p$ be an odd prime and let $G$ be a finite
> quasi-simple group. If $\chi$ is an irreducible complex character of $G$ whose degree is not
> divisible by $p$, and if $c(\chi) = p^a m$ with $p \nmid m$, then some $p$-element $g \in G$
> satisfies $\mathbb{Q}(\chi(g)) \subseteq \mathbb{Q}_{p^a}$ and
> $p \nmid [\mathbb{Q}_{p^a} : \mathbb{Q}(\chi(g))]$.

```lean
theorem navarro_tiep_character_fields_conjecture :
    ∀ (p : ℕ), p.Prime → p ≠ 2 →
      ∀ (G : Type) [Group G] [Fintype G], IsQuasisimple G →
        ∀ (V : FDRep ℂ G), Simple V → ¬ p ∣ Module.finrank ℂ V →
          ∃ g : G, IsPElement p g ∧
            IntermediateField.adjoin ℚ {V.character g} ≤
              cyclotomicSubfield (p ^ (characterConductor V).factorization p) ∧
            ¬ p ∣ Module.finrank ℚ
                (cyclotomicSubfield (p ^ (characterConductor V).factorization p)) /
              Module.finrank ℚ (IntermediateField.adjoin ℚ {V.character g})
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Paper/NavarroTiepCharacterFieldsConjecture.lean, line 153](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/NavarroTiepCharacterFieldsConjecture.lean#L153).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/NavarroTiepCharacterFieldsConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/NavarroTiepCharacterFieldsConjecture.lean)
- [arXiv:2501.08158](https://arxiv.org/abs/2501.08158)
