# Origin-jet explicit seed family barrier

Date: 2026-11-28

## 0. Verdict

Two natural explicit constructions do not prove
`ShortGradedContentGenerators` in the active rectangle.

First, in the unimodular Newton coordinates

```text
X=Z,  Y=W-1,
```

one has

```text
j_k(X^iY^m)=(k)_i m! S(k-i,m).                     (0.1)
```

In particular `X^iY^m` has exact origin order `i+m` and first jet
`(i+m)!`.  Every single factorized Stepanov monomial in the prescribed box
has order at most `A+B`.  Since on the active schedule

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)),
T=N^(27/20+o(1)),                                   (0.2)
```

this family does not even reach the plateau window near `T`.

Second, the standard diagonal extremal Hermite--Pade seed reaches the
required order, but has intrinsically supercritical coefficient height.
Put `q=A+1`, take the consecutive spectral nodes `0,...,C`, and set

```text
Q(x)=product_(j=0)^C (x-j)^q,  D=q(C+1),  s=D-1.   (0.3)
```

The partial fractions of `1/Q(x)` give the unique rational vector `K` in
the full `q` by `C+1` coefficient box satisfying

```text
J_s K=0,                 j_s(K)=1.                  (0.4)
```

For the coefficient of `Z^(q-1)W^j`, its partial-fraction formula gives

```text
K_(q-1,j)=(-1)^(q(C-j)) /
           [(q-1)! (j!(C-j)!)^q].                  (0.5)
```

Consequently, with `h=floor(C/2)`,

```text
|K_(q-1,h)/K_(q-1,0)|=binom(C,h)^q.                (0.6)
```

The ratio survives every rational rescaling.  Hence every integral
rescaling of `K`, primitive or not, obeys

```text
H(K)>=binom(C,floor(C/2))^q,
log H(K)>=q(C log 2-O(log(C+1))).                   (0.7)
```

Choosing the smallest consecutive-node diagonal packet capable of order
`T` has `C=T/(A+1)+O(1)=N^(3/20+o(1))`.  Thus (0.7) is

```text
log H(K)=Omega(T)=N^(27/20+o(1)),                  (0.8)
```

not `N^(1+o(1))`.  This lower bound applies equally to the usual
barycentric/Christoffel presentation of this same extremal vector; changing
its normalization cannot remove it.

These results do not prove that every explicit seed is large.  They show
that a successful construction must use the large underdetermined kernel
and an integral combination of several Hermite--Pade directions.  A single
Newton factor, a single diagonal extremal remainder, or its real
Christoffel normalization is insufficient.  The unresolved object remains
the affine closest-vector cancellation among those directions.

```text
NEWTON_STIRLING_JET_FORMULA:                       PROVED
SINGLE_STEPANOV_FACTOR_REACHES_ACTIVE_ORDER:       FALSE
DIAGONAL_HP_BARYCENTRIC_SEED_HEIGHT_LOWER_BOUND:   PROVED
DIAGONAL_HP_ACTIVE_LOG_HEIGHT_EXPONENT:            27/20
DIAGONAL_HP_PROVES_SHORT_GRADED_GENERATOR:          FALSE
MULTIDIRECTION_INTEGRAL_CANCELLATION:              OPEN
SHORT_GRADED_CONTENT_GENERATORS:                   OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Newton coordinates and the factorized-order ceiling

The change from `1,W,...,W^B` to `1,Y,...,Y^B`, `Y=W-1`, is unitriangular
over `Z`; it does not change the coefficient lattice.  Along
`(Z,W)=(z,exp z)`,

```text
X^iY^m=z^i(exp z-1)^m.
```

The exponential generating function for Stirling numbers is

```text
(exp z-1)^m=m! sum_(n>=m) S(n,m) z^n/n!.
```

Taking the `k`-th derivative proves (0.1).  The first nonzero term occurs
at `k=i+m` and equals `(i+m)!`.  The box restrictions `i<=A,m<=B`
therefore give the exact ceiling `i+m<=A+B`.  Equation (0.2) makes this a
power-sized order deficit, not a logarithmic loss.

This also explains why the easy seed has the wrong content even below the
ceiling: its first jet is `s!`, whereas the graded generator is the usually
much smaller integer `g_s`.  Reaching `g_s` requires cancellation between
different Newton weights.

## 2. The diagonal Hermite--Pade seed

For `0<=j<=C`, expand

```text
1/Q(x)=sum_(j=0)^C sum_(i=0)^(q-1)
         K_(i,j)/(x-j)^(i+1).                      (2.1)
```

The residue identity at infinity gives

```text
sum_(i,j) K_(i,j) z^i exp(jz)=z^(D-1)/(D-1)!+O(z^D).
                                                               (2.2)
```

Equivalently, its ordinary jets are zero below `D-1` and one at `D-1`,
which is (0.4).  This is the standard type-I diagonal extremal vector and
also the terminal column of the inverse confluent Vandermonde matrix.

The coefficient of the highest pole at `j` is obtained without any
differentiation:

```text
K_(q-1,j)=1/[(q-1)! product_(l!=j)(j-l)^q].         (2.3)
```

Since

```text
product_(l!=j)(j-l)=(-1)^(C-j)j!(C-j)!,            (2.4)
```

(2.3) proves (0.5) and (0.6).  If `lambda K` is integral, its endpoint
coefficient `lambda K_(q-1,0)` is a nonzero integer.  The central
coefficient is larger by the integer ratio in (0.6), proving (0.7).  No
estimate for the other partial-fraction coefficients is needed.

The elementary central-binomial estimate

```text
binom(C,floor(C/2))>=2^C/(C+1)                     (2.5)
```

gives the displayed logarithmic lower bound.  With `q=A+1` and
`q(C+1)=T+O(A)`, its main order is `qC=T+O(A+T/C)`.  On (0.2),
`C=N^(3/20+o(1))` and all errors are lower order, proving (0.8).

## 3. What this excludes and what remains

The lower bound is for the canonical one-dimensional *maximal-order*
Hermite--Pade line.  The actual plateau problem is deliberately far from
one-dimensional: the full active box has `(A+1)(B+1)` coefficients while
only about `T` jets are imposed.  Therefore (0.8) is not a lower bound for
the shortest element of the affine lattice

```text
{P in F_s:j_s(P)=g_s}.                              (3.1)
```

Rather, it proves that classical perfectness plus the diagonal remainder
does not select the needed short element.  A viable construction must mix
many residue directions before clearing denominators, so that their
central binomial profiles cancel integrally while the marked jet remains
`g_s`.  This is precisely the affine extension distance `delta_s` in the
rank-one formula

```text
H_s^2=g_s^2/kappa_s+delta_s^2.
```

Newton/integer-valued-polynomial methods may still organize that
multidirection cancellation; the single-basis-vector versions audited here
cannot supply it.

## 4. Reproduction

Run

```powershell
python computations/check_t4_origin_jet_explicit_seed_family_barrier.py
```

The checker verifies the Stirling jet identity, the exact confluent
Vandermonde inverse vector, formula (0.6), the integral height lower bound,
and the active exponent arithmetic.
