# T4 rank-two quotient entropy: exact parameter reoptimization

Date: 2026-11-27

## 0. Verdict

Adding the quotient-entropy requirement

```text
2a+b+d>3u                                             (0.1)
```

to the active rank-two Roy/polydisc/return exponent system is feasible.  With
the coefficient-height normalization `d=1`, an exact rational maximin linear
program gives

```text
(a,b,h,k,d,u)=(1,7/15,16/15,8/15,1,17/15).          (0.2)
```

Every active inequality is strict.  The smallest margin is `1/15`, and the
new quotient-entropy margin is exactly `1/15`.  In particular, the previous
`-1/20` counting deficit is removed without losing sampling capacity,
half-rank, the selected relation-end costs, or the global Taylor-box volume.

The LP result does **not** prove prescribed-class covering.  Positive
quotient entropy can force a large occupied analytic cell to cross quotient
classes under the crude fibre bound, but it does not force the six specified
classes to hit one cell and does not bound the covering radius of the ideal
image.  The fixed-B3 six-vector theorem therefore remains open.

```text
R2_QUOTIENT_ENTROPY_REOPTIMIZED_REGION:               NONEMPTY
EXACT_REOPTIMIZED_TUPLE:                              (1,7/15,16/15,8/15,1,17/15)
MAXIMUM_COMMON_ACTIVE_SLACK:                          1/15
QUOTIENT_ENTROPY_MARGIN:                              1/15
GLOBAL_POLYDISC_VOLUME_MARGIN:                        8/15
SAMPLING_CAPACITY_MARGIN:                             2/15
HALF_RANK_MARGIN:                                     1/3
SELECTED_RELATION_ENDPOINT_COSTS:                     STRICTLY_SUBCRITICAL
PRESCRIBED_QUOTIENT_CLASS_COVERING:                   OPEN
FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:             OPEN
MULTIVARIATE_ROY_HALO_PROVIDER:                       OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact active system

The variables have the meanings

```text
A=N^a, B=N^b, H=N^h, K=N^k,
Delta=N^d, V=N^u.                                    (1.1)
```

The coefficient-height normalization in the current main ledger is
`Delta=N`, hence

```text
d=1.                                                  (1.2)
```

The decomposed Roy/Waldschmidt inequalities are

```text
d<h,       a<h,       2b<h,
d<2k,      a<2k,      b<k,
h<u,       b+k<u,
2u<d+a+b.                                             (1.3)
```

They are the variable-`d` version of

```text
max(d,a,2b)<min(h,2k),
max(d,a,b+k,h)<u<(d+a+b)/2.                           (1.4)
```

The rank-two additions are

```text
k+h>a+b                       Cartesian sampling,
a+b>u                         Hasse half-rank,
2a+b+d>3u                    triple-ideal quotient entropy,
2a+2b+d>3u                   total polydisc volume.   (1.5)
```

The last condition follows from quotient entropy and `b>0`, but is retained
in the output ledger.  The selected relation/return owners impose

```text
2k<u,       2b<u,       a<u,       d<u.              (1.6)
```

Here `2k<u` is the chosen packet/exterior norm allowance, `2b<u` is the
factorial/selector allowance, and `a,d<u` cover the relation normal-form and
coefficient-height owners.  Some inequalities in (1.6) also follow from
(1.3); listing them prevents a reoptimization from silently dropping their
owners.

This system does not include branches already proved unavailable or unused:
the whole origin-Hermite condition `a+b<h`, full geometric `3k<u`, raw
determinant/cellwise charges, or Kawashima's growing-multiplicity denominator
`h+b<u`.  Requiring a failed alternative route would not be an honest audit
of the active rank-two polydisc route.

## 2. Exact margins of the new tuple

For (0.2), the nine literal Roy margins are

| inequality | margin |
|---|---:|
| `h-d` | `1/15` |
| `h-a` | `1/15` |
| `h-2b` | `2/15` |
| `2k-d` | `1/15` |
| `2k-a` | `1/15` |
| `k-b` | `1/15` |
| `u-h` | `1/15` |
| `u-b-k` | `2/15` |
| `d+a+b-2u` | `3/15` |

Thus the aggregate upper Roy margin is half the last entry, namely `1/10`.
The rank-two and endpoint margins are

| condition | exact margin |
|---|---:|
| quotient entropy `2a+b+d-3u` | `1/15` |
| total volume `2a+2b+d-3u` | `8/15` |
| sampling `k+h-a-b` | `2/15` |
| half-rank `a+b-u` | `5/15=1/3` |
| packet owner `u-2k` | `1/15` |
| selector/factorial `u-2b` | `3/15=1/5` |
| relation degree `u-a` | `2/15` |
| coefficient height `u-d` | `2/15` |

Equivalently, the triple-ideal quotient rank exponent is

```text
2a+b=37/15,                                           (2.1)
```

while the Taylor-box exceptional codimension exponent is

```text
3u-d=36/15.                                           (2.2)
```

The former now exceeds the latter by `1/15`.  The ambient rank exponent is
`2a+2b=44/15`, exceeding (2.2) by `8/15`.

The analytic basis-growth condition also holds exactly:

```text
u-max(d,a,b+k,h)=17/15-16/15=1/15.                   (2.3)
```

Hence logarithmic factors can be absorbed on every active owner, although
the `1/15` bottleneck should not be hidden inside an unspecified polynomial
loss.

## 3. Exact rational maximin LP

Introduce a common slack `epsilon` and require every active primitive
inequality to have margin at least `epsilon`.  Maximizing `epsilon` over
rational variables with `d=1` gives (0.2) and

```text
epsilon=1/15.                                         (3.1)
```

This value is globally optimal for the declared LP.  The following six
inequalities are part of the active system:

```text
h-a                    >=epsilon,
2k-d                   >=epsilon,
k-b                    >=epsilon,
u-h                    >=epsilon,
d+2a+b-3u              >=epsilon,
u-2k                   >=epsilon.                    (3.2)
```

Multiply them respectively by

```text
4, 1, 2, 4, 2, 2.                                    (3.3)
```

All coefficients of `a,b,h,k,u` cancel, and with `d=1` the weighted left
side is exactly `1`.  The weights sum to `15`.  Therefore

```text
1>=15 epsilon,                                        (3.4)
```

which proves `epsilon<=1/15`.  The tuple (0.2) attains equality in all six
weighted constraints, so (3.1) is an exact primal-dual certificate, not a
floating-point optimizer output.

## 4. What the positive entropy margin does and does not give

The old tuple allowed the Taylor partition to separate all triple-ideal
quotient classes at exponent level.  With (0.2), the maximum-one-class
fibre count reverses:

```text
rank(Q) Delta > log #Taylor boxes                        (4.1)
```

by exponent `1/15`.  Consequently a largest occupied cell cannot remain in
one quotient class under that crude cardinality bound.  The same exponent
also permits a cell whose quotient affine span has any fixed dimension,
including six, because subtracting five does not change the power of
`rank(Q)`.

This is not the prescribed B3 theorem.  Six arbitrary independent vectors
in the large quotient can lie in the kernel of the rank-six B3 map.  More
importantly, the desired six representatives belong to six fixed affine
classes.  Homogeneous collision counting does not show that those classes
occupy a common analytic cell.  That remains the inhomogeneous problem

```text
-A(r_j)+A(I cap coefficient_box) intersects small_target,
1<=j<=6,                                               (4.2)
```

and requires a covering-radius or shifted-lattice transference theorem.
Thus the reoptimization removes a necessary entropy obstruction, but does
not construct the six vectors.

## 5. Surviving and rejected branches

The direct nodewise approximation exponent remains insufficient:

```text
d+2a+2b-2k-2h=11/15<u=17/15.                         (5.1)
```

The proof still genuinely uses polydisc correlation.  The whole-origin
Hermite condition also remains false (`a+b=22/15>h=16/15`), as it must for
every Roy tuple.  Full geometric `3k<u` and the Kawashima growing-depth
denominator `h+b<u` fail as well; neither belongs to the active route.

On the positive side, the fixed relation degree, Hasse half-rank,
coefficient height, selected packet norm, selector/factorial conversion,
polydisc tail, and Cartesian injectivity all retain explicit strict margins.
Unknown same-object comparison, primitive-minor, and weighted-return losses
cannot be assigned zero by this LP and remain structural open fields.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_r2_quotient_entropy_parameter_reoptimization.py
```

The checker uses SymPy's exact-rational simplex implementation, independently
verifies every margin with `Fraction`, checks the primal tuple and the exact
dual identity (3.2)--(3.4), and checks the status/scope anchors.  It allocates
no growing matrices.
