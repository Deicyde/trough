---
catalog: module
lean: Turing.window, Turing.mem_window, Turing.card_window, Turing.MultiTapeNTM.RunPath.visitedByTapeHead, Turing.MultiTapeNTM.RunPath.spaceUsedByTape, Turing.MultiTapeNTM.RunPath.space, Turing.MultiTapeNTM.RunPath.spaceUsedByTape_le_card, Turing.MultiTapeNTM.RunPath.space_le_sum_card, Turing.MultiTapeNTM.RunPath.space_le_of_subset, Turing.MultiTapeNTM.RunPath.mem_visitedByTapeHead, Turing.MultiTapeNTM.RunPath.visitedByTapeHead_take_subset, Turing.MultiTapeNTM.RunPath.visitedByTapeHead_snoc, Turing.MultiTapeNTM.RunPath.InWindow, Turing.MultiTapeNTM.RunPath.InWindow.space_le, Turing.MultiTapeNTM.RunPath.InWindow.smash, Turing.MultiTapeNTM.RunPath.visitedByTapeHead_map, Turing.MultiTapeNTM.RunPath.space_map_le, Turing.MultiTapeNTM.ComputationPath.spaceUsedByTape, Turing.MultiTapeNTM.ComputationPath.space, Turing.MultiTapeNTM.RunsInSpace, Turing.MultiTapeNTM.RunsInSpace.mono, Turing.MultiTapeNTM.RunsInSpace.exists_space_max, Turing.MultiTapeNTM.RunsInSpace.numTapes_le, Turing.MultiTapeNTM.runsInSpace_zero_tapes
statement: formalized
proof: formalized
---

# Space usage of multi-tape Turing machines

`Cslib.Computability.Machines.Turing.MultiTape.Space`, in [Cslib/Computability/Machines/Turing/MultiTape/Space.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean), by Christian Reitwiessner, Samuel Schlesinger, Aviv Bar Natan.

> Defines the space used by a run path of a multi-tape Turing machine. Space usage counts the
> positions visited by each work-tape head along the path and sums over the tapes.
>
> `MultiTapeNTM.RunPath.InWindow` says that every head of a run path stays within the window
> `[-s, s]`, which bounds the space of the path.
>
> `MultiTapeNTM.RunPath.space_map_le` bounds the space of a run path mapped by `RunPath.map` through
> the head positions of the original path.
>
> ## Design
>
> The input tape is read-only with bounded head movement, and the output tape is write-only, so we
> ignore both for space usage. A work-tape cell is visited when its head occupies that position in any
> configuration of the path, including the initial and final configurations. Each cell counts once,
> regardless of repeated visits.
>
> Instead of considering the cells _visited_ by the work tape heads, some textbooks
> (including [AroraBarak09]) only consider the number of cells that contain
> a non-blank symbol at some point in the execution or the number of cells written to. This allows
> work tape heads to freely move at no cost as long as they do not write. It is
> important to note that this causes `DSPACE(1)` to include `DSPACE(log log n)`, a class that
> contains e.g. the non-regular language `{0^n 1^n | n ∈ ℕ}` (it is accepted by a TM that writes a
> single marker on the work tape and then counts the number of symbols by work tape head movement
> without writing).
> Defining space usage via "cells visited" thus yields the more fine-grained "complexity world" in
> which `DSPACE(1)` is exactly the class of regular languages.
>
> ## References
>
> * [S. Arora, B. Barak, *Computational Complexity: A Modern Approach*][AroraBarak09]

`Turing.window` (definition, [line 57](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L57))

> The window `[-s, s]` of tape positions allotted to a tape that uses `s` cells.

```lean
def window (s : ℕ) : Finset ℤ
```

`Turing.mem_window` (lemma, [line 60](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L60))

```lean
lemma mem_window {s : ℕ} {z : ℤ} : z ∈ window s ↔ z.natAbs ≤ s
```

`Turing.card_window` (lemma, [line 64](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L64))

```lean
lemma card_window (s : ℕ) : (window s).card = 2 * s + 1
```

`Turing.MultiTapeNTM.RunPath.visitedByTapeHead` (definition, [line 77](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L77))

