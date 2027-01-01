---
declaration: theorem
origin: cited
lean: Arxiv.«2205.11204».question_20, Arxiv.«2205.11204».question_27, Arxiv.«2205.11204».question_33
statement: formalized
---

# Problems on $\beta\mathbb{N}$

> *Reference:* [arxiv/2205.11204](https://arxiv.org/abs/2205.11204)
> **Problems on $\beta\mathbb{N}$**
> by *Klaas Pieter Hart, Jan van Mill*
>
> The question numbers are those of version 5. The statements have no additional set-theoretic
> hypotheses.
>
> Question 21 is already stated as `OpenProblemsInTopologyII.Chapter19.problem_407_c_set`.
>
> * [CoHa99] Coplakova, E. and Hart, K. P., *Crowded rational ultrafilters*.
>   Topology Appl. 97 (1999), 79–84.
> * [vD92] van Douwen, E. K., *Better closed ultrafilters on $\mathbb{Q}$*.
>   Topology Appl. 47 (1992), 173–177.
> * [HavM90] Hart, K. P. and van Mill, J., *Open problems on $\beta\omega$*, in
>   *Open problems in topology*, North-Holland (1990), 97–125.

*Quoted from [FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open. It also has 4 test statements, counted here but not shown.

## `Arxiv.«2205.11204».question_20`

Open: stated without proof.

> Question 20. Is every subspace of $\mathbb{N}^*$ strongly zero-dimensional?
>
> Every closed subspace is strongly zero-dimensional.

```lean
theorem question_20 : ∀ S : Set (Remainder ℕ), IsStronglyZeroDimensional S
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean#L96).

## `Arxiv.«2205.11204».question_27`

Open: stated without proof.

> Question 27. Is there $p \in \mathbb{Q}_d^*$ such that
> $\mathcal{B} = \{A \in p : A$ is closed and nowhere dense in $\mathbb{Q}$ and without isolated
> points$\}$ is a base for $p$?
>
> Here $\mathbb{Q}_d$ is the set of rationals with the discrete topology, so $p$ is a free
> ultrafilter on the set $\mathbb{Q}$. Van Douwen called such ultrafilters gruff. They exist under
> Martin's axiom for countable partial orders [vD92] and under $\mathfrak{b} = \mathfrak{c}$
> [CoHa99].

```lean
theorem question_27 :
    ∃ p : Remainder ℚ, ∀ A ∈ p.1, ∃ B ∈ p.1,
      B ⊆ A ∧ IsClosed B ∧ IsNowhereDense B ∧ Preperfect B
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean#L110).

## `Arxiv.«2205.11204».question_33`

Open: stated without proof.

> Question 33. Is there a $p \in \mathbb{N}^*$ such that for every pair of commuting continuous maps
> $f, g : {}^\omega 2 \to {}^\omega 2$ there is an $x \in {}^\omega 2$ such that
> $p\text{-}\lim f^n(x) = p\text{-}\lim g^n(x) = x$?
>
> The answer is yes under Martin's axiom [HavM90].

```lean
theorem question_33 :
    ∃ p : Remainder ℕ, ∀ f g : (ℕ → Bool) → (ℕ → Bool), Continuous f → Continuous g →
      Function.Commute f g → ∃ x, Tendsto (fun n ↦ f^[n] x) p.1 (𝓝 x) ∧
        Tendsto (fun n ↦ g^[n] x) p.1 (𝓝 x)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean#L123).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/ProblemsOnBetaN.lean)
- [arxiv/2205.11204](https://arxiv.org/abs/2205.11204)
