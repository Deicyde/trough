---
catalog: module
lean: RegularExpression.mem_sum_matches', RegularExpression.iSup_matches'
statement: formalized
proof: formalized
---

# Regular Expressions (additional definitions and theorems)

`Cslib.Computability.Languages.RegularExpressions`, in [Cslib/Computability/Languages/RegularExpressions.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Languages/RegularExpressions.lean), by Chi-Yun Hsu.

> This file contains additional definitions and theorems about `RegularExpression`
> as defined and developed in `Mathlib.Computability.RegularExpressions`.

`RegularExpression.mem_sum_matches'` (theorem, [line 30](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Languages/RegularExpressions.lean#L30))

```lean
theorem mem_sum_matches' (rs : List (RegularExpression α)) (x : List α) :
    x ∈ rs.sum.matches' ↔ ∃ r ∈ rs, x ∈ r.matches'
```

`RegularExpression.iSup_matches'` (theorem, [line 37](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Languages/RegularExpressions.lean#L37))

```lean
theorem iSup_matches' {I : Type*} [Finite I] {s : Set I} {l : I → Language α}
    (h : ∀ i ∈ s, ∃ r : RegularExpression α, l i = r.matches') :
    ∃ r : RegularExpression α, (⨆ i ∈ s, l i) = r.matches'
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Computability/Languages/RegularExpressions.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Languages/RegularExpressions.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Computability.Languages.RegularExpressions.json)
