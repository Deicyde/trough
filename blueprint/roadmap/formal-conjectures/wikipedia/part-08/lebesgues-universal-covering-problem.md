---
declaration: theorem
origin: cited
lean: LebesgueUniversalCovering.lebesgue_universal_covering_problem
statement: formalized
---

# Lebesgue's universal covering problem

> Lebesgue's universal covering problem asks for the convex shape of smallest area in the plane that
> can cover every planar set of diameter one. A shape *covers* a set if it contains a congruent copy
> of the set, that is, the set may be rotated, translated or reflected to fit inside the shape.
>
> The problem was posed by Henri Lebesgue in a letter to Gyula Pál in 1914. Pál showed that a
> regular hexagon circumscribed about a circle of diameter one, with two corners cut off, is a
> universal cover of area $2 - 2/\sqrt{3} \approx 0.8453$. The best known upper bound is about
> $0.8441$, and the best known lower bound is $0.832$.
>
> The diameter of a set is expressed using $\operatorname{ediam}$, so that unbounded sets have
> infinite diameter and are excluded by the condition $\operatorname{ediam} A \le 1$.
>
> *References:*
> - [Wikipedia: Lebesgue's universal covering problem](https://en.wikipedia.org/wiki/Lebesgue%27s_universal_covering_problem)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
> - [Pál20] J. Pál, *Über ein elementares Variationsproblem*, Danske Mat.-Fys. Meddelelser III (1920).

*Quoted from [FormalConjectures/Wikipedia/LebesgueUniversalCovering.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LebesgueUniversalCovering.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 3 API statements, counted here but not shown.

## `LebesgueUniversalCovering.lebesgue_universal_covering_problem`

Open: stated without proof.

> **Lebesgue's universal covering problem.** What is the minimum area of a convex shape in the plane
> that can cover every planar set of diameter one (allowing rotations, translations and
> reflections)?

```lean
theorem lebesgue_universal_covering_problem :
    lebesgueCoveringConstant = lebesgue_universal_covering_problem.answer
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/LebesgueUniversalCovering.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LebesgueUniversalCovering.lean#L116).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LebesgueUniversalCovering.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LebesgueUniversalCovering.lean)
- [Wikipedia: Lebesgue's universal covering problem](https://en.wikipedia.org/wiki/Lebesgue%27s_universal_covering_problem)
