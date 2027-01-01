---
declaration: theorem
origin: cited
lean: Books.AnalysisOfBooleanFunctions.degree_1_weight_conjecture
statement: formalized
---

# Degree-1 Fourier weight of linear threshold functions

> *Reference:*
> - [O'D14] R. O'Donnell, *Analysis of Boolean Functions*, Cambridge University Press (2014),
>   Conjecture 5.3. [doi:10.1017/CBO9781139814782](https://doi.org/10.1017/CBO9781139814782)
>
> We identify $\{-1, 1\}^n$ with $\mathbb{F}_2^n$, a bit $b$ standing for $(-1)^b$. The bound
> $\mathbf{W}^{\le 1}[f] \ge 1/2$ for every linear threshold function $f$ is [O'D14, Theorem 5.2].
> Majority functions show that $2/\pi$ would be best possible [O'D14, Exercise 2.22].

*Quoted from [FormalConjectures/Books/AnalysisOfBooleanFunctions/Degree1Weight.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Books/AnalysisOfBooleanFunctions/Degree1Weight.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `Books.AnalysisOfBooleanFunctions.degree_1_weight_conjecture`

Open: stated without proof.

> Every linear threshold function $f : \{-1, 1\}^n \to \{-1, 1\}$ satisfies
> $\mathbf{W}^{\le 1}[f] \ge 2/\pi$.

```lean
theorem degree_1_weight_conjecture (f : 𝔽₂ n → ℝ) (hf : IsLTF f) :
    2 / Real.pi ≤ fourierWeightLE 1 f
```

Category `research open`; AMS [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Books/AnalysisOfBooleanFunctions/Degree1Weight.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Books/AnalysisOfBooleanFunctions/Degree1Weight.lean#L69).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/AnalysisOfBooleanFunctions/Degree1Weight.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Books/AnalysisOfBooleanFunctions/Degree1Weight.lean)
- [doi:10.1017/CBO9781139814782](https://doi.org/10.1017/CBO9781139814782)
