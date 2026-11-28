# Raw jet lattice: primorial dual vector and failure of near-semistability

Date: 2026-11-28

## 0. Typed verdict

The current T4 Archimedean target is explicitly the saturated kernel of the
**raw derivative matrix**

```text
J[h;(i,j)]=(h)_i j^(h-i)                            (0.1)
```

inside the ordinary monomial coefficient lattice `Z^(m(B+1))`, with the
ordinary coefficient Euclidean norm.  The rank-one theta reduction likewise
declares `L` to be the saturated Euclidean jet-kernel lattice.  No subsequent
owner change replaces this particular target by a divided-power or weighted
coefficient lattice.

For that declared lattice, rank-one near-semistability is false.  Define

```text
ell(c)=sum_(j=0)^B j c_(0,j)
      =partial_X P_c(0,1).                          (0.2)
```

If `L=ker_Z J`, then every prime `p<T` divides `ell(L)`.  Write
`ell(L)=g Z`.  In the active stable range `ell` is nonzero on `L`, and

```text
prod_(p<T) p divides g.                             (0.3)
```

The orthogonal projection to `L_R` of the ambient coefficient vector of
`ell/g` is a nonzero element of `L^dual`.  Therefore

```text
lambda_1(L^dual)
 <= ||ell||_2/g
 <= (B+1)^(3/2) / prod_(p<T)p
 = exp(-Omega(T)).                                  (0.4)
```

Equivalently,

```text
lambda_rank(L)(L) >= g/||ell||_2=exp(Omega(T)).      (0.5)
```

At the active scale `T=N^(27/20+o(1))`, while
`log sigma=log(covol(L))/rank(L)=N^(9/10+o(1))` for the global
`B=N^(3/5+o(1))` box (and the allowed defect is `o(N)`).  Thus (0.4)
contradicts

```text
lambda_1(L^dual)>=sigma^(-1) exp(-o(N)).             (0.6)
```

The same functional closes the short-packet question negatively.  Spectral
translation preserves `ell` on the contact kernel, so translates of vectors
in `ker ell` never leave that hyperplane.  Any family whose translates span
the global kernel must contain a vector with `ell!=0`, and that vector has
logarithmic norm `Omega(T)`, not the target `o(N)` height.

```text
RAW_JET_TARGET_COORDINATES:                          ORDINARY_MONOMIAL_INTEGER
RAW_JET_TARGET_METRIC:                               COEFFICIENT_EUCLIDEAN
RAW_JET_MATRIX_NORMALIZATION:                        ORDINARY_DERIVATIVES
DIVIDED_POWER_OWNER_CHANGE_ON_CURRENT_TARGET:        FALSE
TRANSVERSE_IMAGE_PRIMORIAL_DIVISIBILITY:             PROVED
EXPLICIT_PRIMORIAL_DUAL_VECTOR:                      PROVED
ACTIVE_LAST_SUCCESSIVE_MINIMUM_LOG_LOWER:            Omega(T)
ACTIVE_DUAL_FIRST_MINIMUM_LOG_UPPER:                 -Omega(T)
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                  FALSE_FOR_DECLARED_RAW_LATTICE
ACTIVE_SHORT_PACKET_TOEPLITZ_CONTROLLABILITY:        FALSE_AT_TARGET_HEIGHT
CURRENT_RAW_LATTICE_ARCHIMEDEAN_ROUTE:               CLOSED
DIVIDED_WEIGHTED_REPLACEMENT_GATE:                   REQUIRES_NEW_OWNER_AND_METRIC_AUDIT
SCHANUEL_PROVED:                                     FALSE
```

## 1. Coordinate and metric audit

The relevant declarations are literal, not inferred:

1. `T4-MESOSCOPIC-LOCAL-PACKET-RATIONAL-SPAN-AUDIT.md` defines the
   `literal raw-derivative jet matrix` by (0.1), sets
   `V_W=ker_Z(J)`, and takes Euclidean successive minima and coefficient
   norms.
2. The same report identifies translation with multiplication by `X^s` in
   the ordinary polynomial coefficient rectangle and defines the global
   kernel dimension as `m(B+1)-T`.
3. `T4-UNIFORM-QUOTIENT-THETA-LOCAL-CLT-AUDIT.md` starts with the
   `saturated rank-d Euclidean jet-kernel lattice` and uses its ordinary
   Euclidean dual.

