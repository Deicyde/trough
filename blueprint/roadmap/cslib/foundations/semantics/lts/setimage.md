---
catalog: module
lean: Cslib.LTS.setImage, Cslib.LTS.setImageMultistep, Cslib.LTS.mem_setImage, Cslib.LTS.tr_setImage, Cslib.LTS.mem_setImageMultistep, Cslib.LTS.mTr_setImage, Cslib.LTS.setImage_empty, Cslib.LTS.setImageMultistep_setImage_head, Cslib.LTS.setImageMultistep_foldl_setImage, Cslib.LTS.mem_foldl_setImage, Cslib.LTS.setImage_singleton, Cslib.LTS.setImage_union, Cslib.LTS.setImage_iUnion, Cslib.LTS.setImage_mono, Cslib.LTS.setImageMultistep_nil, Cslib.LTS.setImageMultistep_empty, Cslib.LTS.setImageMultistep_singleton, Cslib.LTS.setImageMultistep_union, Cslib.LTS.setImageMultistep_iUnion, Cslib.LTS.setImageMultistep_mono, Cslib.LTS.setImageMultistep_append, Cslib.LTS.toSubsetLTS, Cslib.LTS.toSubsetLTS_tr, Cslib.LTS.toSubsetLTS.instFunctional, Cslib.LTS.toSubsetLTS_mTr
statement: formalized
proof: formalized
---

# Images of sets of states

`Cslib.Foundations.Semantics.LTS.SetImage`, in [Cslib/Foundations/Semantics/LTS/SetImage.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean), by Fabrizio Montesi, Yusuf Demir.

> The image of a set of states of an `LTS` along a label and along a list of labels, with lemmas on
> membership, singletons, the empty set and the empty list, unions, monotonicity and concatenation.
>
> ## Main definitions
>
> - `LTS.setImage`: the `μ`-image of a set of states.
> - `LTS.setImageMultistep`: the `μs`-image of a set of states, for a list of labels `μs`.
> - `LTS.toSubsetLTS`: the subset construction, whose states are sets of states.
>
> ## Main statements
>
> - `LTS.mem_setImage`, `LTS.mem_setImageMultistep`: membership through `Tr` and `MTr`.
> - `LTS.setImageMultistep_foldl_setImage`: the multistep image is a left fold of `setImage`.
> - `LTS.setImage_union`, `LTS.setImageMultistep_union`: images distribute over unions.
> - `LTS.setImageMultistep_append`: the image along `μs₁ ++ μs₂` is the image along `μs₂` of the
>   image along `μs₁`.
> - `LTS.toSubsetLTS_mTr`: the multistep transitions of the subset construction take multistep
>   images.

`Cslib.LTS.setImage` (definition, [line 47](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L47))

> The `μ`-image of a set of states `S` is the union of all `μ`-images of the states in `S`.

```lean
def setImage (S : Set State) (μ : Label) : Set State
```

`Cslib.LTS.setImageMultistep` (definition, [line 53](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L53))

> The `μs`-image of a set of states `S`, where `μs` is a list of labels, is the union of all
> `μs`-images of the states in `S`.

```lean
def setImageMultistep (S : Set State) (μs : List Label) : Set State
```

`Cslib.LTS.mem_setImage` (theorem, [line 58](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L58))

> Characterisation of `setImage` wrt `Tr`.

```lean
theorem mem_setImage {lts : LTS State Label} :
  s' ∈ lts.setImage S μ ↔ ∃ s ∈ S, lts.Tr s μ s'
```

`Cslib.LTS.tr_setImage` (theorem, [line 63](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L63))

```lean
theorem tr_setImage {lts : LTS State Label} (hs : s ∈ S) (htr : lts.Tr s μ s') :
  s' ∈ lts.setImage S μ
```

`Cslib.LTS.mem_setImageMultistep` (theorem, [line 68](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L68))

> Characterisation of `setImageMultistep` with `MTr`.

```lean
theorem mem_setImageMultistep {lts : LTS State Label} :
  s' ∈ lts.setImageMultistep S μs ↔ ∃ s ∈ S, lts.MTr s μs s'
```

`Cslib.LTS.mTr_setImage` (theorem, [line 74](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L74))

```lean
theorem mTr_setImage {lts : LTS State Label} (hs : s ∈ S) (htr : lts.MTr s μs s') :
  s' ∈ lts.setImageMultistep S μs
```

`Cslib.LTS.setImage_empty` (theorem, [line 79](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L79))

> The image of the empty set is always the empty set.

```lean
theorem setImage_empty (lts : LTS State Label) : lts.setImage ∅ μ = ∅
```

`Cslib.LTS.setImageMultistep_setImage_head` (lemma, [line 82](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L82))

```lean
lemma setImageMultistep_setImage_head (lts : LTS State Label) :
  lts.setImageMultistep S (μ :: μs) = lts.setImageMultistep (lts.setImage S μ ) μs
```

`Cslib.LTS.setImageMultistep_foldl_setImage` (theorem, [line 87](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L87))

> Characterisation of `setImageMultistep` as `List.foldl` on `setImage`.

```lean
theorem setImageMultistep_foldl_setImage (lts : LTS State Label) :
  lts.setImageMultistep = List.foldl lts.setImage
```

