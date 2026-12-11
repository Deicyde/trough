---
declaration: theorem
origin: cited
lean: Arxiv.«2604.22375».finite_of_isVPL_preimage_one, Arxiv.«2604.22375».isRegular_preimage_of_isVPLOver_of_not_isSymmetric, Arxiv.«2604.22375».isRegular_preimage_of_isVPL
statement: formalized
---

# Visibly pushdown sets in groups

> *Reference:* [arxiv/2604.22375](https://arxiv.org/abs/2604.22375)
> **Visibly Pushdown Languages in Groups**
> by *Laura Ciobanu, Daniel Turaev*
>
> Let $G = \langle X \rangle$ be a group with a finite generating set $X$. The alphabet
> $\Sigma = X \cup X^{-1}$ has two formal letters $x$ and $x^{-1}$ for each $x \in X$, and
> $\pi : \Sigma^* \to G$ is the canonical projection. A set $S \subseteq G$ is
> $\mathrm{VPL}^\forall$ if its full preimage $\pi^{-1}(S)$ is a visibly pushdown language over some
> split of $\Sigma$ into call, internal and return letters (`Language.IsVPL`). It is
> *recognisable* if $\pi^{-1}(S)$ is regular.
>
> Every recognisable set is $\mathrm{VPL}^\forall$, with all letters internal (Remark 1).
> Conjecture 1 asks for the converse in every group. Theorem 2 proves it for every split that is
> not symmetric. Theorem 1 is the case $S = \{1\}$: a group whose word problem is visibly pushdown
> is finite.
>
> The numbering follows version 1 of the arXiv paper.

*Quoted from [FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 1 test statement, counted here but not shown.

## `Arxiv.«2604.22375».finite_of_isVPL_preimage_one`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000095](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000095).

> **Theorem 1 (Ciobanu-Turaev, 2026).** If the word problem $\pi^{-1}(1)$ of a group $G$ with a
> finite generating set $X$ is a visibly pushdown language, then $G$ is finite.
>
> The paper also assumes $G \neq 1$, which is not needed here. It concludes as well that the word
> problem is regular, which then follows from Anisimov's theorem.

```lean
theorem finite_of_isVPL_preimage_one (X : Set G) (hX : X.Finite)
    (hgen : Subgroup.closure X = ⊤) (h : (preimage X {1}).IsVPL) : Finite G
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean#L89).

## `Arxiv.«2604.22375».isRegular_preimage_of_isVPLOver_of_not_isSymmetric`

Solved: stated here without proof.

> **Theorem 2 (Ciobanu-Turaev, 2026).** Let $G$ be a group with a finite generating set $X$, and
> fix a split of $\Sigma$ into call, internal and return letters that is not symmetric. If
> $\pi^{-1}(S)$ is a visibly pushdown language over this split, then $S$ is recognisable.

```lean
theorem isRegular_preimage_of_isVPLOver_of_not_isSymmetric (X : Set G) (hX : X.Finite)
    (hgen : Subgroup.closure X = ⊤) (kind : X × Bool → VPLetter) (hkind : ¬IsSymmetric kind)
    (S : Set G) (h : (preimage X S).IsVPLOver kind) : (preimage X S).IsRegular
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean#L99).

## `Arxiv.«2604.22375».isRegular_preimage_of_isVPL`

Open: stated without proof.

> **Conjecture 1 (Ciobanu-Turaev, 2026).** In every group, every $\mathrm{VPL}^\forall$ set is
> recognisable: if $G$ has a finite generating set $X$ and the full preimage $\pi^{-1}(S)$ of
> $S \subseteq G$ is a visibly pushdown language, then $\pi^{-1}(S)$ is regular.

```lean
theorem isRegular_preimage_of_isVPL (X : Set G) (hX : X.Finite)
    (hgen : Subgroup.closure X = ⊤) (S : Set G) (h : (preimage X S).IsVPL) :
    (preimage X S).IsRegular
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean#L110).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2604.22375/VisiblyPushdownGroups.lean)
- [arxiv/2604.22375](https://arxiv.org/abs/2604.22375)