> The set of positions visited by the head of work tape `i` along a run path.

```lean
def visitedByTapeHead (p : ntm.RunPath input) (i : Fin k) : Finset ℤ
```

`Turing.MultiTapeNTM.RunPath.spaceUsedByTape` (definition, [line 81](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L81))

> The number of positions visited by the head of work tape `i` along a run path.

```lean
def spaceUsedByTape (p : ntm.RunPath input) (i : Fin k) : ℕ
```

`Turing.MultiTapeNTM.RunPath.space` (definition, [line 85](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L85))

> The number of work tape cells visited along a run path.

```lean
def space (p : ntm.RunPath input) : ℕ
```

`Turing.MultiTapeNTM.RunPath.spaceUsedByTape_le_card` (lemma, [line 88](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L88))

> A set containing every position of a head along a path bounds the space used by its tape.

```lean
lemma spaceUsedByTape_le_card (p : ntm.RunPath input) {i : Fin k} {S : Finset ℤ}
    (h : ∀ c ∈ p, c.workTapePos i ∈ S) : p.spaceUsedByTape i ≤ S.card
```

`Turing.MultiTapeNTM.RunPath.space_le_sum_card` (lemma, [line 94](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L94))

> Sets containing every position of the heads along a path bound its space by their total
> size.

```lean
lemma space_le_sum_card (p : ntm.RunPath input) {S : Fin k → Finset ℤ}
    (h : ∀ c ∈ p, ∀ i, c.workTapePos i ∈ S i) : p.space ≤ ∑ i, (S i).card
```

`Turing.MultiTapeNTM.RunPath.space_le_of_subset` (lemma, [line 99](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L99))

> A path whose configurations all lie on another path visits no more cells.

```lean
lemma space_le_of_subset {p q : ntm.RunPath input} (h : ∀ c ∈ q, c ∈ p) : q.space ≤ p.space
```

`Turing.MultiTapeNTM.RunPath.mem_visitedByTapeHead` (lemma, [line 106](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L106))

> A path visits exactly the head positions of its configurations.

```lean
lemma mem_visitedByTapeHead (p : ntm.RunPath input) {i : Fin k} {z : ℤ} :
    z ∈ p.visitedByTapeHead i ↔ ∃ c ∈ p, c.workTapePos i = z
```

`Turing.MultiTapeNTM.RunPath.visitedByTapeHead_take_subset` (lemma, [line 111](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L111))

> A prefix of a path visits only cells that the path visits.

```lean
lemma visitedByTapeHead_take_subset (p : ntm.RunPath input) (j : Fin (p.length + 1)) (i : Fin k) :
    visitedByTapeHead (p.take j) i ⊆ p.visitedByTapeHead i
```

`Turing.MultiTapeNTM.RunPath.visitedByTapeHead_snoc` (lemma, [line 117](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L117))

> Extending a path by a configuration visits its head positions as well.

```lean
lemma visitedByTapeHead_snoc (p : ntm.RunPath input) (c : Cfg k Symbol State input)
    (h : ntm.Step p.last c) (i : Fin k) :
    visitedByTapeHead (p.snoc c h) i = insert (c.workTapePos i) (p.visitedByTapeHead i)
```

> ### Windows

`Turing.MultiTapeNTM.RunPath.InWindow` (definition, [line 126](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L126))

> Every head stays within the window `[-s, s]` along the path.

```lean
def InWindow (p : ntm.RunPath input) (s : ℕ) : Prop
```

`Turing.MultiTapeNTM.RunPath.InWindow.space_le` (lemma, [line 130](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L130))

> A path whose heads stay within `[-s, s]` visits at most `2 * s + 1` cells on each tape.

```lean
lemma InWindow.space_le {p : ntm.RunPath input} {s : ℕ} (h : p.InWindow s) :
    p.space ≤ k * (2 * s + 1)
```

`Turing.MultiTapeNTM.RunPath.InWindow.smash` (lemma, [line 135](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L135))

> Joining two paths whose heads stay within `[-s, s]` keeps them there.

```lean
lemma InWindow.smash {p q : ntm.RunPath input} {h : p.last = q.head} {s : ℕ}
    (hp : p.InWindow s) (hq : q.InWindow s) : InWindow (p.smash q h) s
```

