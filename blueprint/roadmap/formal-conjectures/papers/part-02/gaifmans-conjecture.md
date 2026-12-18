---
declaration: theorem
origin: cited
lean: GaifmanConjecture.gaifman_conjecture
statement: formalized
---

# Gaifman's Conjecture

> *References:*
> * Haim Gaifman, *Operations on relational structures, functors and classes. I*,
>   Proceedings of the Tarski Symposium (Proc. Sympos. Pure Math., Vol. XXV),
>   American Mathematical Society, 1974, pp. 21–39.
> * Anand Pillay and Saharon Shelah, *Classification theory over a predicate, I*,
>   Notre Dame J. Formal Logic 26(4), 1985, pp. 361–376.
> * [Saharon Shelah and Alexander Usvyatsov, *Stable amalgamation over a predicate and the Gaifman
>   property*](https://arxiv.org/abs/2507.12631), 2025 (Introduction and Section 2.1).

*Quoted from [FormalConjectures/Paper/GaifmanConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/GaifmanConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `GaifmanConjecture.gaifman_conjecture`

Open: stated without proof.

> **Gaifman's Conjecture (1974):** Let $L$ be a countable relational first-order language with a
> unary predicate $P$, and $T$ a complete $L$-theory implying $\exists x, P(x)$. If $T$ is relatively
> categorical over $P$ (for all $M, N \models T$, every $L$-isomorphism $M^P \cong N^P$ extends to an
> $L$-isomorphism $M \cong N$), then $T$ has the Gaifman property over $P$: every model of $T^P$ is
> $L$-isomorphic to $M^P$ for some $M \models T$.

```lean
theorem gaifman_conjecture {L : FirstOrder.Language.{u, v}} [L.IsRelational]
    (hL : Countable L.Symbols) (P : L.Relations 1) {T : L.Theory} (hT : T.IsComplete)
    (hP : ∀ M : Theory.ModelType.{u, v, max u v} T, Nonempty (pPart P M))
    (hcat : ∀ (M N : Theory.ModelType.{u, v, w} T) (f : pPart P M ≃[L] pPart P N),
      ∃ g : M ≃[L] N, ∀ x : pPart P M, g x = f x) :
    ∀ B : Theory.ModelType.{u, v, w} (theoryOfP P T),
      ∃ M : Theory.ModelType.{u, v, w} T, Nonempty (pPart P M ≃[L] B)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Paper/GaifmanConjecture.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/GaifmanConjecture.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/GaifmanConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/GaifmanConjecture.lean)
- [Saharon Shelah and Alexander Usvyatsov, *Stable amalgamation over a predicate and the Gaifman
  property*](https://arxiv.org/abs/2507.12631)
