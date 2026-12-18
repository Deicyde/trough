---
declaration: theorem
origin: cited
lean: Arxiv.«0911.2384».honeycomb_array_conjecture
statement: formalized
---

# Twelve honeycomb arrays up to symmetry

> A honeycomb array has one dot in each of $n$ consecutive rows in each of the three directions
> of the hexagonal grid. All differences between distinct dots are distinct as ordered vectors.
> Blackburn, Panoui, Paterson and Stinson conjecture that there are exactly twelve arrays up to
> symmetry.
>
> By Corollary 2 each array can be centered in a hexagon of radius $r$ with $2r+1$ dots.
> In integer coordinates $x+y+z=0$ the rows in the three directions are the level sets of
> $x,y,z$. After centering, the symmetries permute the coordinates and may negate all three.
>
> *Reference:* S. R. Blackburn, A. Panoui, M. B. Paterson and D. R. Stinson,
> [Honeycomb arrays](https://arxiv.org/abs/0911.2384), Corollary 2 and Conjecture 1.

*Quoted from [FormalConjectures/Arxiv/0911.2384/HoneycombArrays.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/0911.2384/HoneycombArrays.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«0911.2384».honeycomb_array_conjecture`

Open: stated without proof.

> Conjecture 1. There are exactly twelve honeycomb arrays up to symmetry.

```lean
theorem honeycomb_array_conjecture :
    (orbit '' {A | ∃ r : ℕ, IsHoneycomb r A}).ncard = 12
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/0911.2384/HoneycombArrays.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/0911.2384/HoneycombArrays.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/0911.2384/HoneycombArrays.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/0911.2384/HoneycombArrays.lean)
- [Honeycomb arrays](https://arxiv.org/abs/0911.2384)
