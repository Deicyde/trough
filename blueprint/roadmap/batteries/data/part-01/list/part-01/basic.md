---
catalog: module
lean: List.max!, List.min!, List.bagInter, List.diff, List.next?, List.after, List.after_nil, List.after_cons, List.after_eq_tail_dropWhile, List.replaceF, List.replaceFTR, List.replaceF_eq_replaceFTR, List.union, List.inter, List.splitAtD, List.modifyLast, List.headD_eq_head?, List.takeD, List.takeD_zero, List.takeD_succ, List.takeD_nil, List.splitAtD_eq, List.takeDTR, List.takeDTR_go_eq, List.takeD_eq_takeDTR, List.scanAuxM, List.foldlIdx, List.foldrIdx, List.foldrIdxTR, List.foldrIdx_eq_foldrIdxTR, List.findIdxs, List.findIdxsValues, List.findIdxNth, List.idxsOf, List.idxOfNth, List.countPBefore, List.countBefore, List.lookmap, List.inits, List.initsTR, List.inits_eq_initsTR, List.tails, List.tailsTR, List.tails_eq_tailsTR, List.sublists', List.sublists, List.sublistsFast, List.sublists_eq_sublistsFast, List.Forall₂, List.forall₂_cons, List.all₂, List.all₂_eq_true, List.transpose, List.sections, List.sectionsTR, List.sections_eq_nil_of_isEmpty, List.sections_eq_sectionsTR, List.extractP, List.revzip, List.product, List.productTR, List.product_eq_productTR, List.sigma, List.sigmaTR, List.sigma_eq_sigmaTR, List.ofFnNthVal, List.ofFnNthVal_eq_getElem?_ofFn, List.Disjoint, List.takeWhile₂, List.takeWhile₂TR, List.takeWhile₂_eq_takeWhile₂TR, List.pwFilter, List.IsChain, List.isChain_cons_cons, List.eraseDup, List.rotate, List.rotate', List.mapDiagM, List.mapDiagM_nil, List.mapDiagM_cons, List.forDiagM, List.forDiagM_eq_mapDiagM, List.getRest, List.getRest_eq_some_iff, List.dropSlice, List.dropSliceTR, List.dropSlice_zero₂, List.dropSlice_eq_dropSliceTR, List.zipWithLeft', List.zipWithLeft'TR, List.zipWithLeft'_eq_zipWithLeft'TR, List.zipWithRight', List.zipLeft', List.zipRight', List.zipWithLeft, List.zipWithLeftTR, List.zipWithLeft_eq_zipWithLeftTR, List.zipWithRight, List.zipLeft, List.zipRight, List.allSome, List.takeList, List.takeListTR, List.takeList_eq_takeListTR, List.toChunksAux, List.toChunks, List.zipWith₃, List.zipWith₄, List.zipWith₅, List.mapWithPrefixSuffixAux, List.mapWithPrefixSuffix, List.mapWithComplement, List.traverse, List.Subperm, List.isSubperm, List.insertP, List.dropPrefix?, List.getRest_eq_dropPrefix?, List.dropSuffix?, List.dropInfix?, List.partialSums, List.partialProds, List.swapAt, List.swapAtTR, List.swapAt_eq_swapAtTR, List.swap, List.swapTR, List.swap_eq_swapTR
statement: formalized
proof: formalized
---

# Definitions on `List`

`Batteries.Data.List.Basic`, in [Batteries/Data/List/Basic.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean), by Leonardo de Moura.

> ## New definitions

`List.max!` (definition, [line 21](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L21))

> Get the maximum element of a list.
> If the given list is empty, returns `(default : α)` and produces a panic error message.

```lean
def max! {α} [Inhabited α] [Max α] (xs : List α) : α
```

`List.min!` (definition, [line 28](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L28))

> Get the minimum element of a list.
> If the given list is empty, returns `(default : α)` and produces a panic error message.

```lean
def min! {α} [Inhabited α] [Min α] (xs : List α) : α
```

`List.bagInter` (definition, [line 38](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L38))

> Computes the "bag intersection" of `l₁` and `l₂`, that is,
> the collection of elements of `l₁` which are also in `l₂`. As each element
> is identified, it is removed from `l₂`, so elements are counted with multiplicity.

```lean
protected def bagInter {α} [BEq α] : List α → List α → List α
```

`List.diff` (definition, [line 44](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L44))

> Computes the difference of `l₁` and `l₂`, by removing each element in `l₂` from `l₁`.

```lean
protected def diff {α} [BEq α] : List α → List α → List α
```

`List.next?` (definition, [line 51](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L51))

> Get the head and tail of a list, if it is nonempty.

```lean
def next? : List α → Option (α × List α)
```

`List.after` (definition, [line 63](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L63))

> `after p xs` is the suffix of `xs` after the first element that satisfies
> `p`, not including that element.
> ```lean
> example : [0, 1, 2, 3].after (· == 1) = [2, 3] := rfl
> example : [0, 1, 2, 3].dropWhile (· != 1) = [1, 2, 3] := rfl
> ```

```lean
def after (p : α → Bool) : List α → List α
```

`List.after_nil` (theorem, [line 67](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L67))

```lean
theorem after_nil (p : α → Bool) : after p [] = []
```

`List.after_cons` (theorem, [line 69](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L69))

```lean
theorem after_cons (p : α → Bool) (x : α) (xs : List α) :
    after p (x :: xs) = if p x then xs else after p xs
```

`List.after_eq_tail_dropWhile` (theorem, [line 73](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L73))

```lean
theorem after_eq_tail_dropWhile (p : α → Bool) (l : List α) :
    after p l = (l.dropWhile (!p ·)).tail
```

