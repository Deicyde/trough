---
declaration: theorem
origin: cited
lean: SeymourSecondNeighborhoodConjecture.seymour_second_neighborhood_conjecture, SeymourSecondNeighborhoodConjecture.seymour_second_neighborhood_conjecture.variants.tournament, SeymourSecondNeighborhoodConjecture.seymour_second_neighborhood_conjecture.variants.min_outdegree_le_six, SeymourSecondNeighborhoodConjecture.seymour_second_neighborhood_conjecture.variants.chen_shen_yuster
statement: formalized
---

# Seymour's second neighbourhood conjecture (1990)

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Second_neighborhood_problem)
> * [DL95] Dean, N. and Latka, B. J. (1995). "Squaring the tournament — an open problem."
>   *Congr. Numer.* 109, pp. 73--80.
> * [Fi96] Fisher, D. C. (1996). "Squaring a tournament: a proof of Dean's conjecture."
>   *J. Graph Theory* 23, pp. 43--48.
> * [HT00] Havet, F. and Thomassé, S. (2000). "Median orders of tournaments: a tool for the
>   second neighborhood problem and Sumner's conjecture." *J. Graph Theory* 35, pp. 244--256.
> * [KL01] Kaneko, Y. and Locke, S. C. (2001). "The minimum degree approach for Paul Seymour's
>   distance 2 conjecture." *Congr. Numer.* 148, pp. 201--206.
> * [CSY03] Chen, G., Shen, J. and Yuster, R. (2003). "Second neighborhood via first neighborhood
>   in digraphs." *Ann. Comb.* 7, pp. 15--20.
> * [OAI26] OpenAI (2026). *A proof of Seymour's second-neighborhood conjecture*. Preprint,
>   23 September 2026, not yet refereed, [preprint](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/paper.pdf).
>   Lean theorem `OAI.SeymourSecondNeighborhood.exists_goodVertex` in
>   [Main.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/Combinatorics/SecondNeighborhood/Main.lean).

*Quoted from [FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 1 test statement, counted here but not shown.

## `SeymourSecondNeighborhoodConjecture.seymour_second_neighborhood_conjecture`

Open: stated without proof.

> **Seymour's second neighbourhood conjecture (1990).**
>
> Every finite oriented graph with at least one vertex has a vertex $v$ whose second
> out-neighbourhood is at least as large as its first: $|N^{++}(v)| \ge |N^{+}(v)|$.
>
> OpenAI claims a proof [OAI26]. Its Lean theorem uses the same definitions of oriented graph and
> of first and second out-neighbourhoods as this file (for the relation `D.Adj`); the preprint has
> not yet been refereed and no Palomar entry exists, so the problem is kept open here.

```lean
theorem seymour_second_neighborhood_conjecture :
    ∀ {V : Type} [Fintype V] [DecidableEq V] [Nonempty V] (D : Digraph V) [DecidableRel D.Adj],
      IsOriented D → ∃ v, (outNeighbors D v).card ≤ (secondOutNeighbors D v).card
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean#L74).

## `SeymourSecondNeighborhoodConjecture.seymour_second_neighborhood_conjecture.variants.tournament`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000157](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000157).

> **Tournaments (Dean's conjecture; proved by Fisher 1996, and again by Havet–Thomassé 2000).**
>
> Every tournament has a vertex whose second out-neighbourhood is at least as large as its first.
>
> *References:* [DL95], [Fi96], [HT00].

```lean
theorem seymour_second_neighborhood_conjecture.variants.tournament
    {V : Type} [Fintype V] [DecidableEq V] [Nonempty V] (D : Digraph V) [DecidableRel D.Adj]
    (hD : D.IsTournament) :
    ∃ v, (outNeighbors D v).card ≤ (secondOutNeighbors D v).card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean#L88).

## `SeymourSecondNeighborhoodConjecture.seymour_second_neighborhood_conjecture.variants.min_outdegree_le_six`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000096](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000096).

> **Kaneko–Locke (2001): minimum out-degree at most `6`.**
>
> The conjecture holds for every oriented graph whose minimum out-degree is at most $6$.
>
> *Reference:* [KL01].

```lean
theorem seymour_second_neighborhood_conjecture.variants.min_outdegree_le_six
    {V : Type} [Fintype V] [DecidableEq V] [Nonempty V] (D : Digraph V) [DecidableRel D.Adj]
    (hD : IsOriented D) (hdeg : ∃ v, (outNeighbors D v).card ≤ 6) :
    ∃ v, (outNeighbors D v).card ≤ (secondOutNeighbors D v).card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean#L103).

## `SeymourSecondNeighborhoodConjecture.seymour_second_neighborhood_conjecture.variants.chen_shen_yuster`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000096](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000096).

> **Chen–Shen–Yuster (2003): a constant-factor version.**
>
> Every oriented graph has a vertex $v$ with $|N^{++}(v)| \ge \gamma\,|N^{+}(v)|$, where
> $\gamma = 0.657\ldots$ is the unique real root of $2x^3 + x^2 - 1 = 0$.
>
> *Reference:* [CSY03].

```lean
theorem seymour_second_neighborhood_conjecture.variants.chen_shen_yuster
    {V : Type} [Fintype V] [DecidableEq V] [Nonempty V] (D : Digraph V) [DecidableRel D.Adj]
    (hD : IsOriented D) (γ : ℝ) (hγ : 2 * γ ^ 3 + γ ^ 2 - 1 = 0) (hγ₀ : 0 < γ) :
    ∃ v, γ * (outNeighbors D v).card ≤ (secondOutNeighbors D v).card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean, line 119](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean#L119).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SeymourSecondNeighborhoodConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Second_neighborhood_problem)
