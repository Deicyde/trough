---
declaration: theorem
origin: cited
lean: WoodallConjecture.woodall_conjecture, WoodallConjecture.woodall_conjecture.variants.two, WoodallConjecture.woodall_conjecture.variants.div_six, WoodallConjecture.woodall_conjecture.variants.three_dijoins, WoodallConjecture.woodall_conjecture.variants.dijoin_and_sub_one, WoodallConjecture.woodall_conjecture.variants.source_sink_connected, WoodallConjecture.woodall_conjecture.variants.edmonds_giles_false, WoodallConjecture.woodall_conjecture.variants.lucchesi_younger
statement: formalized
---

# Woodall's conjecture

> A directed cut (dicut) of a digraph is the set of arcs leaving a nonempty proper vertex set $X$
> that no arc enters, and a dijoin is a set of arcs meeting every dicut. Woodall conjectured that if
> every dicut has at least $k$ arcs, then there are $k$ pairwise disjoint dijoins [Wo78]. The dual
> statement, with the roles of dicuts and dijoins exchanged, is the Lucchesi–Younger theorem
> [LY78]. The version with capacities, due to Edmonds and Giles, is false [Sc80].
>
> Woodall's conjecture is open [CLR25]. It holds for $k = 2$, for source-sink connected digraphs
> [Sc82], [FY87] and for digraphs whose underlying graph is series-parallel [LW01]. Cornuéjols, Liu
> and Ravi proved that there are always $\lfloor k/6 \rfloor$ disjoint dijoins [CLR25], which
> settles the weaker conjecture on the Open Problem Garden page. The planar dual on the same page
> (disjoint feedback arc sets in planar digraphs) is not formalized here.
>
> The literature allows parallel arcs, while `Digraph V` has at most one arc from `u` to `v`.
> The two versions of the conjecture are equivalent: subdividing every arc $a = (u, v)$ into
> $(u, w_a)$ and $(w_a, v)$ gives a digraph without parallel arcs each of whose dicuts projects to
> a dicut of the original digraph of the same size, since exactly one half of each crossing arc
> crosses.
> For a dicut of the original digraph with shore $X$, adding to $X$ the vertices $w_a$ of the arcs
> $a$ with tail in $X$ gives a dicut of the subdivision made of second halves only, so the second
> halves in disjoint dijoins of the subdivision give disjoint dijoins of the original digraph.
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/woodalls_conjecture)
> * [Wo78] Woodall, D. R. (1978). "Menger and König systems." *Theory and Applications of Graphs*,
>   Lecture Notes in Math. 642, Springer, pp. 620--635.
> * [LY78] Lucchesi, C. L., Younger, D. H. (1978). "A minimax theorem for directed graphs."
>   *J. London Math. Soc. (2)* 17, pp. 369--374.
> * [Sc80] Schrijver, A. (1980). "A counterexample to a conjecture of Edmonds and Giles."
>   *Discrete Math.* 32, pp. 213--214.
> * [Sc82] Schrijver, A. (1982). "Min-max relations for directed graphs." *Ann. Discrete Math.* 16,
>   pp. 261--280.
> * [FY87] Feofiloff, P., Younger, D. H. (1987). "Directed cut transversal packing for source-sink
>   connected graphs." *Combinatorica* 7, pp. 255--263.
> * [LW01] Lee, O., Wakabayashi, Y. (2001). "Note on a min-max conjecture of Woodall."
>   *J. Graph Theory* 38, pp. 36--41.
> * [CEKSS16] Chudnovsky, M., Edwards, K., Kim, R., Scott, A., Seymour, P. (2016). "Disjoint
>   dijoins." *J. Combin. Theory Ser. B* 120, pp. 18--35.
>   [arXiv:1412.1415](https://arxiv.org/abs/1412.1415)
> * [ACZ23] Abdi, A., Cornuéjols, G., Zlatin, M. (2023). "On packing dijoins in digraphs and
>   weighted digraphs." *SIAM J. Discrete Math.* 37, pp. 2417--2461.
>   [arXiv:2202.00392](https://arxiv.org/abs/2202.00392)
> * [CLR25] Cornuéjols, G., Liu, S., Ravi, R. (2025). "Approximately packing dijoins via
>   nowhere-zero flows." *Combinatorica* 45. [arXiv:2311.04337](https://arxiv.org/abs/2311.04337)

*Quoted from [FormalConjectures/Other/WoodallConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 8 research or textbook statements: 1 open and 7 solved. It also has 2 API statements, counted here but not shown.

## `WoodallConjecture.woodall_conjecture`

Open: stated without proof.

> **Woodall's conjecture.** If every directed cut of a finite digraph has at least $k$ arcs, then
> there are $k$ pairwise disjoint dijoins [Wo78].

```lean
theorem woodall_conjecture :
    ∀ {V : Type} [Fintype V] (G : Digraph V) (k : ℕ),
      (∀ X, IsDicutShore G X → k ≤ (outArcs G X).ncard) →
      ∃ J : Fin k → Set (V × V), (∀ i, IsDijoin G (J i)) ∧ Pairwise (Disjoint on J)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WoodallConjecture.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean#L107).

## `WoodallConjecture.woodall_conjecture.variants.two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000033](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000033).

> The case $k = 2$: if every directed cut has at least two arcs, there are two disjoint
> dijoins [CLR25, Corollary 2].

```lean
theorem woodall_conjecture.variants.two {V : Type} [Fintype V] (G : Digraph V)
    (h : ∀ X, IsDicutShore G X → 2 ≤ (outArcs G X).ncard) :
    ∃ J₁ J₂ : Set (V × V), IsDijoin G J₁ ∧ IsDijoin G J₂ ∧ Disjoint J₁ J₂
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WoodallConjecture.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean#L117).

## `WoodallConjecture.woodall_conjecture.variants.div_six`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000016](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000016).

> If every directed cut has at least $k$ arcs, there are $\lfloor k/6 \rfloor$ pairwise disjoint
> dijoins [CLR25, Theorem 1].

```lean
theorem woodall_conjecture.variants.div_six {V : Type} [Fintype V] (G : Digraph V) (k : ℕ)
    (h : ∀ X, IsDicutShore G X → k ≤ (outArcs G X).ncard) :
    ∃ J : Fin (k / 6) → Set (V × V), (∀ i, IsDijoin G (J i)) ∧ Pairwise (Disjoint on J)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WoodallConjecture.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean#L126).

## `WoodallConjecture.woodall_conjecture.variants.three_dijoins`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000016](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000016).

> The weaker conjecture on the Open Problem Garden page: there is a $k$ such that every finite
> digraph whose directed cuts all have at least $k$ arcs has three pairwise disjoint dijoins. By
> [CLR25, Theorem 1] one can take $k = 18$.

```lean
theorem woodall_conjecture.variants.three_dijoins :
    ∃ k : ℕ, ∀ {V : Type} [Fintype V] (G : Digraph V),
      (∀ X, IsDicutShore G X → k ≤ (outArcs G X).ncard) →
      ∃ J : Fin 3 → Set (V × V), (∀ i, IsDijoin G (J i)) ∧ Pairwise (Disjoint on J)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WoodallConjecture.lean, line 136](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean#L136).

## `WoodallConjecture.woodall_conjecture.variants.dijoin_and_sub_one`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000033](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000033).

> If every directed cut has at least $k \ge 1$ arcs, the arcs contain a dijoin and a disjoint
> set of arcs meeting every directed cut in at least $k - 1$ arcs [ACZ23].

```lean
theorem woodall_conjecture.variants.dijoin_and_sub_one {V : Type} [Fintype V] (G : Digraph V)
    (k : ℕ) (hk : 1 ≤ k) (h : ∀ X, IsDicutShore G X → k ≤ (outArcs G X).ncard) :
    ∃ J₁ J₂ : Set (V × V), Disjoint J₁ J₂ ∧ IsDijoin G J₁ ∧ (∀ e ∈ J₂, G.Adj e.1 e.2) ∧
      ∀ X, IsDicutShore G X → k - 1 ≤ (J₂ ∩ outArcs G X).ncard
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WoodallConjecture.lean, line 146](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean#L146).

## `WoodallConjecture.woodall_conjecture.variants.source_sink_connected`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000018](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000018).

> Woodall's conjecture holds for acyclic digraphs in which every source reaches every sink by a
> directed path [Sc82], [FY87].

```lean
theorem woodall_conjecture.variants.source_sink_connected {V : Type} [Fintype V]
    (G : Digraph V) (hacyc : ∀ v, ¬ Relation.TransGen G.Adj v v)
    (hst : ∀ s t, (∀ u, ¬ G.Adj u s) → (∀ u, ¬ G.Adj t u) → Relation.ReflTransGen G.Adj s t)
    (k : ℕ) (h : ∀ X, IsDicutShore G X → k ≤ (outArcs G X).ncard) :
    ∃ J : Fin k → Set (V × V), (∀ i, IsDijoin G (J i)) ∧ Pairwise (Disjoint on J)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WoodallConjecture.lean, line 156](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean#L156).

## `WoodallConjecture.woodall_conjecture.variants.edmonds_giles_false`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000154](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000154).

> **The Edmonds–Giles conjecture is false.** There is a digraph with a set $S$ of arcs meeting
> every directed cut in at least two arcs such that $S$ does not contain two disjoint dijoins
> [Sc80]; see also [CEKSS16]. Schrijver's example has no parallel arcs after subdividing each arc
> and putting both halves of each arc of $S$ into the new set.

```lean
theorem woodall_conjecture.variants.edmonds_giles_false :
    ∃ (V : Type) (_ : Fintype V) (G : Digraph V) (S : Set (V × V)),
      (∀ e ∈ S, G.Adj e.1 e.2) ∧ (∀ X, IsDicutShore G X → 2 ≤ (S ∩ outArcs G X).ncard) ∧
      ¬ ∃ J₁ J₂ : Set (V × V), J₁ ⊆ S ∧ J₂ ⊆ S ∧ Disjoint J₁ J₂ ∧ IsDijoin G J₁ ∧
        IsDijoin G J₂
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WoodallConjecture.lean, line 169](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean#L169).

## `WoodallConjecture.woodall_conjecture.variants.lucchesi_younger`

Solved: stated here without proof.

> **The Lucchesi–Younger theorem.** If every dijoin of a finite digraph has at least $k$ arcs,
> then there are $k$ directed cuts with pairwise disjoint arc sets [LY78]. If the digraph is not
> weakly connected there is no dijoin, and the conclusion holds by repeating an empty dicut.

```lean
theorem woodall_conjecture.variants.lucchesi_younger {V : Type} [Fintype V] (G : Digraph V)
    (k : ℕ) (h : ∀ J, IsDijoin G J → k ≤ J.ncard) :
    ∃ X : Fin k → Set V, (∀ i, IsDicutShore G (X i)) ∧
      Pairwise (Disjoint on fun i ↦ outArcs G (X i))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WoodallConjecture.lean, line 180](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean#L180).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/WoodallConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WoodallConjecture.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/woodalls_conjecture)