`List.replaceF` (definition, [line 80](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L80))

> Replaces the first element of the list for which `f` returns `some` with the returned value.

```lean
def replaceF (f : α → Option α) : List α → List α
```

`List.replaceFTR` (definition, [line 87](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L87))

> Tail-recursive version of `replaceF`.

```lean
def replaceFTR (f : α → Option α) (l : List α) : List α
```

`List.replaceF_eq_replaceFTR` (theorem, [line 95](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L95))

```lean
theorem replaceF_eq_replaceFTR : @replaceF = @replaceFTR
```

`List.union` (definition, [line 109](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L109))

> Constructs the union of two lists, by inserting the elements of `l₁` in reverse order to `l₂`.
> As a result, `l₂` will always be a suffix, but only the last occurrence of each element in `l₁`
> will be retained (but order will otherwise be preserved).

```lean
protected def union [BEq α] (l₁ l₂ : List α) : List α
```

`List.inter` (definition, [line 117](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L117))

> Constructs the intersection of two lists, by filtering the elements of `l₁` that are in `l₂`.
> Unlike `bagInter` this does not preserve multiplicity: `[1, 1].inter [1]` is `[1, 1]`.

```lean
protected def inter [BEq α] (l₁ l₂ : List α) : List α
```

`List.splitAtD` (definition, [line 129](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L129))

> Split a list at an index. Ensures the left list always has the specified length
> by right padding with the provided default element.
> ```
> splitAtD 2 [a, b, c] x = ([a, b], [c])
> splitAtD 4 [a, b, c] x = ([a, b, c, x], [])
> ```

```lean
def splitAtD (n : Nat) (l : List α) (dflt : α) : List α × List α
```

`List.modifyLast` (definition, [line 138](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L138))

> Apply `f` to the last element of `l`, if it exists.

```lean
def modifyLast (f : α → α) (l : List α) : List α
```

`List.headD_eq_head?` (theorem, [line 145](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L145))

```lean
theorem headD_eq_head? (l) (a : α) : headD l a = (head? l).getD a
```

`List.takeD` (definition, [line 151](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L151))

> Take `n` elements from a list `l`. If `l` has less than `n` elements, append `n - length l`
> elements `x`.

```lean
def takeD : Nat → List α → α → List α
```

`List.takeD_zero` (theorem, [line 155](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L155))

```lean
theorem takeD_zero (l) (a : α) : takeD 0 l a = []
```

`List.takeD_succ` (theorem, [line 156](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L156))

```lean
theorem takeD_succ (l) (a : α) :
    takeD (n+1) l a = l.head?.getD a :: takeD n l.tail a
```

`List.takeD_nil` (theorem, [line 159](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L159))

```lean
theorem takeD_nil (n) (a : α) : takeD n [] a = replicate n a
```

`List.splitAtD_eq` (theorem, [line 162](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L162))

```lean
theorem splitAtD_eq (n : Nat) (l : List α) (dflt : α) :
    splitAtD n l dflt = (takeD n l dflt, l.drop n)
```

`List.takeDTR` (definition, [line 173](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L173))

> Tail-recursive version of `takeD`.

```lean
def takeDTR (n : Nat) (l : List α) (dflt : α) : List α
```

`List.takeDTR_go_eq` (theorem, [line 180](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L180))

```lean
theorem takeDTR_go_eq : ∀ n l, takeDTR.go dflt n l acc = acc.toList ++ takeD n l dflt
```

`List.takeD_eq_takeDTR` (theorem, [line 185](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L185))

```lean
theorem takeD_eq_takeDTR : @takeD = @takeDTR
```

`List.scanAuxM` (definition, [line 191](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L191))

> Tail-recursive helper function for `scanlM` and `scanrM`

```lean
def scanAuxM [Monad m] (f : β → α → m β) (init : β) (l : List α) : m (List β)
```

`List.foldlIdx` (definition, [line 205](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L205))

> Fold a list from left to right as with `foldl`, but the combining function
> also receives each element's index added to an optional parameter `start`
> (i.e. the numbers that `f` takes as its first argument will be greater than or equal to `start` and
> less than `start + l.length`).

```lean
def foldlIdx (f : Nat → α → β → α) (init : α) :
    List β → (start : Nat := 0) → α
```

`List.foldrIdx` (definition, [line 216](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L216))

> Fold a list from right to left as with `foldr`, but the combining function
> also receives each element's index added to an optional parameter `start`
> (i.e. the numbers that `f` takes as its first argument will be greater than or equal to `start` and
> less than `start + l.length`).

```lean
def foldrIdx {α : Type u} {β : Type v} (f : Nat → α → β → β) (init : β) :
    (l : List α) → (start : Nat := 0) → β
```

`List.foldrIdxTR` (definition, [line 222](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L222))

> A tail-recursive version of `foldrIdx`.

```lean
def foldrIdxTR (f : Nat → α → β → β) (init : β) (l : List α) (start : Nat := 0) : β
```

`List.foldrIdx_eq_foldrIdxTR` (theorem, [line 225](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L225))

```lean
theorem foldrIdx_eq_foldrIdxTR : @foldrIdx = @foldrIdxTR
```

`List.findIdxs` (definition, [line 234](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L234))

> `findIdxs p l s` is the list of indexes of elements of `l` that satisfy `p`, added to an
> optional parameter `s` (so that the members of `findIdxs p l s` will be greater than or
> equal to `s` and less than `l.length + s`).

```lean
def findIdxs (p : α → Bool) (l : List α) (start : Nat := 0) : List Nat
```

`List.findIdxsValues` (definition, [line 243](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L243))

