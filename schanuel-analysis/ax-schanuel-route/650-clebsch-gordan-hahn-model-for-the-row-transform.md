# Clebsch--Gordan/Hahn model for the endpoint row transform

## Symbol model

Let V_d = Sym^d(K^2) with the standard sl2 action. On V_L tensor V_q,
use the diagonal action. The Clebsch--Gordan theorem gives

    V_L tensor V_q = direct_sum_{r=0}^{min(L,q)} V_(L+q-2r).

The diagonal Casimir therefore has labels k=L+q-2r. In a fixed total-weight
slice, the change from the monomial weight basis to these Casimir components
is a Hahn polynomial transform. The primitive vectors are determined uniquely
up to scale by the raising-equation recurrence; their coefficients depend on
the chosen normalization of the sl2 basis. We leave those coefficients in
recurrence form until the normalization is matched to the centered-Stirling
basis.

## Exact finite checks

Using rational matrices for H,E,F on V_d, the Casimir spectra have summand
dimensions:

```text
(L,q)=(2,3): 2,4,6
(L,q)=(3,3): 1,3,5,7
(L,q)=(5,2): 4,6,8
```

These are exactly the dimensions k+1 for
k=L+q,L+q-2,...,abs(L-q). The calculation is over the rationals and uses
explicit Kronecker-sum sl2 matrices.

## Relevance to centered-Stirling rows

The centered exponent is a total sl2 weight, while the boundary/jet degree
supplies the second representation factor. Thus the raw exponent rows should
be transformed by the Hahn/Clebsch--Gordan basis before applying the Casimir
transpose. In that basis:

1. the Casimir is diagonal by the labels k(k+1);
2. the Gorenstein transpose is self-adjoint up to the explicit reflection
   sign;
3. lower Appell corrections are strictly triangular in jet degree.

This gives a concrete candidate for T_Hahn in Note 649.

## Scope and remaining comparison

The Clebsch--Gordan calculation is an exact representation-theoretic model;
it is not yet an identification with every raw centered-Stirling row. The
remaining theorem is that, after cone/Koszul homology, the actual row complex
has this sl2 symbol and its lower Appell corrections are the
normalization-matched Hahn recurrence.

## Status

THEOREM: finite sl2 Clebsch--Gordan decomposition and Casimir spectrum.

MODEL: candidate Hahn transform for the centered-Stirling endpoint.

TARGET: prove the filtered symbol identification and its arithmetic
normalization.
