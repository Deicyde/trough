---
declaration: theorem
origin: cited
lean: Erdos908.erdos_908, Erdos908.erdos_908.variants.continuous
statement: formalized
---

# Erdős Problem 908

> *References:*
> - [erdosproblems.com/908](https://www.erdosproblems.com/908)
> - [Er81b] Erdős, P., *My Scottish Book 'Problems'*. The Scottish Book (1981), 27-35.
> - [Er82e] Erdős, P., *Some of my favourite problems which recently have been solved*. (1982),
>   59-79.
> - [La80] Laczkovich, M., *Functions with measurable differences*. Acta Math. Acad. Sci. Hungar.
>   (1980), 217-235.

*Quoted from [FormalConjectures/ErdosProblems/908.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/908.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/908](https://www.erdosproblems.com/908).

The file states 2 research or textbook statements: 2 solved.

## `Erdos908.erdos_908`

Solved: stated here without proof.

> Let $f:\mathbb{R}\to \mathbb{R}$ be such that $f(x+h)-f(x)$ is measurable for every $h>0$. Is it
> true that
>
> $$f=g+h+r$$
>
> where $g$ is measurable, $h$ is additive (so $h(x+y)=h(x)+h(y)$), and $r(x+h)-r(x)=0$ for every
> $h$ and almost all (depending on $h$) $x$?
>
> A conjecture of de Bruijn and Erdős. Answered in the affirmative by Laczkovich [La80].
>
> Measurable means Lebesgue measurable, which is formalised as `AEMeasurable` with respect to the
> Lebesgue measure. The problem page asks for $g$ continuous; that version is false, see
> `erdos_908.variants.continuous`.

```lean
theorem erdos_908 :
    ∀ f : ℝ → ℝ, (∀ h : ℝ, 0 < h → AEMeasurable fun x ↦ f (x + h) - f x) →
      ∃ g a r : ℝ → ℝ, AEMeasurable g ∧ (∀ x y, a (x + y) = a x + a y) ∧
        (∀ h : ℝ, ∀ᵐ x, r (x + h) - r x = 0) ∧ f = g + a + r
```

Category `research solved`; AMS [26 Real functions](../../../by-subject/part-01/26-real-functions/README.md), [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md), [39 Difference and functional equations](../../../by-subject/part-02/39-difference-and-functional-equations/README.md). Declared in [FormalConjectures/ErdosProblems/908.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/908.lean#L52).

## `Erdos908.erdos_908.variants.continuous`

Solved: stated here without proof.

> The decomposition $f=g+h+r$ of `erdos_908` does not always exist with $g$ continuous.
>
> For example, let $f$ be the indicator function of $[0,1]$ and suppose $f=g+h+r$. For every $t$,
> the function $x\mapsto f(x+t)-f(x)-h(t)$ agrees almost everywhere with the continuous function
> $x\mapsto g(x+t)-g(x)$. This is impossible for $t=1/2$, since $f(x+1/2)-f(x)$ equals $1$ on
> $(-1/2,0)$ and $0$ on $(0,1/2)$.

```lean
theorem erdos_908.variants.continuous :
    ¬ ∀ f : ℝ → ℝ, (∀ h : ℝ, 0 < h → AEMeasurable fun x ↦ f (x + h) - f x) →
      ∃ g a r : ℝ → ℝ, Continuous g ∧ (∀ x y, a (x + y) = a x + a y) ∧
        (∀ h : ℝ, ∀ᵐ x, r (x + h) - r x = 0) ∧ f = g + a + r
```

Category `research solved`; AMS [26 Real functions](../../../by-subject/part-01/26-real-functions/README.md), [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md), [39 Difference and functional equations](../../../by-subject/part-02/39-difference-and-functional-equations/README.md). Declared in [FormalConjectures/ErdosProblems/908.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/908.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/908.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/908.lean)
- [erdosproblems.com/908](https://www.erdosproblems.com/908)