> Returns the elements of `l` that satisfy `p` together with their indexes in
> `l` added to an optional parameter `start`. The returned list is ordered by index.
> We have `l.findIdxsValues p s = (l.findIdxs p s).zip (l.filter p)`.

```lean
def findIdxsValues (p : α → Bool) (l : List α) (start : Nat := 0) : List (Nat × α)
```

`List.findIdxNth` (definition, [line 252](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L252))

> `findIdxNth p xs n` returns the index of the `n`th element for which `p` returns `true`.
> For example:
> ```
> findIdxNth (· < 3) [5, 1, 3, 2, 4, 0, 1, 4] 2 = 5
> ```

```lean
def findIdxNth (p : α → Bool) (xs : List α) (n : Nat) : Nat
```

`List.idxsOf` (definition, [line 267](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L267))

> `idxsOf a l s` is the list of all indexes of `a` in `l`,  added to an
> optional parameter `s`. For example:
> ```
> idxsOf b [a, b, a, a] = [1]
> idxsOf a [a, b, a, a] 5 = [5, 7, 8]
> ```

```lean
def idxsOf [BEq α] (a : α) (xs : List α) (start : Nat := 0) : List Nat
```

`List.idxOfNth` (definition, [line 277](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L277))

> `idxOfNth a xs n` returns the index of the `n`th instance of `a` in `xs`, counting from `0`.
>
> For example:
> ```
> idxOfNth 1 [5, 1, 3, 2, 4, 0, 1, 4] 1 = 6
> ```

```lean
def idxOfNth [BEq α] (a : α) (xs : List α) (n : Nat) : Nat
```

`List.countPBefore` (definition, [line 288](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L288))

> `countPBefore p xs i hip` counts the number of `x` in `xs` before the `i`th index for
> which `p x = true`.
>
> For example:
> ```
> countPBefore (· < 3) [5, 1, 3, 2, 4, 0, 1, 4] 5 = 2
> ```

```lean
def countPBefore (p : α → Bool) (xs : List α) (i : Nat) : Nat
```

`List.countBefore` (definition, [line 303](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L303))

> `countBefore a xs n` counts the number of `x` in `xs` before the
> `i`th index for which `x == a` is true.
>
> For example:
> ```
> countBefore 1 [5, 1, 3, 2, 4, 0, 1, 4] 6 = 1
> ```

```lean
def countBefore [BEq α] (a : α) : List α → Nat → Nat
```

`List.lookmap` (definition, [line 311](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L311))

> `lookmap` is a combination of `lookup` and `filterMap`.
> `lookmap f l` will apply `f : α → Option α` to each element of the list,
> replacing `a → b` at the first value `a` in the list such that `f a = some b`.

```lean
def lookmap (f : α → Option α) (l : List α) : List α
```

`List.inits` (definition, [line 325](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L325))

> `inits l` is the list of initial segments of `l`.
> ```
> inits [1, 2, 3] = [[], [1], [1, 2], [1, 2, 3]]
> ```

```lean
def inits : List α → List (List α)
```

`List.initsTR` (definition, [line 330](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L330))

> Tail-recursive version of `inits`.

```lean
def initsTR (l : List α) : List (List α)
```

`List.inits_eq_initsTR` (theorem, [line 333](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L333))

```lean
theorem inits_eq_initsTR : @inits = @initsTR
```

`List.tails` (definition, [line 342](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L342))

> `tails l` is the list of terminal segments of `l`.
> ```
> tails [1, 2, 3] = [[1, 2, 3], [2, 3], [3], []]
> ```

```lean
def tails : List α → List (List α)
```

`List.tailsTR` (definition, [line 347](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L347))

> Tail-recursive version of `tails`.

```lean
def tailsTR (l : List α) : List (List α)
```

`List.tails_eq_tailsTR` (theorem, [line 354](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L354))

```lean
theorem tails_eq_tailsTR : @tails = @tailsTR
```

`List.sublists'` (definition, [line 369](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L369))

> `sublists' l` is the list of all (non-contiguous) sublists of `l`.
> It differs from `sublists` only in the order of appearance of the sublists;
> `sublists'` uses the first element of the list as the MSB,
> `sublists` uses the first element of the list as the LSB.
> ```
> sublists' [1, 2, 3] = [[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
> ```

```lean
def sublists' (l : List α) : List (List α)
```

`List.sublists` (definition, [line 380](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L380))

> `sublists l` is the list of all (non-contiguous) sublists of `l`; cf. `sublists'`
> for a different ordering.
> ```
> sublists [1, 2, 3] = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
> ```

```lean
def sublists (l : List α) : List (List α)
```

`List.sublistsFast` (definition, [line 384](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L384))

> A version of `List.sublists` that has faster runtime performance but worse kernel performance

```lean
def sublistsFast (l : List α) : List (List α)
```

`List.sublists_eq_sublistsFast` (theorem, [line 389](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L389))

```lean
theorem sublists_eq_sublistsFast : @sublists = @sublistsFast
```

`List.Forall₂` (inductive type, [line 403](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L403))

> `Forall₂ R l₁ l₂` means that `l₁` and `l₂` have the same length,
> and whenever `a` is the nth element of `l₁`, and `b` is the nth element of `l₂`,
> then `R a b` is satisfied.

```lean
inductive Forall₂ (R : α → β → Prop) : List α → List β → Prop
  /-- Two nil lists are `Forall₂`-related -/
  | nil : Forall₂ R [] []
  /-- Two cons lists are related by `Forall₂ R`
  if the heads are related by `R` and the tails are related by `Forall₂ R` -/
  | cons {a b l₁ l₂} : R a b → Forall₂ R l₁ l₂ → Forall₂ R (a :: l₁) (b :: l₂)
```

`List.forall₂_cons` (theorem, [line 412](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L412))