> ### Mapped paths

`Turing.MultiTapeNTM.RunPath.visitedByTapeHead_map` (lemma, [line 143](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L143))

> If the head of tape `i'` of a mapped path follows the head of tape `i` of the source path, the
> two tapes visit the same cells.

```lean
lemma visitedByTapeHead_map (p : ntm.RunPath input)
    (f : (ntm.stepRel input).Hom (ntm'.stepRel input')) {i : Fin k} {i' : Fin k'}
    (h : ∀ c ∈ p, (f c).workTapePos i' = c.workTapePos i) :
    (p.map f).visitedByTapeHead i' = p.visitedByTapeHead i
```

`Turing.MultiTapeNTM.RunPath.space_map_le` (lemma, [line 152](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L152))

> **Space of a mapped path.** If tape `e j` of the mapped path follows tape `j` of `p`, and every
> other tape `l` stays in `window l`, the mapped path uses the space of `p` plus the cells of
> `window l` for every other tape `l`.

```lean
lemma space_map_le (p : ntm.RunPath input) (f : (ntm.stepRel input).Hom (ntm'.stepRel input'))
    (e : Fin k ↪ Fin k') (window : Fin k' → Finset ℤ)
    (hfollow : ∀ c ∈ p, ∀ j, (f c).workTapePos (e j) = c.workTapePos j)
    (hwindow : ∀ c ∈ p, ∀ l ∉ Set.range e, (f c).workTapePos l ∈ window l) :
    (p.map f).space ≤ p.space + ∑ l ∈ (Finset.univ.map e)ᶜ, (window l).card
```

`Turing.MultiTapeNTM.ComputationPath.spaceUsedByTape` (definition, [line 166](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L166))

> The number of positions visited by the head of work tape `i` along a computation path.

```lean
def ComputationPath.spaceUsedByTape (p : ntm.ComputationPath input) (i : Fin k) : ℕ
```

`Turing.MultiTapeNTM.ComputationPath.space` (definition, [line 170](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L170))

> The number of work tape cells visited along a computation path.

```lean
def ComputationPath.space (p : ntm.ComputationPath input) : ℕ
```

`Turing.MultiTapeNTM.RunsInSpace` (definition, [line 174](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L174))

> Every computation prefix on `input` visits at most `s` work-tape cells, regardless of its
> outcome.

```lean
def RunsInSpace (ntm : MultiTapeNTM k Symbol State) (input : List Symbol) (s : ℕ) : Prop
```

`Turing.MultiTapeNTM.RunsInSpace.mono` (lemma, [line 178](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L178))

> A space bound can be increased.

```lean
lemma RunsInSpace.mono {s s' : ℕ} (h : ntm.RunsInSpace input s) (hs : s ≤ s') :
    ntm.RunsInSpace input s'
```

`Turing.MultiTapeNTM.RunsInSpace.exists_space_max` (lemma, [line 183](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L183))

> A machine running in space `s` has a computation path visiting the most cells.

```lean
lemma RunsInSpace.exists_space_max {s : ℕ} (hs : ntm.RunsInSpace input s) :
    ∃ p : ntm.ComputationPath input, ∀ q : ntm.ComputationPath input, q.space ≤ p.space
```

`Turing.MultiTapeNTM.RunsInSpace.numTapes_le` (lemma, [line 194](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L194))

> A space bound is at least the number of work tapes, since the initial configuration
> visits one cell on each tape.

```lean
lemma RunsInSpace.numTapes_le {s : ℕ} (h : ntm.RunsInSpace input s) : k ≤ s
```

`Turing.MultiTapeNTM.runsInSpace_zero_tapes` (lemma, [line 201](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean#L201))

> A machine without work tapes satisfies every space bound.

```lean
lemma runsInSpace_zero_tapes (ntm : MultiTapeNTM 0 Symbol State) (input : List Symbol) (s : ℕ) :
    ntm.RunsInSpace input s
```

## Depends on

- [Nondeterministic Multi-Tape Turing Machines](nondeterministic.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Space.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Machines/Turing/MultiTape/Space.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Space.json)
