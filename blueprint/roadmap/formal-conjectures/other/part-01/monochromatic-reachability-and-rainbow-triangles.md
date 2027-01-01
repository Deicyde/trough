---
declaration: theorem
origin: cited
lean: SandsSauerWoodrow.sands_sauer_woodrow, SandsSauerWoodrow.sands_sauer_woodrow.variants.two_colours, SandsSauerWoodrow.sands_sauer_woodrow.variants.shen, SandsSauerWoodrow.sands_sauer_woodrow.variants.four_colours, SandsSauerWoodrow.sands_sauer_woodrow.variants.two_colours_at_each_vertex, SandsSauerWoodrow.sands_sauer_woodrow.variants.rainbow_cycle
statement: formalized
---

# Monochromatic reachability and rainbow triangles in tournaments

> Sands, Sauer and Woodrow proved that in every finite tournament whose arcs are coloured with two
> colours some vertex reaches every other vertex by a monochromatic directed path [SSW82]. They
> asked whether the same holds for three colours when there is no rainbow directed triangle, that
> is, no directed $3$-cycle whose arcs have three distinct colours. The question is open [GO12],
> [AB19].
>
> Shen proved that the answer is yes for any number of colours if rainbow transitive triangles are
> also excluded, and that this extra hypothesis is needed for five or more colours [Sh88]. For four
> colours there are counterexamples [GR04]. The case with three colours is known when every vertex
> meets arcs of at most two colours [GR05], [GS09]. The results of [Sh88], [GR04] and [GR05] are
> cited here as summarised in [GS09] and [GO12].
>
> The Open Problem Garden page and [GS09] ask for a vertex that reaches every other vertex, while
> [SSW82], [Sh88] and [GO12] ask for a vertex reached from every other vertex. The two forms are
> equivalent by reversing all arcs. Here the first form is used throughout.
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/monochromatic_reachability_vs_rainbow_triangles)
> * [SSW82] Sands, B., Sauer, N., Woodrow, R. (1982). "On monochromatic paths in edge-coloured
>   digraphs." *J. Combin. Theory Ser. B* 33, pp. 271--275.
> * [Sh88] Shen, M. (1988). "On monochromatic paths in m-coloured tournaments." *J. Combin. Theory
>   Ser. B* 45, pp. 108--111.
> * [GR04] Galeana-Sánchez, H., Rojas-Monroy, R. (2004). "A counterexample to a conjecture on
>   edge-coloured tournaments." *Discrete Math.* 282, pp. 275--276.
> * [GR05] Galeana-Sánchez, H., Rojas-Monroy, R. (2005). "Monochromatic paths and at most
>   2-coloured arc sets in edge-coloured tournaments." *Graphs Combin.* 21, pp. 307--317.
> * [GS09] Georgakopoulos, A., Sprüssel, P. (2009). "On 3-coloured tournaments."
>   [arXiv:0904.1967](https://arxiv.org/abs/0904.1967)
> * [GO12] Galeana-Sánchez, H., O'Reilly-Regueiro, E. (2012). "Tournaments with kernels by
>   monochromatic paths." *Contrib. Discrete Math.* 7(2).
> * [AB19] Aikin, J., Bland, A. (2019). "Monochromatic sinks in 3-switched tournaments."
>   *Australas. J. Combin.* 73(1), pp. 71--83.

*Quoted from [FormalConjectures/Other/SandsSauerWoodrow.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SandsSauerWoodrow.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 2 open and 4 solved. It also has 3 test statements and 1 API statement, counted here but not shown.

## `SandsSauerWoodrow.sands_sauer_woodrow`

Open: stated without proof.

> **The Sands–Sauer–Woodrow problem.** If the arcs of a finite tournament are coloured with three
> colours and there is no rainbow directed triangle, is there a vertex that reaches every other
> vertex by a monochromatic directed path [SSW82]?

```lean
theorem sands_sauer_woodrow :
    ∀ {V : Type} [Fintype V] [Nonempty V] (G : Digraph V) (c : V → V → Fin 3),
      G.IsTournament → ¬ HasRainbowTriangle G c → ∃ v, ∀ w, MonoReachable G c v w
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/SandsSauerWoodrow.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SandsSauerWoodrow.lean#L84).

## `SandsSauerWoodrow.sands_sauer_woodrow.variants.two_colours`

Proved here.

> In a finite tournament whose arcs are coloured with two colours, some vertex reaches every
> other vertex by a monochromatic directed path [SSW82].

```lean
theorem sands_sauer_woodrow.variants.two_colours {V : Type} [Fintype V] [Nonempty V]
    (G : Digraph V) (c : V → V → Fin 2) (hG : G.IsTournament) :
    ∃ v, ∀ w, MonoReachable G c v w
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/SandsSauerWoodrow.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SandsSauerWoodrow.lean#L92).

## `SandsSauerWoodrow.sands_sauer_woodrow.variants.shen`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000168](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000168).

> **Shen's theorem.** For any number of colours, if a finite tournament has neither a rainbow
> directed triangle nor a rainbow transitive triangle, some vertex reaches every other vertex by a
> monochromatic directed path [Sh88].

```lean
theorem sands_sauer_woodrow.variants.shen {V : Type} [Fintype V] [Nonempty V] (G : Digraph V)
    (c : V → V → C) (hG : G.IsTournament) (hcyc : ¬ HasRainbowTriangle G c)
    (htrans : ¬ ∃ x y z, G.Adj x y ∧ G.Adj y z ∧ G.Adj x z ∧ c x y ≠ c y z ∧ c y z ≠ c x z ∧
      c x z ≠ c x y) :
    ∃ v, ∀ w, MonoReachable G c v w
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/SandsSauerWoodrow.lean, line 138](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SandsSauerWoodrow.lean#L138).

## `SandsSauerWoodrow.sands_sauer_woodrow.variants.four_colours`

Proved here.

> The analogue for four colours is false [GR04].

```lean
theorem sands_sauer_woodrow.variants.four_colours :
    ¬ ∀ {V : Type} [Fintype V] [Nonempty V] (G : Digraph V) (c : V → V → Fin 4),
      G.IsTournament → ¬ HasRainbowTriangle G c → ∃ v, ∀ w, MonoReachable G c v w
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/SandsSauerWoodrow.lean, line 197](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SandsSauerWoodrow.lean#L197).

## `SandsSauerWoodrow.sands_sauer_woodrow.variants.two_colours_at_each_vertex`

Solved: stated here without proof.

> The answer is yes when every vertex meets arcs of at most two of the three colours [GR05],
> [GS09].

```lean
theorem sands_sauer_woodrow.variants.two_colours_at_each_vertex {V : Type} [Fintype V]
    [Nonempty V] (G : Digraph V) (c : V → V → Fin 3) (hG : G.IsTournament)
    (hcyc : ¬ HasRainbowTriangle G c)
    (hv : ∀ x, ∃ i, ∀ y, (G.Adj x y → c x y ≠ i) ∧ (G.Adj y x → c y x ≠ i)) :
    ∃ v, ∀ w, MonoReachable G c v w
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/SandsSauerWoodrow.lean, line 208](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SandsSauerWoodrow.lean#L208).

## `SandsSauerWoodrow.sands_sauer_woodrow.variants.rainbow_cycle`

Open: stated without proof.

> The second question on the Open Problem Garden page, due to DeVos: for any number of colours,
> if a finite tournament has no rainbow directed cycle of any length, is there a vertex that
> reaches every other vertex by a monochromatic directed path? For three colours this is
> `sands_sauer_woodrow`.

```lean
theorem sands_sauer_woodrow.variants.rainbow_cycle :
    ∀ {V C : Type} [Fintype V] [Nonempty V] (G : Digraph V) (c : V → V → C), G.IsTournament →
      (¬ ∃ (n : ℕ) (p : Fin (n + 3) → V), Function.Injective p ∧
        (∀ i, G.Adj (p i) (p (i + 1))) ∧ Function.Injective fun i ↦ c (p i) (p (i + 1))) →
      ∃ v, ∀ w, MonoReachable G c v w
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/SandsSauerWoodrow.lean, line 220](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SandsSauerWoodrow.lean#L220).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/SandsSauerWoodrow.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SandsSauerWoodrow.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/monochromatic_reachability_vs_rainbow_triangles)