```lean
theorem forall₂_cons {R : α → β → Prop} {a b l₁ l₂} :
    Forall₂ R (a :: l₁) (b :: l₂) ↔ R a b ∧ Forall₂ R l₁ l₂
```

`List.all₂` (definition, [line 420](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L420))

> Check for all elements `a`, `b`, where `a` and `b` are the nth element of the first and second
> List respectively, that `r a b = true`.

```lean
def all₂ (r : α → β → Bool) : List α → List β → Bool
```

`List.all₂_eq_true` (theorem, [line 428](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L428))

```lean
theorem all₂_eq_true {r : α → β → Bool} :
    ∀ l₁ l₂, all₂ r l₁ l₂ ↔ Forall₂ (r · ·) l₁ l₂
```

`List.transpose` (definition, [line 449](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L449))

> Transpose of a list of lists, treated as a matrix.
> ```
> transpose [[1, 2], [3, 4], [5, 6]] = [[1, 3, 5], [2, 4, 6]]
> ```

```lean
def transpose (l : List (List α)) : List (List α)
```

`List.sections` (definition, [line 476](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L476))

> List of all sections through a list of lists. A section
> of `[L₁, L₂, ..., Lₙ]` is a list whose first element comes from
> `L₁`, whose second element comes from `L₂`, and so on.

```lean
def sections : List (List α) → List (List α)
```

`List.sectionsTR` (definition, [line 481](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L481))

> Optimized version of `sections`.

```lean
def sectionsTR (L : List (List α)) : List (List α)
```

`List.sections_eq_nil_of_isEmpty` (theorem, [line 491](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L491))

```lean
theorem sections_eq_nil_of_isEmpty : ∀ {L}, L.any isEmpty → @sections α L = []
```

`List.sections_eq_sectionsTR` (theorem, [line 498](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L498))

```lean
theorem sections_eq_sectionsTR : @sections = @sectionsTR
```

`List.extractP` (definition, [line 509](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L509))

> `extractP p l` returns a pair of an element `a` of `l` satisfying the predicate
> `p`, and `l`, with `a` removed. If there is no such element `a` it returns `(none, l)`.

```lean
def extractP (p : α → Bool) (l : List α) : Option α × List α
```

`List.revzip` (definition, [line 524](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L524))

> `revzip l` returns a list of pairs of the elements of `l` paired
> with the elements of `l` in reverse order.
> ```
> revzip [1, 2, 3, 4, 5] = [(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)]
> ```

```lean
def revzip (l : List α) : List (α × α)
```

`List.product` (definition, [line 533](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L533))

> `product l₁ l₂` is the list of pairs `(a, b)` where `a ∈ l₁` and `b ∈ l₂`.
> ```
> product [1, 2] [5, 6] = [(1, 5), (1, 6), (2, 5), (2, 6)]
> ```

```lean
def product (l₁ : List α) (l₂ : List β) : List (α × β)
```

`List.productTR` (definition, [line 536](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L536))

> Optimized version of `product`.

```lean
def productTR (l₁ : List α) (l₂ : List β) : List (α × β)
```

`List.product_eq_productTR` (theorem, [line 539](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L539))

```lean
theorem product_eq_productTR : @product = @productTR
```

`List.sigma` (definition, [line 549](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L549))

> `sigma l₁ l₂` is the list of dependent pairs `(a, b)` where `a ∈ l₁` and `b ∈ l₂ a`.
> ```
> sigma [1, 2] (λ_, [(5 : Nat), 6]) = [(1, 5), (1, 6), (2, 5), (2, 6)]
> ```

```lean
protected def sigma {σ : α → Type _} (l₁ : List α) (l₂ : ∀ a, List (σ a)) : List (Σ a, σ a)
```

`List.sigmaTR` (definition, [line 553](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L553))

> Optimized version of `sigma`.

```lean
def sigmaTR {σ : α → Type _} (l₁ : List α) (l₂ : ∀ a, List (σ a)) : List (Σ a, σ a)
```

`List.sigma_eq_sigmaTR` (theorem, [line 556](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L556))

```lean
theorem sigma_eq_sigmaTR : @List.sigma = @sigmaTR
```

`List.ofFnNthVal` (definition, [line 562](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L562))

> `ofFnNthVal f i` returns `some (f i)` if `i < n` and `none` otherwise.

```lean
def ofFnNthVal {n} (f : Fin n → α) (i : Nat) : Option α
```

`List.ofFnNthVal_eq_getElem?_ofFn` (theorem, [line 565](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L565))

```lean
theorem ofFnNthVal_eq_getElem?_ofFn {n} (f : Fin n → α) (i : Nat) :
    ofFnNthVal f i = (ofFn f)[i]?
```

`List.Disjoint` (definition, [line 570](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L570))

> `Disjoint l₁ l₂` means that `l₁` and `l₂` have no elements in common.

```lean
def Disjoint (l₁ l₂ : List α) : Prop
```

`List.takeWhile₂` (definition, [line 579](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L579))

> Returns the longest initial prefix of two lists such that they are pairwise related by `R`.
> ```
> takeWhile₂ (· < ·) [1, 2, 4, 5] [5, 4, 3, 6] = ([1, 2], [5, 4])
> ```

```lean
def takeWhile₂ (R : α → β → Bool) : List α → List β → List α × List β
```

`List.takeWhile₂TR` (definition, [line 587](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L587))

> Tail-recursive version of `takeWhile₂`.

```lean
def takeWhile₂TR (R : α → β → Bool) (as : List α) (bs : List β) : List α × List β
```

`List.takeWhile₂_eq_takeWhile₂TR` (theorem, [line 598](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L598))

