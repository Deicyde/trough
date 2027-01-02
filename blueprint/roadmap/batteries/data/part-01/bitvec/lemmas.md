---
catalog: module
lean: BitVec.ofNat_pow, BitVec.append_inj_iff, BitVec.toNat_ofFnLEAux, BitVec.toFin_ofFnLEAux, BitVec.toNat_ofFnLE, BitVec.toFin_ofFnLE, BitVec.toInt_ofFnLE, BitVec.getElem_ofFnLEAux, BitVec.getElem_ofFnLE, BitVec.getLsb_ofFnLE, BitVec.getLsbD_ofFnLE, BitVec.getMsb_ofFnLE, BitVec.getMsbD_ofFnLE, BitVec.msb_ofFnLE, BitVec.toNat_ofFnBE, BitVec.toFin_ofFnBE, BitVec.toInt_ofFnBE, BitVec.getElem_ofFnBE, BitVec.getLsb_ofFnBE, BitVec.getLsbD_ofFnBE, BitVec.getMsb_ofFnBE, BitVec.getMsbD_ofFnBE, BitVec.msb_ofFnBE, BitVec.rotateRight_rotateLeft, BitVec.rotateLeft_rotateRight
statement: formalized
proof: formalized
---

# Lemmas about `BitVec`

`Batteries.Data.BitVec.Lemmas`, in [Batteries/Data/BitVec/Lemmas.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean), by François G. Dorais.

`BitVec.ofNat_pow` (theorem, [line 21](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L21))

```lean
theorem ofNat_pow (w x n : Nat) : BitVec.ofNat w (x ^ n) = BitVec.ofNat w x ^ n
```

`BitVec.append_inj_iff` (theorem, [line 24](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L24))

```lean
theorem append_inj_iff {a c : BitVec w} {b d : BitVec v} :
    a ++ b = c ++ d ↔ a = c ∧ b = d
```

`BitVec.toNat_ofFnLEAux` (theorem, [line 30](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L30))

```lean
theorem toNat_ofFnLEAux (m : Nat) (f : Fin n → Bool) :
    (ofFnLEAux m f).toNat = Nat.ofBits f % 2 ^ m
```

`BitVec.toFin_ofFnLEAux` (theorem, [line 41](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L41))

```lean
theorem toFin_ofFnLEAux (m : Nat) (f : Fin n → Bool) :
    (ofFnLEAux m f).toFin = Fin.ofNat (2 ^ m) (Nat.ofBits f)
```

`BitVec.toNat_ofFnLE` (theorem, [line 45](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L45))

```lean
theorem toNat_ofFnLE (f : Fin n → Bool) : (ofFnLE f).toNat = Nat.ofBits f
```

`BitVec.toFin_ofFnLE` (theorem, [line 48](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L48))

```lean
theorem toFin_ofFnLE (f : Fin n → Bool) : (ofFnLE f).toFin = Fin.ofBits f
```

`BitVec.toInt_ofFnLE` (theorem, [line 51](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L51))

```lean
theorem toInt_ofFnLE (f : Fin n → Bool) : (ofFnLE f).toInt = Int.ofBits f
```

`BitVec.getElem_ofFnLEAux` (theorem, [line 57](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L57))

```lean
theorem getElem_ofFnLEAux (f : Fin n → Bool) (i) (h : i < n) (h' : i < m) :
    (ofFnLEAux m f)[i] = f ⟨i, h⟩
```

`BitVec.getElem_ofFnLE` (theorem, [line 68](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L68))

```lean
theorem getElem_ofFnLE (f : Fin n → Bool) (i) (h : i < n) :
    (ofFnLE f)[i] = f ⟨i, h⟩
```

`BitVec.getLsb_ofFnLE` (theorem, [line 73](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L73))

```lean
theorem getLsb_ofFnLE (f : Fin n → Bool) (i) : (ofFnLE f).getLsb i = f i
```

`BitVec.getLsbD_ofFnLE` (theorem, [line 75](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L75))

