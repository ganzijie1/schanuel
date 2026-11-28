# Multiple auxiliary polynomials in one curve certificate

## 1. Construction

The multivector Waldschmidt theorem suggests using many independent small
polynomials `P_h` simultaneously, rather than selecting one.  For each `P_h`
include the same two-direction translated `D`-jets in one Macaulay family and
compute the common rank-one constant-certificate quotient.

`computations/multiaux_curve_quotient.py` models this with an LLL-reduced
integer basis of the exact origin-vanishing lattice.  These finite vectors
have the mandatory origin zeros but are not claimed to satisfy the full Roy
disk bound.

## 2. Exact data

For `G=V^2-U-1`, directions `(8,-5),(3,-2)`, packet radius one, and
multipliers `span{1,V}`, the results are:

```text
(A,B,T) number P_h   log covol ambient   log covol curve   curve-ambient
(2,2,5)      1              1.242419          -8.646184       -9.888602
             2             -7.243214         -10.006457       -2.763243
             3             -8.109376         -10.204853       -2.095478
             4             -8.219506         -10.211877       -1.992370

(3,2,7)      1              7.379632          -8.652114      -16.031746
             2             -1.136283         -10.089551       -8.953268
             3             -1.392252         -10.533848       -9.141596
             4             -1.548761         -11.596534      -10.047774
             5             -1.626638         -11.851830      -10.225192
```

The Smith contribution is identical in the plane and on the curve in every
row.  After the second auxiliary polynomial it is zero in these samples.
All further improvement is archimedean Gram projection.

## 3. Interpretation

Adding independent auxiliary polynomials can enlarge the curve-syzygy kernel
and shorten the nonzero certificate coset.  The effect is real, but these
samples do not show multiplicative accumulation with the number of
polynomials.  The first example nearly saturates by the third vector; the
second continues to improve but only by a bounded amount at this scale.

If every `P_h` is Roy-small, the dual evaluation lower bound remains

```text
log covol(Q_E)>=U-O(log(number of generators)),
```

not `number(P_h)*U`: all columns are tested by the same target evaluation
functional.  Therefore a polynomial number of auxiliary polynomials changes
only the logarithmic error in the mandatory lower bound.

The multiauxiliary route can close only if the upper Gram projection gains a
critical `N^u` term.  Homogeneous independence, block count, and finite-place
Smith saturation alone do not supply it.