`Cslib.LTS.mem_foldl_setImage` (theorem, [line 94](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L94))

> Characterisation of membership in `List.foldl lts.setImage` with `MTr`.

```lean
theorem mem_foldl_setImage (lts : LTS State Label) :
  s' ∈ List.foldl lts.setImage S μs ↔ ∃ s ∈ S, lts.MTr s μs s'
```

`Cslib.LTS.setImage_singleton` (theorem, [line 101](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L101))

> The image of a singleton is the image of its element.

```lean
theorem setImage_singleton (s : State) (μ : Label) : lts.setImage {s} μ = lts.image s μ
```

`Cslib.LTS.setImage_union` (theorem, [line 107](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L107))

> Images of sets distribute over binary unions.

```lean
theorem setImage_union (S T : Set State) (μ : Label) :
    lts.setImage (S ∪ T) μ = lts.setImage S μ ∪ lts.setImage T μ
```

`Cslib.LTS.setImage_iUnion` (theorem, [line 114](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L114))

> Images of sets distribute over indexed unions.

```lean
theorem setImage_iUnion {ι : Sort*} (S : ι → Set State) (μ : Label) :
    lts.setImage (⋃ i, S i) μ = ⋃ i, lts.setImage (S i) μ
```

`Cslib.LTS.setImage_mono` (theorem, [line 122](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L122))

> Taking the image of a set is monotone.

```lean
theorem setImage_mono {S T : Set State} (h : S ⊆ T) (μ : Label) :
    lts.setImage S μ ⊆ lts.setImage T μ
```

`Cslib.LTS.setImageMultistep_nil` (theorem, [line 130](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L130))

> The multistep image of a set along the empty list is the set itself.

```lean
theorem setImageMultistep_nil (S : Set State) : lts.setImageMultistep S [] = S
```

`Cslib.LTS.setImageMultistep_empty` (theorem, [line 136](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L136))

> The multistep image of the empty set is empty.

```lean
theorem setImageMultistep_empty (μs : List Label) : lts.setImageMultistep ∅ μs = ∅
```

`Cslib.LTS.setImageMultistep_singleton` (theorem, [line 142](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L142))

> The multistep image of a singleton is the multistep image of its element.

```lean
theorem setImageMultistep_singleton (s : State) (μs : List Label) :
    lts.setImageMultistep {s} μs = lts.imageMultistep s μs
```

`Cslib.LTS.setImageMultistep_union` (theorem, [line 149](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L149))

> Multistep images of sets distribute over binary unions.

```lean
theorem setImageMultistep_union (S T : Set State) (μs : List Label) :
    lts.setImageMultistep (S ∪ T) μs =
      lts.setImageMultistep S μs ∪ lts.setImageMultistep T μs
```

`Cslib.LTS.setImageMultistep_iUnion` (theorem, [line 157](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L157))

> Multistep images of sets distribute over indexed unions.

```lean
theorem setImageMultistep_iUnion {ι : Sort*} (S : ι → Set State) (μs : List Label) :
    lts.setImageMultistep (⋃ i, S i) μs = ⋃ i, lts.setImageMultistep (S i) μs
```

`Cslib.LTS.setImageMultistep_mono` (theorem, [line 165](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L165))

> Taking the multistep image of a set is monotone.

```lean
theorem setImageMultistep_mono {S T : Set State} (h : S ⊆ T) (μs : List Label) :
    lts.setImageMultistep S μs ⊆ lts.setImageMultistep T μs
```

`Cslib.LTS.setImageMultistep_append` (theorem, [line 174](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L174))

> The multistep image along `μs₁ ++ μs₂` is the multistep image along `μs₂` of the multistep
> image along `μs₁`.

```lean
theorem setImageMultistep_append (S : Set State) (μs₁ μs₂ : List Label) :
    lts.setImageMultistep S (μs₁ ++ μs₂) =
      lts.setImageMultistep (lts.setImageMultistep S μs₁) μs₂
```

> ## The subset construction

`Cslib.LTS.toSubsetLTS` (definition, [line 182](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L182))

> The subset construction: a set of states moves along `μ` to its `μ`-image.

```lean
def toSubsetLTS : LTS (Set State) Label
```

`Cslib.LTS.toSubsetLTS_tr` (theorem, [line 186](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L186))

```lean
theorem toSubsetLTS_tr {lts : LTS State Label} {S S' : Set State} {μ : Label} :
    lts.toSubsetLTS.Tr S μ S' ↔ lts.setImage S μ = S'
```

`Cslib.LTS.toSubsetLTS.instFunctional` (instance, [line 190](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L190))

> The subset construction is functional.

```lean
instance toSubsetLTS.instFunctional : lts.toSubsetLTS.Functional
```

`Cslib.LTS.toSubsetLTS_mTr` (theorem, [line 195](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean#L195))

> The multistep transitions of the subset construction compute multistep images.

```lean
theorem toSubsetLTS_mTr {lts : LTS State Label} {S S' : Set State} {μs : List Label} :
    lts.toSubsetLTS.MTr S μs S' ↔ lts.setImageMultistep S μs = S'
```

## Depends on

- [Labelled Transition System (LTS)](basic.md)

## Sources

- [Cslib/Foundations/Semantics/LTS/SetImage.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/SetImage.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.LTS.SetImage.json)
