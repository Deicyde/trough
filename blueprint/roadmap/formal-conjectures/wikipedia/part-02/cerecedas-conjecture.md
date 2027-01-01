---
declaration: theorem
origin: cited
lean: CerecedaConjecture.cereceda_conjecture, CerecedaConjecture.cereceda_conjecture.variants.connected, CerecedaConjecture.cereceda_conjecture.variants.polynomial, CerecedaConjecture.cereceda_conjecture.variants.many_colours, CerecedaConjecture.cereceda_conjecture.variants.linear
statement: formalized
---

# Cereceda's conjecture

> Two proper colourings of a graph are joined by a *recolouring step* if they differ at exactly one
> vertex. Cereceda's conjecture says that for a $d$-degenerate graph on $n$ vertices, any two
> proper $(d+2)$-colourings are joined by $O(n^2)$ recolouring steps, through proper colourings.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Cereceda%27s_conjecture)
> - [Ce07] Cereceda, L., *Mixing graph colourings*. PhD thesis, London School of Economics (2007).
> - [BH19] Bousquet, N. and Heinrich, M., *A polynomial version of Cereceda's conjecture*.
>   [arXiv:1903.05619](https://arxiv.org/abs/1903.05619) (2019).
> - [BB19] Bousquet, N. and Bartier, V., *Linear transformations between colorings in chordal
>   graphs*. 27th Annual European Symposium on Algorithms (ESA 2019), LIPIcs 144 (2019),
>   24:1-24:15.

*Quoted from [FormalConjectures/Wikipedia/CerecedaConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CerecedaConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 2 open and 3 solved. It also has 1 test statement, counted here but not shown.

## `CerecedaConjecture.cereceda_conjecture`

Open: stated without proof.

> **Cereceda's conjecture.** For every $d$ there is a constant $C$ such that, for every
> $d$-degenerate graph $G$ on $n$ vertices, any two proper $(d+2)$-colourings of $G$ are joined by
> at most $C n^2$ recolouring steps.

```lean
theorem cereceda_conjecture :
    ∀ d : ℕ, ∃ C : ℕ, ∀ (n : ℕ) (G : SimpleGraph (Fin n)), G.IsDegenerate d →
      ∀ α β : Fin n → Fin (d + 2), IsProper G α → IsProper G β →
        ReachableIn G α β (C * n ^ 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/CerecedaConjecture.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CerecedaConjecture.lean#L68).

## `CerecedaConjecture.cereceda_conjecture.variants.connected`

Solved: stated here without proof.

> Any two proper $(d+2)$-colourings of a $d$-degenerate graph are joined by some sequence of
> recolouring steps.

```lean
theorem cereceda_conjecture.variants.connected :
    ∀ (d n : ℕ) (G : SimpleGraph (Fin n)), G.IsDegenerate d →
      ∀ α β : Fin n → Fin (d + 2), IsProper G α → IsProper G β →
        ∃ m, ReachableIn G α β m
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/CerecedaConjecture.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CerecedaConjecture.lean#L79).

## `CerecedaConjecture.cereceda_conjecture.variants.polynomial`

Solved: stated here without proof.

> Bousquet and Heinrich [BH19] proved a polynomial bound: $O(n^{d+1})$ recolouring steps suffice.

```lean
theorem cereceda_conjecture.variants.polynomial :
    ∀ d : ℕ, ∃ C : ℕ, ∀ (n : ℕ) (G : SimpleGraph (Fin n)), G.IsDegenerate d →
      ∀ α β : Fin n → Fin (d + 2), IsProper G α → IsProper G β →
        ReachableIn G α β (C * n ^ (d + 1))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/CerecedaConjecture.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CerecedaConjecture.lean#L89).

## `CerecedaConjecture.cereceda_conjecture.variants.many_colours`

Solved: stated here without proof.

> Bousquet and Heinrich [BH19, Theorem 1] proved that $O(n^2)$ recolouring steps suffice when the
> number $\ell$ of colours is at least $(3d+3)/2$. The constant is uniform: it depends on neither
> $d$ nor $\ell$.

```lean
theorem cereceda_conjecture.variants.many_colours :
    ∃ C : ℕ, ∀ d ℓ : ℕ, 3 * d + 3 ≤ 2 * ℓ → ∀ (n : ℕ) (G : SimpleGraph (Fin n)),
      G.IsDegenerate d → ∀ α β : Fin n → Fin ℓ, IsProper G α → IsProper G β →
        ReachableIn G α β (C * n ^ 2)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/CerecedaConjecture.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CerecedaConjecture.lean#L101).

## `CerecedaConjecture.cereceda_conjecture.variants.linear`

Open: stated without proof.

> In the introduction of [BB19], Bousquet and Bartier suggest that $O(n)$ recolouring steps may
> suffice whenever the number $\ell$ of colours is at least $d + 3$. Here the constant may depend on
> $d$ and $\ell$. This is the suggestion from their introduction, not one of their numbered
> questions.

```lean
theorem cereceda_conjecture.variants.linear :
    ∀ d ℓ : ℕ, d + 3 ≤ ℓ → ∃ C : ℕ, ∀ (n : ℕ) (G : SimpleGraph (Fin n)),
      G.IsDegenerate d → ∀ α β : Fin n → Fin ℓ, IsProper G α → IsProper G β →
        ReachableIn G α β (C * n)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/CerecedaConjecture.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CerecedaConjecture.lean#L114).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/CerecedaConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CerecedaConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Cereceda%27s_conjecture)
