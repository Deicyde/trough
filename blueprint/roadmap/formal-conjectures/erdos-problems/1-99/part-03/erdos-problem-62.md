---
declaration: theorem
origin: cited
lean: Erdos62.erdos_62, Erdos62.erdos_62.variants.aleph0, Erdos62.erdos_62.variants.finite_collection, Erdos62.erdos_62.variants.finite_collection_aleph0, Erdos62.erdos_62.variants.large_girth
statement: formalized
---

# Erdős Problem 62

> *References:*
> - [erdosproblems.com/62](https://www.erdosproblems.com/62)
> - [Er87] Erdős, Paul, *Some problems on finite and infinite graphs*. Logic and combinatorics
>   (Arcata, Calif., 1985), Contemp. Math. 65 (1987), 223-228.
> - [Er90] Erdős, Paul, *Some of my favourite unsolved problems*. A tribute to Paul Erdős (1990),
>   467-478.
> - [Er95d] Erdős, Paul, *Some of my favourite problems in various branches of combinatorics*.
>   Matematiche (Catania) 47 (1992), no. 2, 231-240 (1995).
> - [Va99] Various, *Some of Paul's favorite problems*. Booklet produced for the conference "Paul
>   Erdős and his mathematics", Budapest, July 1999 (1999), Problem 7.89.

*Quoted from [FormalConjectures/ErdosProblems/62.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/62.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/62](https://www.erdosproblems.com/62).

The file states 5 research or textbook statements: 5 open. It also has 2 API statements, counted here but not shown.

## `Erdos62.erdos_62`

Open: stated without proof.

> If $G_1, G_2$ are two graphs with chromatic number $\aleph_1$, must there exist a graph $G$
> with chromatic number $4$ which is a subgraph of both $G_1$ and $G_2$?
>
> "Subgraph" means a copy up to isomorphism, expressed by `SimpleGraph.IsContained` (`⊑`).

```lean
theorem erdos_62 :
    ∀ (V₁ V₂ : Type) (G₁ : SimpleGraph V₁) (G₂ : SimpleGraph V₂),
        G₁.chromaticCardinal = ℵ_ 1 → G₂.chromaticCardinal = ℵ_ 1 →
          ∃ (W : Type) (G : SimpleGraph W), G.chromaticCardinal = 4 ∧ G ⊑ G₁ ∧ G ⊑ G₂
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/62.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/62.lean#L48).

## `Erdos62.erdos_62.variants.aleph0`

Open: stated without proof.

> The stronger version: if $G_1, G_2$ are two graphs with chromatic number $\aleph_1$, must
> there exist a graph $G$ with chromatic number $\aleph_0$ which is a subgraph of both
> $G_1$ and $G_2$?

```lean
theorem erdos_62.variants.aleph0 :
    ∀ (V₁ V₂ : Type) (G₁ : SimpleGraph V₁) (G₂ : SimpleGraph V₂),
        G₁.chromaticCardinal = ℵ_ 1 → G₂.chromaticCardinal = ℵ_ 1 →
          ∃ (W : Type) (G : SimpleGraph W), G.chromaticCardinal = ℵ₀ ∧ G ⊑ G₁ ∧ G ⊑ G₂
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/62.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/62.lean#L60).

## `Erdos62.erdos_62.variants.finite_collection`

Open: stated without proof.

> Erdős also asked [Er87]: given finitely many graphs $G_1, \dots, G_n$ with chromatic number
> $\aleph_1$, must there be a graph $H$ with chromatic number $4$ which is a subgraph of every
> $G_i$?

```lean
theorem erdos_62.variants.finite_collection :
    ∀ (n : ℕ) (V : Fin n → Type) (G : ∀ i, SimpleGraph (V i)),
        (∀ i, (G i).chromaticCardinal = ℵ_ 1) →
          ∃ (W : Type) (H : SimpleGraph W), H.chromaticCardinal = 4 ∧ ∀ i, H ⊑ G i
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/62.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/62.lean#L72).

## `Erdos62.erdos_62.variants.finite_collection_aleph0`

Open: stated without proof.

> The stronger version of `erdos_62.variants.finite_collection` [Er87]: given finitely many graphs
> $G_1, \dots, G_n$ with chromatic number $\aleph_1$, must there be a graph $H$ with chromatic
> number $\aleph_0$ which is a subgraph of every $G_i$?

```lean
theorem erdos_62.variants.finite_collection_aleph0 :
    ∀ (n : ℕ) (V : Fin n → Type) (G : ∀ i, SimpleGraph (V i)),
        (∀ i, (G i).chromaticCardinal = ℵ_ 1) →
          ∃ (W : Type) (H : SimpleGraph W), H.chromaticCardinal = ℵ₀ ∧ ∀ i, H ⊑ G i
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/62.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/62.lean#L84).

## `Erdos62.erdos_62.variants.large_girth`

Open: stated without proof.

> Erdős wrote [Er87] that 'probably' every graph with chromatic number $\aleph_1$ contains as
> subgraphs all graphs with chromatic number $4$ with sufficiently large girth.
>
> We state this for finite graphs $H$. The girth bound $g$ may depend on $G$. Since there are
> finite graphs with chromatic number $4$ and arbitrarily large girth, a positive answer implies
> a positive answer to `erdos_62`.

```lean
theorem erdos_62.variants.large_girth :
    ∀ (V : Type) (G : SimpleGraph V), G.chromaticCardinal = ℵ_ 1 →
        ∃ g : ℕ, ∀ (W : Type) [Finite W] (H : SimpleGraph W),
          H.chromaticCardinal = 4 → g ≤ H.girth → H ⊑ G
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/62.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/62.lean#L99).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/62.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/62.lean)
- [erdosproblems.com/62](https://www.erdosproblems.com/62)
