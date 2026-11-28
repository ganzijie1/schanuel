# All-rank Schur slopes: exact small-`s` structure and certified low ranks

Date: 2026-11-28

## 0. Verdict

Let

```text
N=floor(s^2/2),  n=s^2,  k=n-N,
A_s(h;(j,r))=(h)_r j^(h-r),
P_s=I-A_s^t(A_s A_s^t)^(-1)A_s.
```

The all-rank reverse-Minkowski supplier asks for every primitive rank-`r`
sublattice `Gamma` of `P_s Z^n`

```text
sigma(Gamma)=-(1/r) log det(Gamma)
            =-(1/(2r)) log det(Z^t P_s Z)=o(s^2).        (0.1)
```

There is an exact exterior formula, valid for every integral lift `Z`:

```text
det(Z^t P_s Z)
 = det([A_s^t Z]^t[A_s^t Z])/det(A_s A_s^t)
 = sum_I det([A_s^t Z]_I)^2 / det(A_s A_s^t),            (0.2)
```

where `|I|=N+r`.  Thus the missing inequality is precisely a lower bound
for the primitive Pluecker norm in the numerator relative to the jet Gram
denominator.  This makes the Fitting/Smith and HN-slope connection exact;
it does not by itself supply the required lower bound.

Using a saturated kernel basis and exact finite ellipsoid enumeration gives
global, not box-truncated, minima in ranks one and two for `s=2,3,4,5`.
They are compatible with an `exp(-c s^2)` obstruction at these tiny sizes,
but they neither establish `Theta(s^2)` nor rule out eventual `o(s^2)`.
The normalized slopes are nonmonotone between `s=4` and `s=5`, so fitting
an asymptotic constant would be unjustified.

```text
EXTERIOR_SCHUR_CAUCHY_BINET_IDENTITY:                PROVED
PRINCIPAL_MINOR_COMPLEMENT_SUM_OF_SQUARES:           PROVED
SATURATED_KERNEL_DUAL_GRAM_FORMULA:                  PROVED
RANK_ONE_SMALL_S_GLOBAL_MINIMA:                      CERTIFIED_S_2_TO_5
RANK_TWO_SMALL_S_GLOBAL_MINIMA:                      CERTIFIED_S_2_TO_5
CORANK_ONE_DUAL_FORMULA:                             PROVED
FULL_RANK_DETERMINANT_FORMULA:                       PROVED
EXP_MINUS_C_S2_UPPER_EVEN_SUBSEQUENCE:               PROVED
ALL_RANK_SLOPE_CONDITION:                            FALSE_BY_MINOR_RATIO_NOGO
PHASE_SPECIFIC_ENDPOINT_CVP_HEIGHT:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Kernel coordinates remove the large projector

Let the rows of `B_s in Z^(k by n)` be a saturated basis of
`Lambda_s=ker_Z A_s`, and put

```text
H_s=B_s B_s^t.                                         (1.1)
```

The basis of `Lambda_s^*=P_s Z^n` dual to the rows of `B_s` has Gram
matrix

```text
G_s=H_s^(-1).                                          (1.2)
```

Indeed, the dual vectors are the rows of `H_s^(-1)B_s`; their Gram matrix
is `H_s^(-1)`.  Hence an integer coefficient frame `U in Z^(r by k)` has

```text
det(Gram Gamma)=det(U G_s U^t).                        (1.3)
```

It is primitive exactly when the gcd of its `r` by `r` minors is one.
This is the correct finite test; merely asking that each row be primitive
is insufficient.

If `Delta_N(A_s)` is the maximal determinantal divisor, orthogonal
complement covolumes also give

```text
det H_s=det(A_s A_s^t)/Delta_N(A_s)^2.                 (1.4)
```

Thus the full-rank primitive sublattice is forced to be the whole dual
lattice and

```text
det(Gram Lambda_s^*)=1/det H_s.                        (1.5)
```

## 2. Exterior Schur identity

Put `C=[A_s^t Z]`.  Block Gaussian elimination of the Gram matrix gives

```text
det(C^t C)=det(A_s A_s^t) det(Z^t P_s Z).              (2.1)
```

Cauchy--Binet expands the left side as the sum of squares of all maximal
minors of `C`, proving (0.2).  In particular, for a coordinate frame
`Z=E_J`, `|J|=r`, Laplace expansion along the coordinate columns gives

```text
det(P_s[J,J])
 = 1/det(A_s A_s^t)
   sum_(I subset J^c, |I|=N) det(A_s[:,I])^2.          (2.2)
