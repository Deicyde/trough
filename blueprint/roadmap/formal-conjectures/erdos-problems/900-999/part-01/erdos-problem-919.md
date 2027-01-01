---
declaration: theorem
origin: cited
lean: Erdos919.erdos_919, Erdos919.erdos_919.variants.aleph_1, Erdos919.erdos_919.variants.iff_erdos_918_i, Erdos919.erdos_919.variants.aleph_1_iff, Erdos919.erdos_919.variants.aleph_2_imp_aleph_1, Erdos919.erdos_919.variants.aleph_1_of_CH
statement: formalized
---

# Erdős Problem 919

> *References:*
> - [erdosproblems.com/919](https://www.erdosproblems.com/919)
> - [Er69b] Erdős, P., Problems and results in chromatic graph theory. Proof Techniques in Graph
>   Theory (Proc. Second Ann Arbor Graph Theory Conf., Ann Arbor, Mich., 1968) (1969), 27-35.
> - [ErHa68b] Erdős, P. and Hajnal, A., On chromatic number of infinite graphs. (1968), 83--98.
> - [Ba84] Baumgartner, J. E., Generic graph construction. J. Symbolic Logic (1984), 234--240.
> - [FoLa88] Foreman, M. and Laver, R., Some downwards transfer properties for $\aleph_2$.
>   Adv. in Math. (1988), 230--238.
> - [Sh90] Shelah, S., Incompactness for chromatic numbers of graphs. A tribute to Paul Erdős,
>   Cambridge Univ. Press (1990), 361--371.

*Quoted from [FormalConjectures/ErdosProblems/919.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/919.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/919](https://www.erdosproblems.com/919).

The file states 6 research or textbook statements: 6 solved.

## `Erdos919.erdos_919`

Solved: stated here without proof.

> Is there a graph $G$ with vertex set $\omega_2^2$ and chromatic number $\aleph_2$ such that every
> subgraph whose vertices have a lesser type has chromatic number $\leq \aleph_0$?
>
> The vertex set is the ordinal $\omega_2^2$ with its usual order, and a set of vertices has lesser
> type when its order type is less than $\omega_2^2$. A subgraph on a vertex set has chromatic
> number at most that of the induced subgraph, so the statement uses induced subgraphs.
>
> This question is **independent of ZFC**, relative to a huge cardinal, so neither the statement
> nor its negation can be proved. By `erdos_919.variants.iff_erdos_918_i` it is equivalent in ZFC
> to the first question of Problem 918 (`Erdos918.erdos_918.parts.i`): is there a graph with
> $\aleph_2$ vertices and chromatic number $\aleph_2$ all of whose subgraphs on $\aleph_1$
> vertices have chromatic number $\leq \aleph_0$? Such a graph exists if $V = L$ [Sh90] and in a
> model of GCH due to Baumgartner [Ba84]. Foreman and Laver [FoLa88] showed, starting from a huge
> cardinal, that it is consistent with GCH that no such graph exists.

```lean
theorem erdos_919 :
    ∃ G : SimpleGraph (ω_ 2 ^ 2 : Ordinal.{u}).ToType, G.chromaticCardinal = ℵ_ 2 ∧
      ∀ X : Set (ω_ 2 ^ 2 : Ordinal.{u}).ToType, typeLT X < ω_ 2 ^ 2 →
        (G.induce X).chromaticCardinal ≤ ℵ₀
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/919.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/919.lean#L61).

## `Erdos919.erdos_919.variants.aleph_1`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000194](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000194).

> What if instead we ask for $G$ to have chromatic number $\aleph_1$?
>
> The answer is yes: DotCSV gave a Lean proof, registered as
> [PALOMAR-2026-12-22-000194](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000194).
>
> By `erdos_919.variants.aleph_1_iff` this asks whether there is a graph on $\aleph_2$ vertices with
> uncountable chromatic number all of whose subgraphs on $\aleph_1$ vertices have chromatic number
> $\leq \aleph_0$. The answer was known to be yes under CH (`erdos_919.variants.aleph_1_of_CH`) and
> whenever the $\aleph_2$ question has a positive answer (`erdos_919.variants.aleph_2_imp_aleph_1`).

```lean
theorem erdos_919.variants.aleph_1 :
    ∃ G : SimpleGraph (ω_ 2 ^ 2 : Ordinal.{u}).ToType, G.chromaticCardinal = ℵ₁ ∧
      ∀ X : Set (ω_ 2 ^ 2 : Ordinal.{u}).ToType, typeLT X < ω_ 2 ^ 2 →
        (G.induce X).chromaticCardinal ≤ ℵ₀
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/919.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/919.lean#L81).

## `Erdos919.erdos_919.variants.iff_erdos_918_i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000003](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000003).

> The $\aleph_2$ question is equivalent to the first question of Problem 918
> (`Erdos918.erdos_918.parts.i`). A graph on $\aleph_2$ vertices is moved to $\omega_2$, and each
> vertex $\xi$ is replaced by the row $\{\xi\} \times \omega_2$ of $\omega_2 \times \omega_2$ in the
> lexicographic order. Two vertices $(\xi, \eta)$ and $(\xi', \eta')$ with $\xi < \xi'$ are joined
> when $\xi$ and $\xi'$ are joined and $\eta \geq \xi'$.

```lean
theorem erdos_919.variants.iff_erdos_918_i :
    (∃ G : SimpleGraph (ω_ 2 ^ 2 : Ordinal.{u}).ToType, G.chromaticCardinal = ℵ_ 2 ∧
      ∀ X : Set (ω_ 2 ^ 2 : Ordinal.{u}).ToType, typeLT X < ω_ 2 ^ 2 →
        (G.induce X).chromaticCardinal ≤ ℵ₀) ↔
    ∃ (V : Type u) (G : SimpleGraph V), #V = ℵ_ 2 ∧ G.chromaticCardinal = ℵ_ 2 ∧
      ∀ (W : Set V) (_ : #W = ℵ₁), (G.induce W).chromaticCardinal ≤ ℵ₀
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/919.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/919.lean#L96).

## `Erdos919.erdos_919.variants.aleph_1_iff`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000003](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000003).

> The $\aleph_1$ question is equivalent to the existence of a graph on $\aleph_2$ vertices with
> chromatic number $> \aleph_0$ all of whose subgraphs on $\aleph_1$ vertices have chromatic number
> $\leq \aleph_0$.

```lean
theorem erdos_919.variants.aleph_1_iff :
    (∃ G : SimpleGraph (ω_ 2 ^ 2 : Ordinal.{u}).ToType, G.chromaticCardinal = ℵ₁ ∧
      ∀ X : Set (ω_ 2 ^ 2 : Ordinal.{u}).ToType, typeLT X < ω_ 2 ^ 2 →
        (G.induce X).chromaticCardinal ≤ ℵ₀) ↔
    ∃ (V : Type u) (G : SimpleGraph V), #V = ℵ_ 2 ∧ ℵ₀ < G.chromaticCardinal ∧
      ∀ (W : Set V) (_ : #W = ℵ₁), (G.induce W).chromaticCardinal ≤ ℵ₀
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/919.lean, line 111](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/919.lean#L111).

## `Erdos919.erdos_919.variants.aleph_2_imp_aleph_1`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000003](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000003).

> A positive answer to the $\aleph_2$ question gives a positive answer to the $\aleph_1$ question.

```lean
theorem erdos_919.variants.aleph_2_imp_aleph_1 :
    (∃ G : SimpleGraph (ω_ 2 ^ 2 : Ordinal.{u}).ToType, G.chromaticCardinal = ℵ_ 2 ∧
      ∀ X : Set (ω_ 2 ^ 2 : Ordinal.{u}).ToType, typeLT X < ω_ 2 ^ 2 →
        (G.induce X).chromaticCardinal ≤ ℵ₀) →
    ∃ G : SimpleGraph (ω_ 2 ^ 2 : Ordinal.{u}).ToType, G.chromaticCardinal = ℵ₁ ∧
      ∀ X : Set (ω_ 2 ^ 2 : Ordinal.{u}).ToType, typeLT X < ω_ 2 ^ 2 →
        (G.induce X).chromaticCardinal ≤ ℵ₀
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/919.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/919.lean#L124).

## `Erdos919.erdos_919.variants.aleph_1_of_CH`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000003](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000003).

> Under the continuum hypothesis the $\aleph_1$ question has a positive answer. The shift graph on
> $\omega_2$ of Erdős and Hajnal [ErHa68b] is not countably chromatic when
> $2^{\aleph_0} = \aleph_1$, and its subgraphs on $\aleph_1$ vertices have chromatic number
> $\leq \aleph_0$.

```lean
theorem erdos_919.variants.aleph_1_of_CH (hCH : 𝔠 = ℵ₁) :
    ∃ G : SimpleGraph (ω_ 2 ^ 2 : Ordinal.{u}).ToType, G.chromaticCardinal = ℵ₁ ∧
      ∀ X : Set (ω_ 2 ^ 2 : Ordinal.{u}).ToType, typeLT X < ω_ 2 ^ 2 →
        (G.induce X).chromaticCardinal ≤ ℵ₀
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/919.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/919.lean#L141).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/919.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/919.lean)
- [erdosproblems.com/919](https://www.erdosproblems.com/919)