```lean
theorem getLsbD_ofFnLE (f : Fin n → Bool) (i) :
    (ofFnLE f).getLsbD i = if h : i < n then f ⟨i, h⟩ else false
```

`BitVec.getMsb_ofFnLE` (theorem, [line 79](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L79))

```lean
theorem getMsb_ofFnLE (f : Fin n → Bool) (i) : (ofFnLE f).getMsb i = f i.rev
```

`BitVec.getMsbD_ofFnLE` (theorem, [line 83](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L83))

```lean
theorem getMsbD_ofFnLE (f : Fin n → Bool) (i) :
    (ofFnLE f).getMsbD i = if h : i < n then f (Fin.rev ⟨i, h⟩) else false
```

`BitVec.msb_ofFnLE` (theorem, [line 87](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L87))

```lean
theorem msb_ofFnLE (f : Fin n → Bool) :
    (ofFnLE f).msb = if h : n ≠ 0 then f ⟨n-1, Nat.sub_one_lt h⟩ else false
```

`BitVec.toNat_ofFnBE` (theorem, [line 91](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L91))

```lean
theorem toNat_ofFnBE (f : Fin n → Bool) :
    (ofFnBE f).toNat = Nat.ofBits (f ∘ Fin.rev)
```

`BitVec.toFin_ofFnBE` (theorem, [line 95](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L95))

```lean
theorem toFin_ofFnBE (f : Fin n → Bool) :
    (ofFnBE f).toFin = Fin.ofBits (f ∘ Fin.rev)
```

`BitVec.toInt_ofFnBE` (theorem, [line 99](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L99))

```lean
theorem toInt_ofFnBE (f : Fin n → Bool) :
    (ofFnBE f).toInt = Int.ofBits (f ∘ Fin.rev)
```

`BitVec.getElem_ofFnBE` (theorem, [line 103](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L103))

```lean
theorem getElem_ofFnBE (f : Fin n → Bool) (i) (h : i < n) :
    (ofFnBE f)[i] = f (Fin.rev ⟨i, h⟩)
```

`BitVec.getLsb_ofFnBE` (theorem, [line 107](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L107))

```lean
theorem getLsb_ofFnBE (f : Fin n → Bool) (i) : (ofFnBE f).getLsb i = f i.rev
```

`BitVec.getLsbD_ofFnBE` (theorem, [line 110](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L110))

```lean
theorem getLsbD_ofFnBE (f : Fin n → Bool) (i) :
    (ofFnBE f).getLsbD i = if h : i < n then f (Fin.rev ⟨i, h⟩) else false
```

`BitVec.getMsb_ofFnBE` (theorem, [line 114](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L114))

```lean
theorem getMsb_ofFnBE (f : Fin n → Bool) (i) : (ofFnBE f).getMsb i = f i
```

`BitVec.getMsbD_ofFnBE` (theorem, [line 118](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L118))

```lean
theorem getMsbD_ofFnBE (f : Fin n → Bool) (i) :
    (ofFnBE f).getMsbD i = if h : i < n then f ⟨i, h⟩ else false
```

`BitVec.msb_ofFnBE` (theorem, [line 123](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L123))

```lean
theorem msb_ofFnBE (f : Fin n → Bool) :
    (ofFnBE f).msb = if h : n ≠ 0 then f ⟨0, Nat.zero_lt_of_ne_zero h⟩ else false
```

> ## rotateLeft, rotateRight

`BitVec.rotateRight_rotateLeft` (theorem, [line 129](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L129))

```lean
theorem rotateRight_rotateLeft (x : BitVec w) (n : Nat) :
    (x.rotateLeft n).rotateRight n = x
```

`BitVec.rotateLeft_rotateRight` (theorem, [line 135](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean#L135))

```lean
theorem rotateLeft_rotateRight (x : BitVec w) (n : Nat) :
    (x.rotateRight n).rotateLeft n = x
```

## Depends on

- [BitVec/Basic](basic.md)
- [OfBits](../fin/ofbits.md)
- [Int](../int.md)

## Sources

- [Batteries/Data/BitVec/Lemmas.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BitVec/Lemmas.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.BitVec.Lemmas.json)