```

This positivity prevents cancellation for coordinate frames.  General
primitive frames still require a uniform lower bound on a structured sum
of squared mixed minors; integrality alone only gives the usually far too
weak numerator lower bound `>=1`.

There is also a lattice-extension interpretation.  Replacing the raw row
lattice of `A_s` by its saturation `R_sat`, and adjoining the lifts in
`Z`, orthogonal volume decomposition identifies (1.3) with the ratio

```text
covol(R_sat + <Z>)^2 / covol(R_sat)^2.                 (2.3)
```

So the desired HN bound is a hereditary primitive-extension estimate, not
a consequence of the total determinant alone.

## 3. Certified minima for `s=2,3,4,5`

Write `m_1(s)` for the minimum of `u^t G_s u` over nonzero integral `u`,
and `m_2(s)` for the minimum of `det(U G_s U^t)` over primitive rank-two
frames.  The exact values are:

| `s` | `k` | `m_1(s)` | `m_2(s)` | `det H_s` |
|---:|---:|---:|---:|---:|
| 2 | 2 | `2/5` | `1/5` | `5` |
| 3 | 5 | `13/396` | `1/198` | `24552` |
| 4 | 8 | `1362138/27663334769` | `4183/27663334769` | `71087614183585276928` |
| 5 | 13 | `123344897573525893/205393615369012508240800` | `39527972501273422707399670795800941/367853046079132408680022870453479402898940000` | `317825031812370401099539760071806204104684160000` |

These are globally certified as follows.  Exact `LDL^t` recursion enumerates
every integral vector in a rational ellipsoid.  Rank one is searched up to
the best coordinate-vector bound.  For rank two, let `D_0` be the best
coordinate-pair determinant and let `m_1` be the certified rank-one value.
A determinant-minimizing primitive plane admits a Gauss-reduced basis
`u,v` with

```text
q(u)<=q(v),  |<u,v>|<=q(u)/2,
det Gram(u,v)>=(3/4)q(u)q(v).                          (3.1)
```

Therefore

```text
q(v)<=4 D_0/(3 m_1).                                  (3.2)
```

Enumerating the exact ellipsoid (3.2), then retaining pairs whose `2` by
`2` minors have gcd one, is exhaustive.  No unreported coefficient cutoff
is used.

For comparison, the normalized slopes

```text
-log(m_r)/(2 r s^2)
```

are:

| `s` | rank 1 | rank 2 | corank 1 | full rank |
|---:|---:|---:|---:|---:|
| 2 | 0.114536 | 0.100590 | 0.114536 | 0.100590 |
| 3 | 0.189804 | 0.146896 | 0.121142 | 0.112317 |
| 4 | 0.309963 | 0.245384 | 0.186094 | 0.178556 |
| 5 | 0.286509 | 0.229539 | 0.170715 | 0.168274 |

The values are of constant order after division by `s^2` on this range,
which is a warning sign for the desired `o(s^2)` theorem.  Four tiny data
points are not an asymptotic theorem, and the decrease at `s=5` explicitly
rules out claiming a settled monotone trend.

Subsequent status: the independent two-confluent-minor argument turns this
warning into a theorem.  It proves an `exp(-c s^2)` upper bound along even
`s`, so the all-rank little-oh condition is false.  The table above remains
a finite exact audit, not the proof of that asymptotic no-go.

## 4. An exact corank-one reduction

A primitive rank-`k-1` sublattice of `Z^k` is the kernel of a primitive
covector `a`.  Jacobi's determinant identity gives

```text
det(Gram Gamma_a)=det(G_s) a^t G_s^(-1) a
                 =(a^t H_s a)/det H_s.                (4.1)
```

Thus the worst corank-one slope is exactly the shortest-vector problem in
the original kernel lattice.  The certified shortest squared lengths for
`s=2,3,4,5` are respectively

```text
2, 4, 56, 1042.                                       (4.2)
```

This is a genuine endpoint structural reduction: rank one in the dual,
rank one in the primal, and the total determinant control both ends of the
HN polygon.  The later rank-propagation audit proves that a middle rank can
exceed the rank-one bad slope by at most `(1/2)log r`, by Minkowski's first
theorem.  Thus the middle ranks do not contain an independent `s^2`-scale
obstruction; the still-unproved obstruction is the dual rank-one gap itself.

## 5. Consequence for the proof program

The next useful theorem cannot be just a better estimate for
`det H_s`.  In light of the subsequent Minkowski propagation result, it is
enough, and asymptotically equivalent, to control the rank-one Euclidean
minimum.  Plausible structured targets are:

1. a discrete Christoffel or confluent orthogonal-polynomial lower bound for
   the dual shortest-vector problem;
2. an arithmetic uncertainty principle for the distance from integral
   tables to the real confluent jet-code row space;
3. a structured Schur-complement lower bound in rank one, after which all
   exterior ranks follow with only a polynomial dimension loss.

Until that rank-one estimate is proved, the reverse-Minkowski route is an
exact sufficient framework with a sharply identified missing inequality,
not a proof of the AAC height bound or of Schanuel's conjecture.