```lean
theorem takeWhile₂_eq_takeWhile₂TR : @takeWhile₂ = @takeWhile₂TR
```

`List.pwFilter` (definition, [line 614](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L614))

> `pwFilter R l` is a maximal sublist of `l` which is `Pairwise R`.
> `pwFilter (·≠·)` is the erase duplicates function (cf. `eraseDups`), and `pwFilter (·<·)` finds
> a maximal increasing subsequence in `l`. For example,
> ```
> pwFilter (·<·) [0, 1, 5, 2, 6, 3, 4] = [0, 1, 2, 3, 4]
> ```

```lean
def pwFilter (R : α → α → Prop) [DecidableRel R] (l : List α) : List α
```

`List.IsChain` (inductive type, [line 623](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L623))

> `IsChain R l` means that `R` holds between adjacent elements of `l`. Example:
> ```
> IsChain R [a, b, c, d] ↔ R a b ∧ R b c ∧ R c d
> ```

```lean
inductive IsChain (R : α → α → Prop) : List α → Prop where
  /-- A list of length 0 is a chain. -/
  | nil : IsChain R []
  /-- A list of length 1 is a chain. -/
  | singleton (a : α) : IsChain R [a]
  /-- If `a` relates to `b` and `b::l` is a chain, then `a :: b :: l` is also a chain. -/
  | cons_cons (hr : R a b) (h : IsChain R (b :: l)) : IsChain R (a :: b :: l)
```

`List.isChain_cons_cons` (theorem, [line 634](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L634))

```lean
theorem isChain_cons_cons : IsChain R (a :: b :: l) ↔ R a b ∧ IsChain R (b :: l)
```

`List.eraseDup` (abbreviation, [line 647](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L647))

> *Deprecated:* Use `reverse ∘ eraseDups ∘ reverse` or just `eraseDups` instead.

```lean
abbrev eraseDup [BEq α] : List α → List α
```

`List.rotate` (definition, [line 655](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L655))

> `rotate l n` rotates the elements of `l` to the left by `n`
> ```
> rotate [0, 1, 2, 3, 4, 5] 2 = [2, 3, 4, 5, 0, 1]
> ```

```lean
def rotate (l : List α) (n : Nat) : List α
```

`List.rotate'` (definition, [line 660](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L660))

> `rotate'` is the same as `rotate`, but slower. Used for proofs about `rotate`

```lean
def rotate' : List α → Nat → List α
```

`List.mapDiagM` (definition, [line 674](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L674))

> `mapDiagM f l` calls `f` on all elements in the upper triangular part of `l × l`.
> That is, for each `e ∈ l`, it will run `f e e` and then `f e e'`
> for each `e'` that appears after `e` in `l`.
> ```
> mapDiagM f [1, 2, 3] =
>   return [← f 1 1, ← f 1 2, ← f 1 3, ← f 2 2, ← f 2 3, ← f 3 3]
> ```

```lean
def mapDiagM [Monad m] (f : α → α → m β) (l : List α) : m (List β)
```

`List.mapDiagM_nil` (theorem, [line 695](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L695))

```lean
theorem mapDiagM_nil [Monad m] (f : α → α → m β) : mapDiagM f [] = pure []
```

`List.mapDiagM_cons` (theorem, [line 698](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L698))

```lean
theorem mapDiagM_cons [Monad m] [LawfulMonad m] (f : α → α → m β) (x : α) (xs : List α) :
    mapDiagM f (x :: xs) =
      (do return (← f x x) :: (← xs.mapM (f x)) ++ (← mapDiagM f xs))
```

`List.forDiagM` (definition, [line 712](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L712))

> `forDiagM f l` calls `f` on all elements in the upper triangular part of `l × l`.
> That is, for each `e ∈ l`, it will run `f e e` and then `f e e'`
> for each `e'` that appears after `e` in `l`.
> ```
> forDiagM f [1, 2, 3] = do f 1 1; f 1 2; f 1 3; f 2 2; f 2 3; f 3 3
> ```

```lean
def forDiagM [Monad m] (f : α → α → m PUnit) : List α → m PUnit
```

`List.forDiagM_eq_mapDiagM` (theorem, [line 716](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L716))

```lean
theorem forDiagM_eq_mapDiagM [Monad m] [LawfulMonad m] (f : α → α → m PUnit) (l : List α) :
    forDiagM f l = (fun _ => ⟨⟩) <$> mapDiagM f l
```

`List.getRest` (definition, [line 727](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L727))

> `getRest l l₁` returns `some l₂` if `l = l₁ ++ l₂`.
> If `l₁` is not a prefix of `l`, returns `none`

```lean
def getRest [DecidableEq α] : List α → List α → Option (List α)
```

`List.getRest_eq_some_iff` (theorem, [line 732](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L732))

```lean
theorem getRest_eq_some_iff [DecidableEq α] {l l₁ l₂ : List α} :
    getRest l l₁ = some l₂ ↔ l = l₁ ++ l₂
```

`List.dropSlice` (definition, [line 737](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L737))

> `List.dropSlice n m xs` removes a slice of length `m` at index `n` in list `xs`.

```lean
def dropSlice : Nat → Nat → List α → List α
```

`List.dropSliceTR` (definition, [line 743](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L743))

> Optimized version of `dropSlice`.

```lean
def dropSliceTR (n m : Nat) (l : List α) : List α
```

`List.dropSlice_zero₂` (theorem, [line 755](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L755))

```lean
theorem dropSlice_zero₂ : ∀ n l, @dropSlice α n 0 l = l
```

`List.dropSlice_eq_dropSliceTR` (theorem, [line 759](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L759))

```lean
theorem dropSlice_eq_dropSliceTR : @dropSlice = @dropSliceTR
```