Divided powers occur elsewhere in the toolchain, but none of the cited
interfaces applies a diagonal factorial coordinate change to this `L` while
preserving both its integral owner and its metric.  The primorial theorem
therefore applies to the current gate exactly as typed.  A future replacement
by a divided-power lattice would be a new object and would require new
integrality, covolume, metric, finite-place, and same-owner proofs.

## 2. Prime-row congruence

For a prime `p<T`, row `p` of (0.1) satisfies

```text
(p)_i=0 mod p     for every i>=1,
j^p=j mod p.                                        (2.1)
```

The terms with `i>p` are already zero.  Hence

```text
row_p(J)=ell mod p.                                 (2.2)
```

For every `c in L`, `Jc=0`, so `ell(c)=0 mod p`.
Distinct primes are coprime, proving (0.3).

The augmented Hermite rank condition already established for the normal
coupler, specialized to one transverse row, shows `ell|L` is nonzero when

```text
m>1,  T<=(m-1)(B+1)+1.                              (2.3)
```

This is overwhelmingly satisfied by the active schedule.  Thus `g` is a
positive integer rather than the zero-image convention.

## 3. The explicit dual vector

Let `e_ell` be the ambient vector with entries `j` in coordinates `(0,j)`
and zero elsewhere.  Since `ell(L)=gZ`,

```text
<e_ell/g,c> is integral for every c in L.            (3.1)
```

Let `Pi_L` be orthogonal projection to `span_R L`.  Then

```text
y=Pi_L(e_ell/g) in L^dual.                          (3.2)
```

It is nonzero by (2.3), and projection cannot increase norm.  Since

```text
||e_ell||_2^2=sum_(j=0)^B j^2 <=(B+1)^3,            (3.3)
```

(0.4) follows.  Chebyshev's lower bound for the first Chebyshev function is
enough to turn the primorial into `exp(Omega(T))`.

For the primal formulation, `L intersect ker ell` has rank one less than
`L`.  Any `rank(L)` independent vectors therefore include a vector `c`
with `ell(c)!=0`, and

```text
g<=|ell(c)|<=||e_ell||_2 ||c||_2.                   (3.4)
```

This proves (0.5) directly, without invoking a transference constant.

## 4. Active exponent comparison

For the global box,

```text
m=N^(6/5+o(1)), B=N^(3/5+o(1)),
rank(L)=m(B+1)-T=N^(9/5+o(1)),
log covol(L)=N^(27/10+o(1)).                        (4.1)
```

Therefore

```text
log sigma=N^(9/10+o(1))=o(N),
T=N^(27/20+o(1)).                                   (4.2)
```

The proposed lower bound (0.6) has negative logarithm `o(T)`, whereas the
explicit dual vector has negative logarithm `Omega(T)`.  For all sufficiently
large `N`, both bounds cannot hold.  This is an actual asymptotic
counterexample to the declared gate, not merely a failure of a proof method.

## 5. Translation does not escape the hyperplane

If `P in L`, then `P(0,1)=0` because `T>=1`.  For every spectral shift,

```text
partial_X(X^s P)(0,1)
=s P(0,1)+partial_XP(0,1)
=ell(P).                                             (5.1)
```

Thus the complete translation orbit of `L intersect ker ell` remains in
`ker ell`.  Since `ell` is nonzero on the global kernel, such orbits cannot
span it.  A full Toeplitz packet must include an `ell`-active local vector,
whose norm is at least the right side of (0.5).  The earlier statement that
translation might avoid controlling the last local minimum is therefore
false for this explicit invariant quotient.

## 6. Consequence and replacement gate

This result closes only the current raw-coordinate lattice route.  It does
not disprove Schanuel's conjecture and does not exclude a genuinely different
adelic lattice.  A viable replacement must specify, on the same object:

```text
new integral coefficient owner;
new Archimedean metric and covolume;
new dual and theta identity;
finite-place return indices;
comparison with the Roy zero estimate.              (6.1)
```

A formal use of divided derivatives without this owner-and-metric package
does not evade (0.4), because it leaves the declared lattice unchanged.

## 7. Reproduction

Run

```powershell
python computations/check_t4_raw_jet_primorial_dual_nosemistability.py
```

The checker verifies report-interface markers, prime-row congruences,
nonzero augmented rank, shift invariance, a literal projected dual vector,
and the active exponent separation.
