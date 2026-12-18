---
declaration: theorem
origin: cited
lean: Arxiv.«2606.11069».extremalSets_different_card, Arxiv.«2606.11069».extremalSets_largestGap_small, Arxiv.«2606.11069».extremalSets_even_proportion
statement: formalized
---

# Ruzsa numbers and the structure of extremal bases

> For $A \subseteq \mathbb{Z}/m\mathbb{Z}$ and $n \in \mathbb{Z}/m\mathbb{Z}$, let $\sigma_A(n)$ be
> the number of ordered pairs $(a, a')$ in $A^2$ with $a + a' \equiv n \pmod{m}$. The Ruzsa number
> $R_m$ is the least $r$ such that some $A$ has $1 \le \sigma_A(n) \le r$ for all $n$. Ruzsa proved
> that $R_m$ is bounded by an absolute constant. Let $\mathcal{A}_m$ be the set of
> $A \subseteq [0, m - 1]$ with $1 \le \sigma_A(n) \le R_m$ for all $n$.
>
> The paper disproves the conjecture of Ding and Zhao that $|R_{m+1} - R_m| \le 1$, and poses several
> problems on the structure of the sets in $\mathcal{A}_m$. The three problems formalized here ask
> whether $\mathcal{A}_m$ contains sets of different sizes, whether the largest cyclic gap of a set in
> $\mathcal{A}_m$ is $o(m)$, and whether the proportion of even elements tends to $1 / 2$ for even
> $m$.
>
> *Reference:* [arxiv/2606.11069](https://arxiv.org/abs/2606.11069)
> **Adjacent comparison bounds and extremal sets for Ruzsa numbers**

*Quoted from [FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `Arxiv.«2606.11069».extremalSets_different_card`

Open: stated without proof.

> **Problem 1.** For all sufficiently large $m$, are there two sets in $\mathcal{A}_m$ of different
> sizes?

```lean
theorem extremalSets_different_card :
    ∃ M, ∀ m ≥ M, ∃ A₁ ∈ extremalSets m, ∃ A₂ ∈ extremalSets m, A₁.card ≠ A₂.card
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean#L73).

## `Arxiv.«2606.11069».extremalSets_largestGap_small`

Open: stated without proof.

> **Problem 2.** Is $G(A) / m$ uniformly small over $A \in \mathcal{A}_m$, that is, does
> $\sup_{A \in \mathcal{A}_m} G(A) / m$ tend to $0$? The paper shows that its upper limit is at most
> $1 / 2$.

```lean
theorem extremalSets_largestGap_small :
    ∀ ε > 0, ∃ M, ∀ m ≥ M, ∀ A ∈ extremalSets m, (largestGap m A : ℝ) / m ≤ ε
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean#L83).

## `Arxiv.«2606.11069».extremalSets_even_proportion`

Open: stated without proof.

> **Problem 3.** For even $m$, does $\sup_{A \in \mathcal{A}_m} |p_m(A) - 1 / 2|$ tend to $0$?

```lean
theorem extremalSets_even_proportion :
    ∀ ε > 0, ∃ M, ∀ m ≥ M, Even m → ∀ A ∈ extremalSets m, |evenProportion A - 1 / 2| ≤ ε
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean#L91).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2606.11069/RuzsaNumbers.lean)
- [arxiv/2606.11069](https://arxiv.org/abs/2606.11069)
