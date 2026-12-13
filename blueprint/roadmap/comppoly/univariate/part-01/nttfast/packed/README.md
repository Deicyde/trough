# Packed

39 modules under `CompPoly/Univariate/NTTFast/Packed/`, with 454 public declarations.

This module declares nothing public by name, so it has no article: [`CompPoly.Univariate.NTTFast.Packed.Unrolled`](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Unrolled.lean).

## [Raw Montgomery words for the… to Refinement of packed arithmetic…](part-01/README.md)

- [Raw Montgomery words for the packed FFT](part-01/arithmetic.md)
- [Pointwise equations for packed-kernel array models](part-01/arraylemmas.md)
- [Array builders and slices used by the packed kernels and their refinements](part-01/arrays.md)
- [Mathematical refinement of sixteen-lane butterfly batches](part-01/batchcorrectness.md)
- [Bit-reversal identities for interleaving reversed blocks](part-01/bitreversal.md)
- [Coordinate semantics of disjoint DIF butterflies](part-01/butterflylemmas.md)
- [The packed column-parallel transform](part-01/columns.md)
- [Correctness of the packed column-parallel transform](part-01/columnscorrectness.md)
- [Batched coset low-degree extension over packed words](part-01/cosetlde.md)
- [Correctness of the batched coset low-degree extension](part-01/cosetldecorrectness.md)
- [Correctness of the coset LDE transposes](part-01/cosetldetransposes.md)
- [Natural-order reads of a bit-reversed transform](part-01/decoder.md)
- [The bit-reversed DFT](part-01/difspec.md)
- [Field-level models of the packed scalar kernels (Expressions)](part-01/expressions.md)
- [Packed Montgomery field arrays](part-01/fieldstorage.md)
- [Representation-preserving packed folds](part-01/folds.md)
- [Compiled packed transforms of the 32-bit Montgomery fields](part-01/instances.md)
- [Mathematical correctness of the fused final layers](part-01/kernelcorrectness.md)
- [Field-level models of the packed scalar kernels (KernelModels)](part-01/kernelmodels.md)
- [Refinement of packed arithmetic kernels to field-array kernels](part-01/kernelrefinement.md)

## [Specialization of abstract… to Shape and identity invariants…](part-02/README.md)

- [Specialization of abstract kernel expression graphs](part-02/kernelspecialization.md)
- [Coordinate semantics of the four final DIF layers](part-02/leaflayers.md)
- [The final DIF layers one at a time](part-02/leafstages.md)
- [Local layer independence and global stage fusion](part-02/locallayers.md)
- [Packed scalar loop refinement](part-02/looprefinement.md)
- [Packed native-storage FFT kernels over 32-bit Montgomery fields](part-02/native.md)
- [Fused final leaf layers and leaf reversal](part-02/nativelast.md)
- [Correctness of the fused final leaf layers](part-02/nativelastcorrectness.md)
- [Parallel natural-order output for the packed FFT](part-02/nativeorder.md)
- [Correctness of the parallel natural-order output](part-02/nativeordercorrectness.md)
- [Packed radix-four pass refinement](part-02/passrefinement.md)
- [Proved parallel transforms with packed native storage](part-02/plan.md)
- [Explicit-length batches of independent radix-four cells](part-02/quadcells.md)
- [Refinement of the packed radix-two loop](part-02/radix2refinement.md)
- [Coordinate semantics of independent radix-four DIF cells](part-02/radix4lemmas.md)
- [Sixteen-word rows](part-02/rows.md)
- [Word-storage refinement lemmas for the native FFT](part-02/storagelemmas.md)
- [Shape and identity invariants of twiddle tables](part-02/twiddles.md)
