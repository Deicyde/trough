---
declaration: theorem
origin: cited
lean: Mathoverflow352937.exists_equivariant_flow
statement: formalized
---

# Is a $G$-bundle over $\mathbb{R}$ with all slabs isomorphic a trivial $G$-bundle?

> *Reference:* [mathoverflow/352937](https://mathoverflow.net/questions/352937)
> asked by user [*Bedovlat*](https://mathoverflow.net/users/89313/bedovlat)
>
> Let $G$ be a Lie group acting smoothly on a connected manifold $M$, and let $f : M \to \mathbb{R}$
> be smooth and $G$-invariant. Suppose that for any two open intervals $I, J \subseteq \mathbb{R}$
> the $G$-bundles $f^{-1}(I)$ and $f^{-1}(J)$ are isomorphic. Is $f$ then isomorphic to the trivial
> $G$-bundle $\mathbb{R} \times f^{-1}(0) \to \mathbb{R}$? The asker notes that a locally trivial
> bundle over $\mathbb{R}$ is trivial, so the issue is local triviality; the action need not be
> proper.
>
> Conventions:
> * Manifolds are finite-dimensional, Hausdorff, second countable, smooth and without boundary.
> * An open interval is an open, nonempty, order-connected subset of $\mathbb{R}$ (half-lines and
>   $\mathbb{R}$ included).
> * An isomorphism of the $G$-bundles over $I$ and $J$ is a $G$-equivariant diffeomorphism
>   $\Phi : f^{-1}(I) \to f^{-1}(J)$ (with inverse $\Psi$) over a diffeomorphism
>   $\varphi : I \to J$ (with smooth inverse $\psi : J \to I$) of the bases, i.e.
>   $f \circ \Phi = \varphi \circ f$. Maps are given on all of $M$ and only their restrictions
>   matter.
> * Since $f^{-1}(0)$ is not a priori a manifold, triviality is stated as the existence of a smooth
>   $G$-equivariant $\mathbb{R}$-flow $\mathrm{Fl}$ on $M$ with $f(\mathrm{Fl}(t, x)) = f(x) + t$.
>   This is equivalent: $x \mapsto (f(x), \mathrm{Fl}(-f(x), x))$ is then a $G$-equivariant
>   diffeomorphism $M \cong \mathbb{R} \times f^{-1}(0)$ over $\mathbb{R}$, and conversely a
>   trivialization gives such a flow.

*Quoted from [FormalConjectures/Mathoverflow/352937.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/352937.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `Mathoverflow352937.exists_equivariant_flow`

Open: stated without proof.

> Let $G$ be a Lie group acting smoothly on a connected manifold $M$ and $f : M \to \mathbb{R}$ a
> smooth $G$-invariant function such that $f^{-1}(I)$ and $f^{-1}(J)$ are isomorphic $G$-bundles for
> any two open intervals $I, J$. Is $f : M \to \mathbb{R}$ a trivial $G$-bundle, i.e. is there a
> smooth $G$-equivariant flow $\mathrm{Fl}$ on $M$ with $f(\mathrm{Fl}(t, x)) = f(x) + t$?

```lean
theorem exists_equivariant_flow :
    ∀ (E : Type) [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
      (M : Type) [TopologicalSpace M] [ChartedSpace E M] [IsManifold 𝓘(ℝ, E) ∞ M] [T2Space M]
      [SecondCountableTopology M] [ConnectedSpace M]
      (EG : Type) [NormedAddCommGroup EG] [NormedSpace ℝ EG] [FiniteDimensional ℝ EG]
      (G : Type) [Group G] [TopologicalSpace G] [ChartedSpace EG G]
      [LieGroup 𝓘(ℝ, EG) ∞ G] [T2Space G] [SecondCountableTopology G] [MulAction G M],
      ContMDiff (𝓘(ℝ, EG).prod 𝓘(ℝ, E)) 𝓘(ℝ, E) ∞ (fun p : G × M => p.1 • p.2) →
      ∀ f : M → ℝ, ContMDiff 𝓘(ℝ, E) 𝓘(ℝ, ℝ) ∞ f →
      (∀ (g : G) (x : M), f (g • x) = f x) →
      (∀ I J : Set ℝ, IsOpenInterval I → IsOpenInterval J → SlabIso (E := E) (G := G) f I J) →
      ∃ Fl : ℝ × M → M,
        ContMDiff (𝓘(ℝ, ℝ).prod 𝓘(ℝ, E)) 𝓘(ℝ, E) ∞ Fl ∧
        (∀ x, Fl (0, x) = x) ∧
        (∀ (s t : ℝ) (x : M), Fl (s, Fl (t, x)) = Fl (s + t, x)) ∧
        (∀ (t : ℝ) (x : M), f (Fl (t, x)) = f x + t) ∧
        (∀ (g : G) (t : ℝ) (x : M), Fl (t, g • x) = g • Fl (t, x))
```

Category `research open`; AMS [57 Manifolds and cell complexes](../../by-subject/part-02/57-manifolds-and-cell-complexes/README.md), [58 Global analysis, analysis on manifolds](../../by-subject/part-02/58-global-analysis-analysis-on-manifolds/README.md). Declared in [FormalConjectures/Mathoverflow/352937.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/352937.lean#L98).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/352937.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/352937.lean)
- [mathoverflow/352937](https://mathoverflow.net/questions/352937)
