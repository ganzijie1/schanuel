# Tropical primitive-Plucker Lipschitz target

## 1. Height growth as a tropical slope

Let the coefficients of `P` vary along an integral one-parameter arc

```text
a_(i,j)(M)=u_(i,j) M^(w_(i,j)),
```

with fixed nonzero integers `u_(i,j)` and nonnegative weights `w_(i,j)`.
Form the fixed-node Macaulay matrix from

```text
q_k(Z)=(D^kP)(Z,2),  0<=k<K,
```

and the multipliers `{1,Z}`. The logarithmic growth of its certificate
quotient is the difference of the tropical widths of the adjacent primitive
Plucker vectors. Common powers of `M` disappear because each exterior vector
is divided by the gcd of its coordinates.

This gives a coefficient-height formulation independent of a particular
archimedean norm.

## 2. The proposed inequality and its current status

Let `B(P)` be the nonconstant coefficient-row matrix and `A(P)` the matrix
obtained by adjoining the constant row. For every weight vector `w`, define
the primitive Plucker width as the largest exponent of a nonzero maximal
minor minus their common smallest exponent, after generic leading
coefficients are fixed.

The target is

```text
width_w(pl_prim(B(P)))-width_w(pl_prim(A(P)))
 <= max_(i,j) w_(i,j)-min_(i,j) w_(i,j).        (TPL)
```

Equivalently, the primitive certificate quotient is one-Lipschitz in the
projective coefficient height. Combinatorial coefficients created by the
first `K` derivatives then add only

```text
O(K log(A+B)).                                  (1)
```

This inequality is now **refuted in the stated generality**.  A height-one
Veronese matrix pencil has defect `A`, and a genuine bidegree `(2,2)`
consecutive `D`-jet pencil with `K=4>A` has defect two.  The counterexamples
come from isolated fibers where all fixed-node jets acquire a common root.
See `PROLONGATION-BASE-LOCUS-BARRIER.md`.

If a corrected growing-orbit version of `(TPL)` holds after universal
base-locus elimination, it gives

```text
log covol(Q_fixed)
 <= log H(P)+O(K log(A+B)+A log(A+B)).          (2)
```

This is precisely the additive differential-Bezout estimate required in
`DIFFERENTIAL-SUBRESULTANT-QUOTIENT-EXPERIMENT.md`. At Roy scale every term
in (2) is `o(N^u)`.

## 3. Why one multiplier is essential

With constant multipliers only, scaling a highest bidegree coefficient in a
degree-`A` example gives

```text
log covol ~ A log M.
```

Thus `(TPL)` is false for the raw jet span. Adding the columns `Z q_k`
creates the syzygies which cancel the `A` successive coefficient layers. In
the tested `(A,B,K)=(5,3,6)` family, the slope changes from approximately
`+5.00` at multiplier degree zero to `-0.78` already at multiplier degree
one.

## 4. Finite-scale scans and exact arc degrees

`computations/tropical_plucker_scan.py` performs exact integer Smith--Gram
scans at finite values of `M` and symbolic maximal-minor calculations over
`Q[M]` for the extremal small arcs.  For `(A,B,K)=(1,1,2)`, all weights in
`{0,1,2,3}^4` were checked.  The largest two-scale normalized slope is about
`1.001` at `M=10^2,10^4`; for that same arc the symbolic primitive degree
defect is exactly one.  Thus positive growth is genuine and the proposed
constant one is sharp.

For bidegree `(3,2)`, random nonnegative weights, all one-coefficient arcs,
and the nested three-root gcd arc produce no two-scale normalized slope above
one.  These larger calculations remain finite-scale evidence only.

As a control, all binary weights on an arbitrary `3 x 3` coefficient matrix
were scanned after the same first prolongation.  The largest finite-scale
slope was `0.8926673`, but its exact profiles are

```text
B: max degree 3, gcd degree 1, primitive degree 2,
A: max degree 4, gcd degree 2, primitive degree 2.
```

Its exact defect is therefore zero.  Slopes at two finite values can reflect
a long transition rather than an asymptotic tropical degree.  Only the
symbolic calculation proves the claim for a fixed arc.

These calculations did not test the decisive Veronese base locus.  The later
counterexamples show that the apparent constant one is not uniform in `A`.

