---
declaration: theorem
origin: cited
lean: Erdos1173.erdos_1173, Erdos1173.erdos_1173.variants.free_set_mono, Erdos1173.erdos_1173.variants.image_lt_aleph_succ
statement: formalized
---

# Erdős Problem 1173

> *References:*
> - [erdosproblems.com/1173](https://www.erdosproblems.com/1173)
> - [EH74] Erdős, Paul and Hajnal, András, *Unsolved and solved problems in set theory*.
>   Proceedings of the Tarski Symposium, Proc. Sympos. Pure Math. 25 (1974), 269--287.
> - [GoMo26] Alexander Gomez and Divij Motwani, *A set mapping on $\omega_{\omega+1}$ with no large
>   free set*. (2026). [PDF](https://github.com/divij-mot/erdos1173/blob/e473185945ca3fc44a9d1c6a1ac49e0924cec2fd/paper.pdf)
> - [Sh10] Shelah, Saharon, *Diamonds*. Proc. Amer. Math. Soc. 138 (2010), 2151--2161.

*Quoted from [FormalConjectures/ErdosProblems/1173.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1173.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1173](https://www.erdosproblems.com/1173).

The file states 3 research or textbook statements: 1 solved and 2 textbook results. It also has 4 test statements, counted here but not shown.

## `Erdos1173.erdos_1173`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000026&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000026&version=1).

> **Erdős–Hajnal Problem 1173** [EH74]. Assume GCH. Let
> $f : \omega_{\omega+1} \to [\omega_{\omega+1}]^{\leq \aleph_\omega}$
> be a set mapping such that $|f(\alpha) \cap f(\beta)| < \aleph_\omega$ for all
> $\alpha \neq \beta$. Does there exist a free set of cardinality $\aleph_{\omega+1}$?
>
> No. Assuming only $2^{\aleph_\omega} = \aleph_{\omega+1}$ (in particular under GCH), there is
> such a set mapping with no free set of cardinality $\aleph_{\omega+1}$. The construction uses
> $\diamondsuit$ at $\aleph_{\omega+1}$, which follows from this hypothesis by a theorem of Shelah
> [Sh10].
>
> This was proved by Alex Gomez and Divij Motwani [GoMo26], who also formalized the proof in Lean 4,
> including the needed case of Shelah's theorem; see the linked Palomar entry.

```lean
theorem erdos_1173 :
    GCH →
    ¬ ∀ f : (ω_ (ω + 1)).ToType → Set (ω_ (ω + 1)).ToType,
      IsSetMapping f →
      ∃ Y : Set (ω_ (ω + 1)).ToType, IsFreeSet f Y ∧ #Y = ℵ_ (ω + 1)
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/ErdosProblems/1173.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1173.lean#L70).

## `Erdos1173.erdos_1173.variants.free_set_mono`

Textbook result, proved here.

> Free sets are downward-closed under inclusion.

```lean
theorem erdos_1173.variants.free_set_mono
    (f : (ω_ (ω + 1)).ToType → Set (ω_ (ω + 1)).ToType)
    {Y Z : Set (ω_ (ω + 1)).ToType}
    (hYZ : Z ⊆ Y) (hY : IsFreeSet f Y) : IsFreeSet f Z
```

Category `textbook`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/ErdosProblems/1173.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1173.lean#L109).

## `Erdos1173.erdos_1173.variants.image_lt_aleph_succ`

Textbook result, proved here.

> Under `IsSetMapping f`, each image has cardinality `< ℵ_{ω+1}`.

```lean
theorem erdos_1173.variants.image_lt_aleph_succ
    (f : (ω_ (ω + 1)).ToType → Set (ω_ (ω + 1)).ToType)
    (hf : IsSetMapping f)
    (α : (ω_ (ω + 1)).ToType) :
    #(f α) < ℵ_ (ω + 1)
```

Category `textbook`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/ErdosProblems/1173.lean, line 118](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1173.lean#L118).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1173.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1173.lean)
- [erdosproblems.com/1173](https://www.erdosproblems.com/1173)
