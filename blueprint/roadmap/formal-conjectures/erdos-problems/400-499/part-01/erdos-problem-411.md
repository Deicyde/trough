---
declaration: theorem
origin: cited
lean: Erdos411.erdos_411, Erdos411.erdos_411.variants.cambie
statement: formalized
---

# Erdős Problem 411

> *References:*
> - [erdosproblems.com/411](https://www.erdosproblems.com/411)
> - [ErGr80] P. Erdős and R. L. Graham, *Old and new problems and results in combinatorial number
>   theory*. Monographies de L'Enseignement Mathématique (1980), p. 81.
> - [OEIS A383044](https://oeis.org/A383044): numbers $m$ with $\phi(m) + \phi(m + \phi(m)) = m$.
> - [Ste25] S. Steinerberger, *On an iterated arithmetic function problem of Erdős and Graham*,
>   arXiv:2504.08023 (2025), §2.1.

*Quoted from [FormalConjectures/ErdosProblems/411.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/411.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/411](https://www.erdosproblems.com/411).

The file states 2 research or textbook statements: 2 open. It also has 3 test statements and 3 API statements, counted here but not shown.

## `Erdos411.erdos_411`

Open: stated without proof.

> Let $g_1=g(n)=n+\phi(n)$ and $g_k(n)=g(g_{k-1}(n))$. For which $n$ and $r$ is it true that
> $g_{k+r}(n)=2g_k(n)$ for all large $k$?
>
> Here `g^[k]` is the $k$-fold iterate of `g`. The known solutions with $r = 2$ include $n = 10$ and
> $n = 94$ (see `erdos_411.variants.ten` and `erdos_411.variants.ninety_four`), and more generally
> every $n$ whose orbit reaches $2^l p$ with $l \geq 1$ and $p \in \{2, 3, 5, 7, 35, 47\}$.
>
> Because the condition is only required for all large $k$, it is a property of the tail of the
> orbit and not of the seed: by [Ste25, §2.1] the case $r = 2$ reduces to the equation
> $\phi(m) + \phi(m + \phi(m)) = m$ (OEIS A383044) applied to some iterate $m = g_k(n)$, and the
> seed itself need not satisfy it. For instance $\phi(18) + \phi(18 + \phi(18)) = 14 \neq 18$, yet
> $g(18) = 24$ does satisfy the equation, so $(18, 2)$ is a solution
> (see `erdos_411.variants.eighteen`).

```lean
theorem erdos_411 :
    {p : ℕ × ℕ | 0 < p.1 ∧ 0 < p.2 ∧ ∀ᶠ k in atTop, g^[k + p.2] p.1 = 2 * g^[k] p.1} =
      erdos_411.answer
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/411.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/411.lean#L59).

## `Erdos411.erdos_411.variants.cambie`

Open: stated without proof.

> Cambie conjectures (comments on the problem page) that the only solutions have $r = 2$ and that
> the orbit of $n$ reaches $2^l p$ for some $l \geq 1$ and $p \in \{2, 3, 5, 7, 35, 47\}$.
>
> The membership is stated for an iterate `g^[j] p.1` rather than for `p.1` itself. Requiring it of
> the seed would be strictly stronger and false: $(18, 2)$ is a solution whose odd part is $9$, so
> it is excluded by any condition imposed directly on the seed, while `g^[1] 18 = 24 = 2 ^ 3 * 3`
> lies in the family. Taking $j = 0$ recovers the seed case.

```lean
theorem erdos_411.variants.cambie : {p : ℕ × ℕ | 0 < p.1 ∧ 0 < p.2 ∧ ∀ᶠ k in atTop, g^[k + p.2] p.1 = 2 * g^[k] p.1} =
      {p : ℕ × ℕ | p.2 = 2 ∧ ∃ j l, 1 ≤ l ∧
        ∃ q ∈ ({2, 3, 5, 7, 35, 47} : Finset ℕ), g^[j] p.1 = 2 ^ l * q}
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/411.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/411.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/411.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/411.lean)
- [erdosproblems.com/411](https://www.erdosproblems.com/411)