## 5. Exact local sequence and failure of a placewise bound

Let `R` be a DVR and let `C=(R_0;...;R_A)` be an `(A+1) x K` matrix.  Its
first prolongation is

```text
S(C) =
 [ R_0      0 ]
 [ R_1    R_0 ]
 [  ...   ... ]
 [ R_A  R_(A-1)]
 [   0    R_A ].
```

Write `S_+` for `S(C)` with its first row deleted.  If `N` is the image of
`S(C)` and `e_0` is the constant coordinate, projection away from `e_0`
gives the exact sequence

```text
0 -> R e_0/(N intersect R e_0)
  -> coker S(C) -> coker S_+ -> 0.                        (3)
```

Consequently, in the full-row-rank case,

```text
d_(A+2)(S)-d_(A+1)(S_+)
 = length_R(R e_0/(N intersect R e_0)) >= 0.               (4)
```

Thus the local divisor difference is exactly the valuation of the constant
certificate ideal.  There is, however, no placewise upper bound by the
entrywise valuation width.  For

```text
C_n = [[1,1],[1,1+pi^n]],
```

all entries are units, but direct elimination gives

```text
d_3(S(C_n))-d_2(S_+(C_n))=n.                              (5)
```

This disproves the earlier candidate `(DVR)`.  Exact tests for `n=1,2,5`
are in `computations/dvr_prolongation_scan.py`.  By contrast, all 510
nonconstant binary monomial patterns on a generic `3 x 3` control matrix have
defect zero or one.  That generic-monomial fact does not survive residue-field
cancellation.

The correction is global.  Over `Q[T]`, the `n=5` counterexample has profiles

```text
B: max degree 10, gcd degree 0, primitive degree 10,
A: max degree 10, gcd degree 5, primitive degree 5.
```

Its global primitive defect is five, exactly the projective height of the
coefficient `1+T^5`.  The excess finite-place content is paid for at infinity
by the product formula.  The remaining theorem must therefore control the
global height of the quotient of adjacent determinantal ideals; it cannot be
proved by summing independent placewise width bounds.

`computations/global_prolongation_height_scan.py` tests this corrected global
claim directly.  The cancellation family attains equality for `n=1,2,5`.
Sixty random `3 x 3` polynomial matrices of parameter degree two produced no
excess, but this sampling missed a structured Veronese pencil.  That pencil
has height one and defect two, so the universal block-Toeplitz height theorem
is false.  This is a concrete warning that random height scans do not probe
determinantal base strata adequately.

The surviving proof tasks are:

- use (3) to identify the local certificate divisor exactly;
- bound the common base divisor after adjoining the full growing family
  `D^kP(mU+V,3*2^m)` on the hypothetical curve;
- a uniform archimedean norm comparison costing only
  `O(K log(A+B)+A log(A+B))`.

## 6. Algebraic interpretation

The columns `{q_k,Zq_k}` form the first prolongation of the polynomial row
vector `(q_0,...,q_(K-1))`. Statement `(TPL)` says that the valuated matroid
of this prolongation is a strong quotient whose adjacent basis-width defect
is at most the width of the input coefficient vector.

For one or two fixed nodes this interpretation now explains a barrier rather
than a proof gate: the valuated quotient can accumulate one contribution
from each isolated common-root fiber.  Only the growing orbit object is still
viable; it may be attacked using:

- valuated matroid quotient inequalities;
- Forney minimal bases and arithmetic orthogonality defect;
- Smith--McMillan form of the Krylov polynomial row;
- Macaulay inverse systems and flat extension in one variable.

The closest literature located so far concerns Sylvester forms of saturated
ideals and Rees algebras of determinantal ideals.  It explains why linear
prolongations have controlled presentations, but no located theorem directly
states the cancellation-sensitive global primitive-height inequality.

The true differential gcd remains the base locus. The inequality is intended
for the residual family after that gcd is divided out.

Generic gcd removal is not sufficient: the explicit counterexamples have gcd
one generically but develop gcds in isolated fibers.  Even two aligned fixed
nodes retain the defect.  Arithmetic saturation must use the full growing
translation family; see `UNIVERSAL-INCIDENCE-DISCRIMINANT-TARGET.md`.