`List.zipWithLeft'` (definition, [line 780](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L780))

> Left-biased version of `List.zipWith`. `zipWithLeft' f as bs` applies `f` to each
> pair of elements `aᵢ ∈ as` and `bᵢ ∈ bs`. If `bs` is shorter than `as`, `f` is
> applied to `none` for the remaining `aᵢ`. Returns the results of the `f`
> applications and the remaining `bs`.
> ```
> zipWithLeft' prod.mk [1, 2] ['a'] = ([(1, some 'a'), (2, none)], [])
> zipWithLeft' prod.mk [1] ['a', 'b'] = ([(1, some 'a')], ['b'])
> ```

```lean
def zipWithLeft' (f : α → Option β → γ) : List α → List β → List γ × List β
```

`List.zipWithLeft'TR` (definition, [line 786](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L786))

> Tail-recursive version of `zipWithLeft'`.

```lean
def zipWithLeft'TR (f : α → Option β → γ)
    (as : List α) (bs : List β) : List γ × List β
```

`List.zipWithLeft'_eq_zipWithLeft'TR` (theorem, [line 794](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L794))

```lean
theorem zipWithLeft'_eq_zipWithLeft'TR : @zipWithLeft' = @zipWithLeft'TR
```

`List.zipWithRight'` (definition, [line 814](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L814))

> Right-biased version of `List.zipWith`. `zipWithRight' f as bs` applies `f` to each
> pair of elements `aᵢ ∈ as` and `bᵢ ∈ bs`. If `as` is shorter than `bs`, `f` is
> applied to `none` for the remaining `bᵢ`. Returns the results of the `f`
> applications and the remaining `as`.
> ```
> zipWithRight' prod.mk [1] ['a', 'b'] = ([(some 1, 'a'), (none, 'b')], [])
> zipWithRight' prod.mk [1, 2] ['a'] = ([(some 1, 'a')], [2])
> ```

```lean
def zipWithRight' (f : Option α → β → γ) (as : List α) (bs : List β) : List γ × List α
```

`List.zipLeft'` (definition, [line 828](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L828))

> Left-biased version of `List.zip`. `zipLeft' as bs` returns the list of
> pairs `(aᵢ, bᵢ)` for `aᵢ ∈ as` and `bᵢ ∈ bs`. If `bs` is shorter than `as`, the
> remaining `aᵢ` are paired with `none`. Also returns the remaining `bs`.
> ```
> zipLeft' [1, 2] ['a'] = ([(1, some 'a'), (2, none)], [])
> zipLeft' [1] ['a', 'b'] = ([(1, some 'a')], ['b'])
> zipLeft' = zipWithLeft' prod.mk
> ```

```lean
def zipLeft' : List α → List β → List (α × Option β) × List β
```

`List.zipRight'` (definition, [line 841](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L841))

> Right-biased version of `List.zip`. `zipRight' as bs` returns the list of
> pairs `(aᵢ, bᵢ)` for `aᵢ ∈ as` and `bᵢ ∈ bs`. If `as` is shorter than `bs`, the
> remaining `bᵢ` are paired with `none`. Also returns the remaining `as`.
> ```
> zipRight' [1] ['a', 'b'] = ([(some 1, 'a'), (none, 'b')], [])
> zipRight' [1, 2] ['a'] = ([(some 1, 'a')], [2])
> zipRight' = zipWithRight' prod.mk
> ```

```lean
def zipRight' : List α → List β → List (Option α × β) × List α
```

`List.zipWithLeft` (definition, [line 853](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L853))

> Left-biased version of `List.zipWith`. `zipWithLeft f as bs` applies `f` to each pair
> `aᵢ ∈ as` and `bᵢ ‌∈ bs`. If `bs` is shorter than `as`, `f` is applied to `none`
> for the remaining `aᵢ`.
> ```
> zipWithLeft prod.mk [1, 2] ['a'] = [(1, some 'a'), (2, none)]
> zipWithLeft prod.mk [1] ['a', 'b'] = [(1, some 'a')]
> zipWithLeft f as bs = (zipWithLeft' f as bs).fst
> ```

```lean
def zipWithLeft (f : α → Option β → γ) : List α → List β → List γ
```

`List.zipWithLeftTR` (definition, [line 859](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L859))

> Tail-recursive version of `zipWithLeft`.

```lean
def zipWithLeftTR (f : α → Option β → γ)
    (as : List α) (bs : List β) : List γ
```

`List.zipWithLeft_eq_zipWithLeftTR` (theorem, [line 867](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L867))

```lean
theorem zipWithLeft_eq_zipWithLeftTR : @zipWithLeft = @zipWithLeftTR
```

`List.zipWithRight` (definition, [line 885](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L885))

> Right-biased version of `List.zipWith`. `zipWithRight f as bs` applies `f` to each
> pair `aᵢ ∈ as` and `bᵢ ‌∈ bs`. If `as` is shorter than `bs`, `f` is applied to
> `none` for the remaining `bᵢ`.
> ```
> zipWithRight prod.mk [1, 2] ['a'] = [(some 1, 'a')]
> zipWithRight prod.mk [1] ['a', 'b'] = [(some 1, 'a'), (none, 'b')]
> zipWithRight f as bs = (zipWithRight' f as bs).fst
> ```

```lean
def zipWithRight (f : Option α → β → γ) (as : List α) (bs : List β) : List γ
```

`List.zipLeft` (definition, [line 898](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L898))

