---
declaration: theorem
origin: cited
lean: Arxiv.«2610.08168».kuperberg_quadrilateral, Arxiv.«2610.08168».chord_conjecture
statement: formalized
---

# Kuperberg's quadrilateral conjecture and the chord conjecture

> Kuperberg conjectured in 1983 that every convex body $K$ in the plane is contained in a
> quadrilateral of area at most $3 / \sqrt{5} \cdot |K|$. The extremal bodies are the affine-regular
> pentagons. The best known upper bound for the constant is the explicit
> $(1 - 2.6 \cdot 10^{-7}) \sqrt{2}$ of Fodor and Grundbacher.
>
> The paper proposes a stronger statement of a polygonal nature, the *chord conjecture*: every
> convex polygon $P$ is contained in a quadrilateral of area at most $3 / \sqrt{5} \cdot |P|$ whose
> sides are parallel to sides or diagonals of $P$. For pentagons it is a theorem of Hong, Ismailescu,
> Kwak and Park. By Proposition 2.3 the chord conjecture implies Kuperberg's area bound. The argument
> does not yield the equality characterization of the extremal bodies, so the declarations below are
> the inequality parts of Conjectures 1.1 and 2.2 only.
>
> In both statements a quadrilateral may be degenerate, so a triangle is allowed.
>
> *Reference:* [arxiv/2610.08168](https://arxiv.org/abs/2610.08168)
> **A note on Kuperberg's quadrilateral conjecture**
> by *Viktor Vígh*

*Quoted from [FormalConjectures/Arxiv/2610.08168/KuperbergQuadrilateral.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.08168/KuperbergQuadrilateral.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2610.08168».kuperberg_quadrilateral`

Open: stated without proof.

> **Kuperberg's quadrilateral conjecture** (the inequality part of Conjecture 1.1): every convex
> body $K$ in the plane is contained in a quadrilateral of area at most $3 / \sqrt{5} \cdot |K|$.

```lean
theorem kuperberg_quadrilateral (K : Set Plane) (hK : Convex ℝ K) (hc : IsCompact K)
    (hi : (interior K).Nonempty) :
    ∃ q : Fin 4 → Plane, K ⊆ convexHull ℝ (Set.range q) ∧
      volume (convexHull ℝ (Set.range q)) ≤ ENNReal.ofReal (3 / √5) * volume K
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2610.08168/KuperbergQuadrilateral.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.08168/KuperbergQuadrilateral.lean#L57).

## `Arxiv.«2610.08168».chord_conjecture`

Open: stated without proof.

> **The chord conjecture** (the inequality part of Conjecture 2.2): a convex polygon $P$, given by its
> set $S$ of vertices in convex position, is contained in a quadrilateral $Q$ of area at most
> $3 / \sqrt{5} \cdot |P|$ whose sides are parallel to sides or diagonals of $P$. Here $Q$ is an
> intersection of four half-planes $\{x \mid \langle n_i, x\rangle \le b_i\}$, and each side direction
> is orthogonal to the normal $n_i$.

```lean
theorem chord_conjecture (S : Finset Plane) (hS : 3 ≤ S.card)
    (hconv : ∀ p ∈ S, p ∉ convexHull ℝ (↑(S.erase p) : Set Plane)) :
    ∃ (n : Fin 4 → Plane) (b : Fin 4 → ℝ),
      (∀ i, n i ≠ 0 ∧ ∃ p ∈ S, ∃ r ∈ S, p ≠ r ∧ inner ℝ (n i) (p - r) = 0) ∧
      convexHull ℝ (↑S : Set Plane) ⊆ {x | ∀ i, inner ℝ (n i) x ≤ b i} ∧
      volume {x : Plane | ∀ i, inner ℝ (n i) x ≤ b i} ≤
        ENNReal.ofReal (3 / √5) * volume (convexHull ℝ (↑S : Set Plane))
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2610.08168/KuperbergQuadrilateral.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.08168/KuperbergQuadrilateral.lean#L71).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.08168/KuperbergQuadrilateral.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.08168/KuperbergQuadrilateral.lean)
- [arxiv/2610.08168](https://arxiv.org/abs/2610.08168)
