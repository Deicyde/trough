---
declaration: theorem
origin: cited
lean: Erdos580.erdos_580, Erdos580.erdos_580.variants.ajtai_komlos_szemeredi, Erdos580.erdos_580.variants.zhao, Erdos580.erdos_580.variants.komlos_sos
statement: formalized
---

# Erdős Problem 580

> *References:*
> - [erdosproblems.com/580](https://www.erdosproblems.com/580)
> - [AKS95] Ajtai, Miklós, Komlós, János, and Szemerédi, Endre, *On a conjecture of Loebl*.
>   Graph theory, combinatorics, and algorithms, Vol. 1, 2 (1995), 1135-1146.
> - [Zh11] Zhao, Yi, *Proof of the $(n/2-n/2-n/2)$ conjecture for large $n$*.
>   Electron. J. Combin. (2011), Paper 27, 61.

*Quoted from [FormalConjectures/ErdosProblems/580.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/580.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/580](https://www.erdosproblems.com/580).

The file states 4 research or textbook statements: 2 open and 2 solved.

## `Erdos580.erdos_580`

Open: stated without proof.

> Let $G$ be a graph on $n$ vertices such that at least $n/2$ vertices have degree at least
> $n/2$. Must $G$ contain every tree on at most $n/2$ vertices?

```lean
theorem erdos_580 : ∀ (n : ℕ) (G : SimpleGraph (Fin n)),
      n ≤ 2 * (Finset.univ.filter (fun v => n ≤ 2 * G.degree v)).card →
        ∀ m : ℕ, 2 * m ≤ n → ∀ T : SimpleGraph (Fin m), T.IsTree → T.IsContained G
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/580.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/580.lean#L43).

## `Erdos580.erdos_580.variants.ajtai_komlos_szemeredi`

Solved: stated here without proof.

> Ajtai, Komlós, and Szemerédi [AKS95] proved an asymptotic version, where at least
> $(1+\epsilon)n/2$ vertices have degree at least $(1+\epsilon)n/2$ (and $n$ is sufficiently
> large depending on $\epsilon$).

```lean
theorem erdos_580.variants.ajtai_komlos_szemeredi :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ∀ G : SimpleGraph (Fin n),
      (1 + ε) * (n : ℝ) / 2 ≤
        ((Finset.univ.filter (fun v =>
          (1 + ε) * (n : ℝ) / 2 ≤ (G.degree v : ℝ))).card : ℝ) →
        ∀ m : ℕ, 2 * m ≤ n → ∀ T : SimpleGraph (Fin m), T.IsTree → T.IsContained G
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/580.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/580.lean#L55).

## `Erdos580.erdos_580.variants.zhao`

Solved: stated here without proof.

> Zhao [Zh11] has proved this conjecture holds for all sufficiently large $n$.

```lean
theorem erdos_580.variants.zhao :
    ∀ᶠ n : ℕ in atTop, ∀ G : SimpleGraph (Fin n),
      n ≤ 2 * (Finset.univ.filter (fun v => n ≤ 2 * G.degree v)).card →
        ∀ m : ℕ, 2 * m ≤ n → ∀ T : SimpleGraph (Fin m), T.IsTree → T.IsContained G
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/580.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/580.lean#L68).

## `Erdos580.erdos_580.variants.komlos_sos`

Open: stated without proof.

> Komlós and Sós conjectured the generalisation that if at least $n/2$ vertices have
> degree at least $k$ then $G$ contains any tree with $k$ vertices.
>
> The host graph is nonempty to exclude the vacuous degree condition on an empty graph.

```lean
theorem erdos_580.variants.komlos_sos : ∀ n : ℕ, 0 < n → ∀ (k : ℕ) (G : SimpleGraph (Fin n)),
      n ≤ 2 * (Finset.univ.filter (fun v => k ≤ G.degree v)).card →
        ∀ T : SimpleGraph (Fin k), T.IsTree → T.IsContained G
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/580.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/580.lean#L82).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/580.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/580.lean)
- [erdosproblems.com/580](https://www.erdosproblems.com/580)