> Left-biased version of `List.zip`. `zipLeft as bs` returns the list of pairs
> `(aᵢ, bᵢ)` for `aᵢ ∈ as` and `bᵢ ∈ bs`. If `bs` is shorter than `as`, the
> remaining `aᵢ` are paired with `none`.
> ```
> zipLeft [1, 2] ['a'] = [(1, some 'a'), (2, none)]
> zipLeft [1] ['a', 'b'] = [(1, some 'a')]
> zipLeft = zipWithLeft prod.mk
> ```

```lean
def zipLeft : List α → List β → List (α × Option β)
```

`List.zipRight` (definition, [line 910](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L910))

> Right-biased version of `List.zip`. `zipRight as bs` returns the list of pairs
> `(aᵢ, bᵢ)` for `aᵢ ∈ as` and `bᵢ ∈ bs`. If `as` is shorter than `bs`, the
> remaining `bᵢ` are paired with `none`.
> ```
> zipRight [1, 2] ['a'] = [(some 1, 'a')]
> zipRight [1] ['a', 'b'] = [(some 1, 'a'), (none, 'b')]
> zipRight = zipWithRight prod.mk
> ```

```lean
def zipRight : List α → List β → List (Option α × β)
```

`List.allSome` (definition, [line 920](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L920))

> If all elements of `xs` are `some xᵢ`, `allSome xs` returns the `xᵢ`. Otherwise
> it returns `none`.
> ```
> allSome [some 1, some 2] = some [1, 2]
> allSome [some 1, none  ] = none
> ```

```lean
def allSome (l : List (Option α)) : Option (List α)
```

`List.takeList` (definition, [line 933](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L933))

> `takeList as ns` extracts successive sublists from `as`. For `ns = n₁ ... nₘ`,
> it first takes the `n₁` initial elements from `as`, then the next `n₂` ones,
> etc. It returns the sublists of `as` -- one for each `nᵢ` -- and the remaining
> elements of `as`. If `as` does not have at least as many elements as the sum of
> the `nᵢ`, the corresponding sublists will have less than `nᵢ` elements.
> ```
> takeList ['a', 'b', 'c', 'd', 'e'] [2, 1, 1] = ([['a', 'b'], ['c'], ['d']], ['e'])
> takeList ['a', 'b'] [3, 1] = ([['a', 'b'], []], [])
> ```

```lean
def takeList {α} : List α → List Nat → List (List α) × List α
```

`List.takeListTR` (definition, [line 941](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L941))

> Tail-recursive version of `takeList`.

```lean
def takeListTR
    (xs : List α) (ns : List Nat) : List (List α) × List α
```

`List.takeList_eq_takeListTR` (theorem, [line 950](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L950))

```lean
theorem takeList_eq_takeListTR : @takeList = @takeListTR
```

`List.toChunksAux` (definition, [line 962](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L962))

> Auxliary definition used to define `toChunks`.
> `toChunksAux n xs i` returns `(xs.take i, (xs.drop i).toChunks (n+1))`,
> that is, the first `i` elements of `xs`, and the remaining elements chunked into
> sublists of length `n+1`.

```lean
def toChunksAux {α} (n : Nat) : List α → Nat → List α × List (List α)
```

`List.toChunks` (definition, [line 981](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L981))

> `xs.toChunks n` splits the list into sublists of size at most `n`,
> such that `(xs.toChunks n).join = xs`.
> ```
> [1, 2, 3, 4, 5, 6, 7, 8].toChunks 10 = [[1, 2, 3, 4, 5, 6, 7, 8]]
> [1, 2, 3, 4, 5, 6, 7, 8].toChunks 3 = [[1, 2, 3], [4, 5, 6], [7, 8]]
> [1, 2, 3, 4, 5, 6, 7, 8].toChunks 2 = [[1, 2], [3, 4], [5, 6], [7, 8]]
> [1, 2, 3, 4, 5, 6, 7, 8].toChunks 0 = [[1, 2, 3, 4, 5, 6, 7, 8]]
> ```

```lean
def toChunks {α} : Nat → List α → List (List α)
```

> We add some n-ary versions of `List.zipWith` for functions with more than two arguments.
> These can also be written in terms of `List.zip` or `List.zipWith`.
> For example, `zipWith₃ f xs ys zs` could also be written as
> `zipWith id (zipWith f xs ys) zs`
> or as
> `(zip xs <| zip ys zs).map fun ⟨x, y, z⟩ => f x y z`.

`List.zipWith₃` (definition, [line 1009](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1009))

> Ternary version of `List.zipWith`.

```lean
def zipWith₃ (f : α → β → γ → δ) : List α → List β → List γ → List δ
```

`List.zipWith₄` (definition, [line 1014](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1014))

> Quaternary version of `List.zipWith`.

```lean
def zipWith₄ (f : α → β → γ → δ → ε) : List α → List β → List γ → List δ → List ε
```

`List.zipWith₅` (definition, [line 1019](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1019))

> Quinary version of `List.zipWith`.

```lean
def zipWith₅ (f : α → β → γ → δ → ε → ζ) : List α → List β → List γ → List δ → List ε → List ζ
```

`List.mapWithPrefixSuffixAux` (definition, [line 1025](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1025))

> An auxiliary function for `List.mapWithPrefixSuffix`.

```lean
def mapWithPrefixSuffixAux {α β} (f : List α → α → List α → β) : List α → List α → List β
```

`List.mapWithPrefixSuffix` (definition, [line 1036](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1036))

> `List.mapWithPrefixSuffix f l` maps `f` across a list `l`.
> For each `a ∈ l` with `l = pref ++ [a] ++ suff`, `a` is mapped to `f pref a suff`.
> Example: if `f : list Nat → Nat → list Nat → β`,
> `List.mapWithPrefixSuffix f [1, 2, 3]` will produce the list
> `[f [] 1 [2, 3], f [1] 2 [3], f [1, 2] 3 []]`.

