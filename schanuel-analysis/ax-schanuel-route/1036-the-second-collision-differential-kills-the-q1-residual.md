# Two vertical jets separate the fixed `q0=1` shell

Status: restricting to combinations of `q0=1` columns alone, the raw kernel
of the first vertical jet has an explicit local parameterization, and the
next jet is injective for every `L>=3`.  This is not a differential of the
coupled filtration: its `q=2` error may be cancelled by leading `q0=2`
columns.  It does **not** prove the all-shell central minor.

## 1. A local parameterization of the first residual

Write a leading relation as

```text
sum_n (d_n D_n+k_n K_n),       -L+1 <= n <= L-1,
```

and extend `d_n,k_n` by zero outside this interval.  Put

```text
a_n=2(|n-1|-|n+1|),
b_n=2+4|n|-2|n-1|-2|n+1|.
```

The vanishing of its `q=2` coefficient is exactly the local recurrence

```text
d_(m-1)-d_(m+1)+a_m d_m
 -k_(m-1)-k_(m+1)+b_m k_m=0,      -L <= m <= L.   (1.1)
```

Thus this is already an explicit finite-state parameterization, rather than
an RREF-defined kernel.  More precisely, the freely assignable coordinates
may be chosen as

```text
k_n,                  -L+3 <= n <= L-1.            (1.2)
```

Starting with the right boundary equation `d_(L-1)=k_(L-1)`, (1.1) is run
from right to left.  Its final two boundary equations uniquely determine
`k_(-L+1),k_(-L+2)`.  The left-kernel argument in Note 1034 proves this
uniqueness uniformly.  Consequently (1.2) gives `2L-3` parameters, exactly
the residual dimension.  The checker independently audits that adjoining
these coordinate functionals to (1.1) has full column rank through `L=30`.

No denominator is hidden here: (1.1), together with the two boundary
equations, is an integral presentation.  Rational values may occur if one
normalizes one of the free coordinates, which is harmless for the rank
question.

## 2. The fixed-shell lift and the second vertical jet

For a solution `(d,k)` of (1.1), define

```text
G(d,k)=sum_n (d_n D_n+k_n K_n).                  (2.1)
```

Every summand starts in degree one.  Its degree-one term vanished by the
definition of `D_n,K_n`, and (1.1) says that the entire degree-two term also
vanishes.  Hence (2.1) is a lift internal to the fixed shell, with

```text
G(d,k)=x^3 d_2(d,k)+O(x^4).                     (2.2)
```

Here `d_2` is obtained by taking the exact degree-three coefficient of the
three original columns `U_n,V_n,R_n`.  It has bandwidth two.  Away from the
absolute-value cusp, for `n>=2`, its nonzero coefficients are

```text
       E_(n-2) E_(n-1) E_n       E_(n+1) E_(n+2)
d_2D_n   -1    -3(n+1) -12n+6    3(n-1)    1
d_2K_n   -1    -3(n+1)  6(n-1)  -3(n-1)   -1.   (2.3)
```

The negative chamber follows by reflection, and the three cusp columns
`n=-1,0,1` are read directly from the same exact coefficient formula.  The
checker constructs all of them from Stirling numbers, so no numerical
series expansion is used.

For completeness, on `n<=-2` the two rows (again at offsets `-2,...,2`)
are

```text
d_2D_n  -1, 3(n+1), -12n-6, -3(n-1),  1
d_2K_n  -1, 3(n+1), -6(n+1), 3(n-1), -1.        (2.4)
```

At the cusp `n=-1,0,1` they are respectively

```text
n=-1: D=(-1,0,6,6,1),     K=(-1,0,0,-6,-1)
n= 0: D=(-1,-3,0,3,1),    K=(-1,-3,0,-3,-1)
n= 1: D=(-1,-6,-6,0,1),   K=(-1,-6,0,0,-1).     (2.5)
```

Thus (2.3)--(2.5), together with the tridiagonal formulas of Note 1034,
are a complete entrywise definition of the LU certificate below.

## 3. A fixed nonzero minor

Stack the whole first-differential matrix (all `q=2` rows
`E_(-L),...,E_L`) over the following `2L-3` degree-three rows:

```text
E_(-L), E_(-L+1), ..., E_(L-4).                 (3.1)
```

Use columns `D_n` followed by `K_n` in increasing `n`.  This gives a square
`(4L-2) x (4L-2)` band matrix `M_L`.  There is a compact symbolic LU
certificate.  Number rows and columns from zero in the displayed order and
use first-nonzero Gaussian elimination.  Exactly two row swaps occur,

```text
(3L-2,3L-1), (3L-1,3L),                         (3.2)
```

so their permutation is even.  The diagonal pivots of `U`, in order, are

```text
pivot          multiplicity
-1             2L-1
 6             1
-8/3           1
-2             L
 6             L-3.                             (3.3)
```

This is an all-`L` continuant certificate, rather than an extrapolation of
finite rank data.  Substitute the five-diagonal coefficients (2.3) and
their reflected values in the Gaussian update

```text
A^(s+1)_(ij)=A^s_(ij)-A^s_(is)A^s_(sj)/A^s_(ss).
```

During the first `2L-1` steps only the next two band diagonals change and
the pivot remains `-1`.  The two cusp rows give `6,-8/3`.  Continuing across
the reflected chamber gives `L` pivots `-2`; the remaining boundary
continuant gives `L-3` pivots `6`.  These are five fixed local substitutions,
independent of the active band length, and hence prove (3.3) by induction.
Increasing `L` appends two `-1` pivots, one `-2` pivot, and one `6` pivot.
Their product is `-12`, so

```text
det M_3=-128,
det M_L=-12 det M_(L-1),
det M_L=-128(-12)^(L-3) != 0       (L>=3).       (3.4)
```

It follows that the stacked fixed-shell jet map `(d_1,d_2)` is injective.
Equivalently, `d_2` is injective on the raw `ker d_1` when corrections are
restricted to `q0=1` columns.  No nonzero combination in that shell alone
can vanish through degree three.

## 4. What this does and does not settle

This gives a complete uniform vertical jet-separation statement for the
first nontrivial Newton shell considered in isolation:

```text
fixed q0=1 collisions -> q=2 raw kernel of dimension 2L-3
                      -> q=3 jet separates that raw kernel.
```

It is encouraging that the determinant recurrence is degree-independent
and local.  But in the coupled filtration a degree-two error from `q0=1`
may be absorbed by the leading `q0=2` map (finite data indicate that map is
onto the degree-two central rows).  Thus the raw kernel above is not the
coupled `E_2` term.  The cross-shell quotient and all higher shells remain
open; (3.4) is not a proof of the central determinant or Schanuel's
conjecture.

## 5. Verification

Run

```text
python tools/check-collision-class-second-differential.py
```

The checker builds the exact `q=2` and `q=3` matrices, audits the free
coordinates (1.2), verifies the exact LU pivot certificate through `L=12`,
and verifies (3.4) over the integers through `L=30`.  It checks the
exceptional `L=2` injectivity separately using the full stacked matrix.

Finally, the selected degree-three labels really are rows of the central
matrix.  For `L>=3`, its degree-three bounds are `[-L-3,L+3]`, whereas (3.1)
uses only `[-L,L-4]`.  The checker calls the actual `central_bounds(L,3)`
routine and asserts this inclusion.
