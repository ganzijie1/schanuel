# Exact low-degree checks for the odd-tail symbol lifts

## Computation

The existing exact checker `tools/check-logproduct-odd-symbol-lifts.py` was
run over the prime field of order 1000003 at (L=5). It constructs the
centered-Stirling constraints, the lower/upper candidate boundary relations,
and compares the rank of the constraints with the rank after adjoining each
candidate symbol lift.

The outputs were:

```text
L=5, b=1, block=11, top_layer=3, annihilator_power=3,
relation_dimension=120
lower: constraint_rank=62, augmented_rank=62, symbol_lifts=True
upper: constraint_rank=62, augmented_rank=62, symbol_lifts=True

L=5, b=3, block=11, top_layer=7, annihilator_power=5,
relation_dimension=368
lower: constraint_rank=185, augmented_rank=185, symbol_lifts=True
upper: constraint_rank=185, augmented_rank=185, symbol_lifts=True
```

Thus the first two odd boundary degrees predicted by the quadratic-cone model
do lift through the actual centered-Stirling coupling complex, on both angular
charts. The equal augmented and unaugmented ranks mean that the proposed
symbol lift is an exact relation, not merely a leading-term cancellation.
The top self-reflection case (L=5,b=5) is explicitly excluded; Note 644
records that the naive formula fails there.

## Interpretation

This is evidence for the filtered chain-map target of Notes 641--642. It also
matches the predicted orders:

```text
b=1: first block b+2=3, annihilator power 3
b=3: first block b+2=5, annihilator power 5
```

The computation is finite and modular. It does not prove the lift for every
(L), every odd (b), or in characteristic zero. In particular, it does not
settle strictness of the global filtration, the top reflected blocks, or the
pointed arithmetic anchor required by the Ax--Schanuel closure theorem.

## Next exact target

The next useful symbolic step is an induction in (b): express the lower-tail
coupling equations in the Weyl/Appell basis, show that the leading (ru) map
has unit diagonal, and prove that all lower boundary-degree corrections
terminate. The (b=1,3) calculations provide the base cases for that
induction but are not a substitute for it.

## Status

`EVIDENCE`: exact finite-field rank checks at (L=5,b=1,3).

`TARGET`: characteristic-zero interior odd-tail lift, plus a separate
endpoint-corrected top-block comparison.