```lean
def mapWithPrefixSuffix {α β} (f : List α → α → List α → β) (l : List α) : List β
```

`List.mapWithComplement` (definition, [line 1047](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1047))

> `List.mapWithComplement f l` is a variant of `List.mapWithPrefixSuffix`
> that maps `f` across a list `l`.
> For each `a ∈ l` with `l = pref ++ [a] ++ suff`, `a` is mapped to `f a (pref ++ suff)`,
> i.e., the list input to `f` is `l` with `a` removed.
> Example: if `f : Nat → list Nat → β`, `List.mapWithComplement f [1, 2, 3]` will produce the list
> `[f 1 [2, 3], f 2 [1, 3], f 3 [1, 2]]`.

```lean
def mapWithComplement {α β} (f : α → List α → β) : List α → List β
```

`List.traverse` (definition, [line 1054](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1054))

> Map each element of a `List` to an action, evaluate these actions in order,
> and collect the results.

```lean
protected def traverse [Applicative F] (f : α → F β) : List α → F (List β)
```

`List.Subperm` (definition, [line 1063](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1063))

> `Subperm l₁ l₂`, denoted `l₁ <+~ l₂`, means that `l₁` is a sublist of
> a permutation of `l₂`. This is an analogue of `l₁ ⊆ l₂` which respects
> multiplicities of elements, and is used for the `≤` relation on multisets.

```lean
def Subperm (l₁ l₂ : List α) : Prop
```

`List.isSubperm` (definition, [line 1071](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1071))

> `O(|l₁| * (|l₁| + |l₂|))`. Computes whether `l₁` is a sublist of a permutation of `l₂`.
> See `isSubperm_iff` for a characterization in terms of `List.Subperm`.

```lean
def isSubperm [BEq α] (l₁ l₂ : List α) : Bool
```

`List.insertP` (definition, [line 1077](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1077))

> `O(|l|)`. Inserts `a` in `l` right before the first element such that `p` is true, or at the end of
> the list if `p` always false on `l`.

```lean
def insertP (p : α → Bool) (a : α) (l : List α) : List α
```

`List.dropPrefix?` (definition, [line 1088](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1088))

> `dropPrefix? l p` returns
> `some r` if `l = p' ++ r` for some `p'` which is paiwise `==` to `p`,
> and `none` otherwise.

```lean
def dropPrefix? [BEq α] : List α → List α → Option (List α)
```

`List.getRest_eq_dropPrefix?` (theorem, [line 1093](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1093))

```lean
theorem getRest_eq_dropPrefix? [DecidableEq α] : ∀ l l₁ : List α, getRest l l₁ = dropPrefix? l l₁
```

`List.dropSuffix?` (definition, [line 1101](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1101))

> `dropSuffix? l s` returns
> `some r` if `l = r ++ s'` for some `s'` which is paiwise `==` to `s`,
> and `none` otherwise.

```lean
def dropSuffix? [BEq α] (l s : List α) : Option (List α)
```

`List.dropInfix?` (definition, [line 1112](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1112))

> `dropInfix? l i` returns
> `some (p, s)` if `l = p ++ i' ++ s` for some `i'` which is paiwise `==` to `i`,
> and `none` otherwise.
>
> Note that this is an inefficient implementation, and if computation time is a concern you should be
> using the Knuth-Morris-Pratt algorithm as implemented in `Batteries.Data.List.Matcher`.

```lean
def dropInfix? [BEq α] (l i : List α) : Option (List α × List α)
```

`List.partialSums` (definition, [line 1130](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1130))

> Computes the partial sums of the elements of a list.
>
> Examples:
>
> `[a, b, c].partialSums = [0, 0 + a, (0 + a) + b, ((0 + a) + b) + c]`
> `[1, 2, 3].partialSums = [0, 1, 3, 6]`

```lean
def partialSums [Add α] [Zero α] (l : List α) : List α
```

`List.partialProds` (definition, [line 1141](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1141))

> Computes the partial products of the elements of a list.
>
> Examples:
>
> `[a, b, c].partialProds = [1, 1 * a, (1 * a) * b, ((1 * a) * b) * c]`
> `[2, 3, 5].partialProds = [1, 2, 6, 30]`

```lean
def partialProds [Mul α] [One α] (l : List α) : List α
```

`List.swapAt` (definition, [line 1146](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1146))

> `swapAt xs i v` sets position `i` of `xs` to `v` and returns the displaced
> element, or `v` itself (with `xs` unchanged) if `i` is out of bounds.

```lean
def swapAt (xs : List α) (i : Nat) (v : α) : α × List α
```

`List.swapAtTR` (definition, [line 1149](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1149))

> Tail-recursive version of `swapAt`.

```lean
def swapAtTR (l : List α) (i : Nat) (v : α) : α × List α
```

`List.swapAt_eq_swapAtTR` (theorem, [line 1156](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1156))

```lean
theorem swapAt_eq_swapAtTR : @swapAt = @swapAtTR
```

`List.swap` (definition, [line 1166](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1166))

> `l.swap i j` exchanges the elements at positions `i` and `j` of `l`.
> If either index is out of bounds, `l` is returned unchanged.

```lean
def swap : List α → Nat → Nat → List α
```

`List.swapTR` (definition, [line 1172](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1172))

> Tail-recursive version of `swap`.

```lean
def swapTR (l : List α) (i j : Nat) : List α
```

`List.swap_eq_swapTR` (theorem, [line 1180](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean#L1180))

```lean
theorem swap_eq_swapTR : @swap = @swapTR
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/List/Basic.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Basic.lean)
- [Declaration ledger](../../../../../../sources/batteries/Batteries.Data.List.Basic.json)
