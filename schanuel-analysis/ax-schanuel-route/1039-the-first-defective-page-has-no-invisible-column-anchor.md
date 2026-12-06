# The first defective page has no invisible-column anchor

Status: a uniform description of the first four-row endpoint defect and a
strict obstruction to the most tempting local right inverse.  The earlier
candidate based on allegedly invisible endpoint columns is false: before
the boundary jump the central parameter is `c(q)=0`, not `1`.  This note
records the corrected theorem and the exact regression witnesses.

## 1. The first defect is exactly four endpoint rows

Assume `L>=2` and put `B=2L+1` and `q*=B+1=2L+2`.  At this page
`c(q*)=2`, so

```text
R_(q*)={-3L,-3L+1,...,3L-1,3L}.                    (1.1)
```

For a diagonal-shell column write

```text
q0=r+u+v=q*,       n0=e+u-v,
|e|+r<=L,          0<=u,v<=2L.                    (1.2)
```

The cap on `u,v` forces `r+v>=2` at the positive edge and, symmetrically,
`r+u>=2` at the negative edge.  Hence `|n0|<=3L-2`.  Conversely, already
the family `r=0`, `2<=v<=2L`, `u=q*-v`, `-L<=e<=L` gives the overlapping
integer intervals

```text
[q*-2v-L,q*-2v+L],                                (1.3)
```

whose union is `[-3L+2,3L-2]`.  These columns have total degree at most
`3L+2` and lie in `Lambda_L`: for `L=2,3,4`, the numbers of source columns
strictly above that degree are respectively `33,180,573`, exceeding the
surpluses `17,23,13`; for `L>=5`, the four node pairs in
`{2L-1,2L}^2` already provide more than `(2L+1)^2` higher columns, while
Note 1027 bounds the surplus by `(2L+1)^2`.

Thus the diagonal page misses exactly

```text
-3L, -3L+1, 3L-1, 3L.                             (1.4)
```

This is a uniform proof of the first observed defect `4`.

## 2. No old column is individually invisible

The apparent shortcut is to find four columns that vanish on all earlier
central rows and first appear at (1.4).  It cannot work.

**No-invisible-column lemma.**  Every staircase column with `q0<q*` has its
leading label `n0` inside the central interval at degree `q0`, and its entry
there is

```text
q0! 2^r != 0.                                      (2.1)
```

For `q0<B`, one has `c(q0)=0`, so the central interval is
`[-L-q0,L+q0]`; the elementary bound `|n0|<=L+q0` proves the assertion.
For `q0=B`, one has `c(B)=2`.  Since `u,v<=2L`, reaching valuation
`r+u+v=B` forces at least one unit away from either formal endpoint, and

```text
|n0|<=L+B-2=3L-1,                                  (2.2)
```

which is exactly the central bound.  Formula (2.1) is the leading Newton
coefficient of Note 1031.  Therefore no standard source column belongs to
`B_(q*-1)`.

There is a sharper statement on the outer edge.  For every pre-jump degree
`0<=q<=2L`, consider the uppermost row `(q,L+q)`.  In the exact coefficient
formula its negative-direction exponent is

```text
s=(e-L-r-h)/2.
```

The inequalities `s>=v>=0`, `e<=L-r`, and `h,r>=0` force
`e=L,r=0,h=0,v=0`.  Hence these rows see only `[L,0,u,0]`, and the edge
matrix is

```text
T_(q,u)=u! S(q,u),       0<=q,u<=2L,               (2.3)
```

with `S(q,u)` a Stirling number of the second kind.  It is lower triangular
with diagonal `q!`.  Every vector in `B_(q*-1)` therefore has zero
coefficient on the entire outer `Z`-edge family.  Reflection eliminates the
outer `W`-edge family as well.  A correct four-endpoint circuit must live in
the depth-two interior collision fan; adding corrections to an outer-edge
column cannot work.

The failure is visible on the previously tempting positive outer column

```text
E+=[L,0,2L,0].                                     (2.4)
```

It does not first appear at `q*`; already

```text
A_(2L,2L)(3L,E+)=(2L)!.                            (2.5)
```

Likewise the three-column finite difference

```text
B+ - L A+ + binom(L,2) C+,
B+=[L,0,2L-1,0], A+=[L-1,0,2L,0], C+=[L,0,2L,1]   (2.6)
```

already has value `(2L-1)!` at row `(2L-1,3L-1)`.  Hence neither (2.4)
nor (2.6) is an old-boundary state.  Any valid endpoint anchor must be a
genuine Pluecker circuit cancelling visible leading rows across several
collision classes; it cannot be assembled from columns that are separately
outside the old band.

## 3. Why the one-ray Hermite--Birkhoff criterion stops here

Atkinson--Sharma's theorem applies to each isolated reciprocal-factorial
ray bridge in Note 1037.  After row scaling, its columns are evaluations of
polynomials of consecutive degrees at consecutive integer points; this is
the quasi-Hermite/Pólya case and proves that individual bridge has full
rank.

The coupled page is not one such incidence problem.  The same source
coefficient is restricted simultaneously along transverse `Z` and `W`
rays, so its domain is a fibre product of the two ray problems.  Separate
Pólya counts discard the compatibility condition defining `B_(q-1)`.
Moreover, the no-invisible-column lemma shows concretely that a one-ray
endpoint column is consumed by an earlier coupled row.  An arbitrary basis
change could make any already-known full-rank matrix look poised, but that
would assume the desired result; a useful reduction must preserve the
shared staircase source map.

Thus Hermite--Birkhoff poisedness certifies the Toeplitz bridge factors, but
does not contract their transverse Pluecker fibre product.

## 4. Verification and corrected next target

Run

```text
python tools/check-first-defective-page-endpoint-obstruction.py
```

For `2<=L<=8`, the checker verifies every old column at its prescribed
leading row, the exact missing interval (1.4), and the two exact failure
values (2.4)--(2.5).  It performs no full-matrix rank calculation.

The correct next target is narrower than a generic Pluecker frame but wider
than an invisible-column anchor: construct four circuits supported on the
upper/lower collision fans that cancel all visible leading rows through
degree `B`, then prove their endpoint Schur block nonzero.  Those circuits
must incorporate the boundary jump `c(B-1)=0 -> c(B)=2` explicitly.
