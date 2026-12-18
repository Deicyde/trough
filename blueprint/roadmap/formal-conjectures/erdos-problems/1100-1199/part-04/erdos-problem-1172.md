---
declaration: theorem
origin: cited
lean: Erdos1172.erdos_1172.part1, Erdos1172.erdos_1172.part2, Erdos1172.erdos_1172.part3, Erdos1172.erdos_rado_binary_instance
statement: formalized
---

# Erdős Problem 1172

> *References:*
> - [erdosproblems.com/1172](https://www.erdosproblems.com/1172)
> - [ErRa56] Erdős, P. and Rado, R., *A partition calculus in set theory*.
>   Bull. Amer. Math. Soc. (1956), 427–489.
>
> This file states the three partition questions under GCH. The fourth question asks for
> consistency with GCH and is not included here.

*Quoted from [FormalConjectures/ErdosProblems/1172.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1172.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1172](https://www.erdosproblems.com/1172).

The file states 4 research or textbook statements: 3 open and 1 solved.

## `Erdos1172.erdos_1172.part1`

Open: stated without proof.

> **Erdős–Hajnal Problem 1172, Part 1.** Does GCH imply
> $\omega_3 \to (\omega_2, \omega_1 + 2)^2$.

```lean
theorem erdos_1172.part1 :
    GCH → OrdinalRamsey (ω_ 3) (ω_ 2) (ω_ 1 + 2)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1172.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1172.lean#L43).

## `Erdos1172.erdos_1172.part2`

Open: stated without proof.

> **Erdős–Hajnal Problem 1172, Part 2.** Does GCH imply
> $\omega_3 \to (\omega_2 + \omega_1, \omega_2 + \omega)^2$.

```lean
theorem erdos_1172.part2 :
    GCH → OrdinalRamsey (ω_ 3) (ω_ 2 + ω_ 1) (ω_ 2 + ω)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1172.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1172.lean#L52).

## `Erdos1172.erdos_1172.part3`

Open: stated without proof.

> **Erdős–Hajnal Problem 1172, Part 3.** Does GCH imply
> $\omega_2 \to (\omega_1^{\omega+2} + 2, \omega_1 + 2)^2$.

```lean
theorem erdos_1172.part3 :
    GCH → OrdinalRamsey (ω_ 2) (ω_ 1 ^ (ω + 2) + 2) (ω_ 1 + 2)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1172.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1172.lean#L61).

## `Erdos1172.erdos_rado_binary_instance`

Solved: stated here without proof.

> **Erdős–Rado theorem** [ErRa56] specialized under GCH:
> $\omega_2 \to (\omega_1 + 1, \omega_1 + 1)^2$. Under GCH, $(2^{\aleph_0})^+ = \aleph_2$,
> so the Erdős–Rado theorem at $\kappa = \aleph_0$ gives a monochromatic clique of order
> type $\omega_1 + 1$ in any 2-coloring of $K_{\omega_2}$. The statements in Problem 1172
> seek strictly larger homogeneous sets and represent open extensions of this theorem.

```lean
theorem erdos_rado_binary_instance (hGCH : GCH) :
    OrdinalRamsey (ω_ 2) (ω_ 1 + 1) (ω_ 1 + 1)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1172.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1172.lean#L73).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1172.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1172.lean)
- [erdosproblems.com/1172](https://www.erdosproblems.com/1172)
