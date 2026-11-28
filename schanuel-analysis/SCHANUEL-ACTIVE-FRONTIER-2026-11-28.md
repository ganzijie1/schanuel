# Schanuel active frontier

Date: 2026-11-28

## 0. Status

Schanuel's conjecture is not proved.  The program has a reproducible source
of many Roy-small polynomials, exact integral endpoint models, and a viable
rank-`r` Archimedean determinant gain.  The present obstruction is to return
that gain on one primitive saturated T4/T2 determinant line.

```text
SOURCE OF MANY INDEPENDENT ROY-SMALL POLYNOMIALS:       PROVED
RANK-r ARCHIMEDEAN DETERMINANT GAIN:                    PROVED
ADAPTIVE SELECTED-PRIME ROW RANK:                       PROVED
FIXED PRESCRIBED-ROW GATE ON THIS ROUTE:                DELETED
UNNORMALIZED LITERAL SHARED-CONTACT BOUND:              FALSE
LITERAL FIXED-SCALAR SATURATION COMPARISON:             PROVED
ROY/T2 SCHUR-METRIC COMPARISON:                         OPEN
LABEL-COMPATIBLE CLEAN ANALYTIC OWNERSHIP:              OPEN
ACTUAL ROY-PLANE SMITH TRANSVERSALITY:                  OPEN
SAME-PLANE RELATIVE SMITH DIVISOR FORMULA:              PROVED
SAME-PLANE RELATIVE SMITH--SCHUR COVOLUME:              PROVED
SELECTED KERNEL EXTERIOR-CONTRACTION SECTION:           PROVED
SHORT INTEGRAL KERNEL BASIS NEEDED BY DET CONSUMER:     FALSE
NORMALIZED MIXED-DETERMINANT/SCHUR IDENTITY:            PROVED
CURRENT MARGINAL DATA FORCE SUBCRITICAL MIXED DET:      FALSE
BLOCK-TRIANGULAR SCHUR METRIC COVARIANCE:               PROVED
GLOBAL LABELLED ROY/WEIGHTED-T2 GRAM BRIDGE:            OPEN
SAME-LABEL TWO-THETA PAIRED-RANK EQUIVALENCE:           PROVED
FILTERED CLEAN/BOUNDARY COMMON-LABEL LEMMA:             PROVED
OVERCOMPLETE RETURN/NORMAL HERMITE PAIRS ON S_SHORT:    PROVED
FULL-POOL HERMITE TO CLEAN INTERTWINER:                 FALSE_BY_RANK
RANK-r FILTERED CLEAN/BOUNDARY SURVIVAL:                OPEN
ACTUAL SAME-LABEL PAIRED ROY FRAME:                     OPEN
ADJACENT IMAGE-LATTICE PLATEAU COMPILER:                PROVED
ADJACENT DETERMINANT-LINE EXTENSION BYPASS:              PROVED
CURRENT CHAIN RETAINS COMPLETE DEEP-KERNEL DETERMINANT: FALSE
INTRINSIC ADJACENT SCHUR--SMITH BOUND:                  OPEN
SHORT GRADED-CONTENT GENERATORS (VECTOR LEVEL):         OPEN
JET-KERNEL MAXIMUM PROJECTED SLOPE:                     OPEN
SHORT-RELATION OBSERVABILITY REDUCTION:                 PROVED
MIXED-FORNEY DETERMINANT SUFFICIENCY:                   PROVED
ACTIVE EXP-N MIXED-FORNEY CERTIFICATE:                  OPEN
DERIVATIVE/HAHN PLUECKER MONOTONICITY INITIAL RANGE:    PROVED
DISJOINT DERIVATIVE-WINDOW PLUECKER BOUND:              PROVED
HALF-RATE HERMITE CORE MONOTONICITY:                    OPEN
DEPTH-ONE HALF-RATE HERMITE MONOTONICITY:               PROVED
SCHANUEL PROVED:                                        FALSE
```

## 1. Exact remaining object

For independent Roy-small auxiliary polynomials

```text
P_1,...,P_r,                  r=N^(3/5+o(1)),
```

the complete observation map has an adaptive minor satisfying

```text
-log |det E_I(P_1,...,P_r)|
 >=r N^(27/20+o(1))-O(r log r).                       (1.1)
```

The gain exponent is `39/20`.  The selected-level derivative--conormal stack
has rank much larger than `r` on the Roy-short span.  One may therefore
choose an adaptive row-labelled set `I` and retain the exact factors
`p^(T-h)` on that same set at every place.  This removes the old need to
prove rank for a row set prescribed before the short vectors are known.

It does not prove analytic ownership.  For the same small set `I`, let `R_I`
be the truncation-boundary part and `L_I` the clean tail/readout part.  The
target relative-rank statement is

```text
rank((R_I,L_I)|S_short)=2r.                            (1.2)
```

It would yield an `r`-plane in `ker R_I` on which `L_I` has rank `r`, making
the selected finite factors and the Roy-small Archimedean determinant one
row-labelled section.  There is ample capacity (`2r=N^(3/5+o(1))` versus
clean packet size `N^(6/5+o(1))`), but dimension alone does not imply this
paired independence.

The literal origin kernel now supplies an exact model for this mechanism.
Its clean levels are the next-jet flag, and a multinode common-level design
turns the clean block into a Vandermonde that is a unit at every selected
label prime.  The corresponding clean/boundary `2q` minor exists in all
tested packets.  This positive statement stops at the ambient origin kernel:
general `TruncatedLogTailSurjectivity` and, decisively, the same paired rank
on the actual Roy-short span remain open.

The paired-rank obstruction now has a positive overcomplete formulation.
At `K` distinct return levels, take all `q=A+1` coefficient rows of the
value and first normal derivative.  Confluent Hermite interpolation gives
ambient rank `2qK`; restriction first to the origin kernel and then to the
actual short span leaves rank at least `2qK-T-C`.  For `k=qK` labelled
pairs, linear matroid parity has matching number at least `rho-k`, hence

```text
nu_pair>=qK-T-C.                                      (1.2a)
```

The active window `1/2<log_N K<3/5` makes the right side much larger than
`r`.  Thus actual `S_short` unconditionally contains `r` complete
return/normal Hermite pairs.  This is not yet (1.2): the product-formula
consumer uses the specific truncated-log clean/boundary rows.  An injective
intertwiner for the whole pool is impossible because its value half has rank
`qK`, whereas all actual clean rows factor through only the next `A` jets.
The viable interface would be a rank-`r` projection/survival theorem, but its
filtration anchor matters.  At the conservative corpus cutoff
`T_cons=floor(U/(2 log U))`, Cauchy integrality forces
`S_short subset Lambda_(T_cons+r)`, so the proposed next-jet block has rank
zero.  Thus the filtered `(NJ_r)+(BT_r)` route is false at that anchor, not
merely open.  After moving `T` to the intrinsic common-order edge, the clean
flag-drop statement is open.  At such an adaptive boundary, an overcomplete
pool of at least `B` distinct prime labels proves that boundary rank is
exactly `dim E_r(S_short intersect Lambda_(T+r))`; hence prime selection and
matroid intersection add no further loss, but this restricted-tail dimension
bound remains open.

For the different adjacent map `J_[T,T+q):F_T/F_(T+q)->Q^q`, rational
splitting is now explicit.  Its integral image index is the determinantal
divisor ratio `Delta_(T+q)/Delta_T`, so a unit integral right inverse is false
in general.  The known common-denominator inverse has log-height exponent
`27/20`, while the required individual-lift exponent is `1`.  The remaining
height theorem is therefore a redundancy-sensitive primitive small splitting,
not algebraic surjectivity.  This adjacent map is zero on `F_(T+q)` and hence
does not settle the truncated-log tail map above.

There is now a strict determinant/vector-level separation.  With the
orthogonal quotient metric, the intrinsic adjacent determinant is exactly

```text
covol(F_T/F_(T+q))
 =[Delta_(T+q)/Delta_T]
   sqrt(det(J_T J_T^t)/det(J_(T+q)J_(T+q)^t)).        (1.3a)
```

Equivalently it is the product of `g_s/sqrt(kappa_s)` over the graded
levels.  The Bost--Kunnemann affine extension distances `delta_s` cancel
identically after each lift is wedged with the complete deeper kernel.
Therefore a same-object consumer which is literally the full determinant
line may attack (1.3a) directly and must not charge `delta_s` again.
Individual short lifts and paired rank on the actual Roy-short space do not
follow: those vector-level tasks still require the distinguished
discriminant-class estimate.

The actual Roy -> T4 -> T2 consumer has now been traced through every emitted
map.  It retains a selected rank-`r` plane
`U subset S_short intersect ker R_I` and `det(L_I|U)`, not the complete
factor `det F_(T+q)`.  Hence the cancellation in (1.3a) is not directly
available to the current proof chain.  A legal full-determinant reroute must
also emit the full quotient analytic exterior map, the deep-kernel
determinant exact-sequence isometry, the integral index owner, based T4 and
weighted-T2 maps, and one common adelic section.  Otherwise the selected
section still needs `delta_s`-type control or an equivalent direct theorem.

For the actual selected determinant consumer, the former requirement to
construct a short integral basis of `U` has now been deleted.  Given `2r`
actual Roy-small integral columns `X`, put `A=R_I X`, `B=L_I X`.  Exterior
contraction of the coordinate volume by `wedge^r A`, divided by
`Delta_r(A)`, is the primitive coordinate generator of `det ker_Z A` and
satisfies

```text
(wedge^r B)(kappa_prim)=+/-det([A;B])/Delta_r(A).     (1.3b)
```

This stays on one determinant section and needs no affine covering.  If the
image section in the ambient Roy lattice has content `c_X`, the safe route
keeps that nonprimitive section; dividing by `c_X` must subtract
`v_p(c_X)` at every charged finite place.  The remaining analytic quantity
is the primitive boundary Pluecker norm times the clean exterior norm, or a
sharper direct normalized mixed-determinant bound, together with the metric
bridge.

That normalized quantity now has one exact same-object formula.  With
`H=X^t G_Roy X`, `A=R_I X`, `B=L_I X`, and `C_H` the conditional Schur
matrix of `B` after projecting away the `H`-row space of `A`,

```text
|det[A;B]|/Delta_r(A)
 =covol_H(ker_Z A) sqrt(det C_H).                    (1.3c)
```

This combines the primitive boundary norm and clean conditional angle; they
must not be bounded as unrelated costs.  A sharp same-marginals model keeps
the short frame, both separate row Grams, contents and ranks fixed while
changing (1.3c) from `1` to `H_0^r`.  Therefore current marginal Roy heights,
Cauchy--Binet/Hadamard, successive minima, or average Bost slopes cannot
prove a subcritical bound.  The missing analytic theorem is a direct
same-object conditional Schur/projected-slope estimate, or an equivalent
signed mixed-determinant bound.

The conditional factor is now separated exactly.  With
`Sigma_R=A H^(-1)A^t`, `Sigma_L=B H^(-1)B^t`, and
`W=A H^(-1)B^t`,

```text
det C_H=det(Sigma_L)
        det(I-Sigma_L^(-1)W^t Sigma_R^(-1)W).       (1.3d)
```

The last determinant is the canonical-correlation angle missing from all
marginal estimates.  On the first actual rank-three literal packet, no
diagonal source reorientation makes the maximal minors of `L`, `R`, or
`[R;L]` sign-regular; the conditional Gram is neither Toeplitz nor Hankel,
and it and its inverse have full rank-three Toeplitz displacement.  Thus
classical total positivity, scalar Toeplitz/Hankel theory, and a direct
Christoffel--Darboux formula do not supply (1.3d).

A sharp sufficient replacement is a controlled integral graph normal form

```text
[A;B]U=[A_0 A_1;0 B_1].                             (1.3e)
```

Then the normalized mixed determinant depends on `A_0`, `B_1`, and the
once-paid determinant/Smith cost of `U`, but not on the potentially huge
shear `A_1`.  Rational paired rank always gives an uncontrolled form of
(1.3e); constructing it integrally with subcritical height on the actual
Roy-short frame is open.

The literal endpoint forces a second change.  Integral four-face elimination
reduces it exactly to

```text
g_x Phi_q X.                                           (1.3)
```

If `Phi_q X` has rank `r` modulo `p`, then

```text
length_p((coker(g_x Phi_q X))_tors)=r v_p(g_x).         (1.4)
```

Thus the former unnormalized once-paid contact proposal is false.  On the
literal T4 determinant line the fixed conormal content can nevertheless be
divided out exactly: the finite shift `r v_p(g_x)` and the Archimedean factor
`|g_x|^r` cancel by the product formula.  The residual literal metric is the
transported Schur quotient after the integral unit pairs are removed.  What
remains open is identification of the Roy/weighted-T2 norm with that same
Schur-metrized line, retaining the selected row labels.

There is nevertheless no determinant-line cost from a flag-preserving block
shear.  If `G'=U^t G U` with `U=[[A,B],[0,D]]`, exact Schur covariance gives
`S_(G')=D^t S_G D`; the arbitrarily large off-diagonal block `B` disappears.
Moreover `sqrt(det(D^t S_G D))/Delta(D)=sqrt(det S_G)` for square integral
`D`.  On the rewritten fixed `B=5` packet, the absorbed extension direction
now gives an actual label-preserving diagram and transported weighted Gram;
the shear has zero determinant cost.  This fixed-packet success does not
construct the growing Roy/T2 map or its global weighted Gram.  Indeed, an
exact `B=14` scan finds no primitive joint target among all 364 bounded
elementary one-shear selectors, so that sparse fixed alphabet cannot be
extrapolated to all `B`.

For a DVR restriction `M`, let `K_j(M)` be the residual vectors that lift to
contact order at least `j`.  Smith theory gives the exact certificate

```text
length((coker M)_tors)=sum_(j>=1) dim K_j(M).           (1.5)
```

Hence residual corank at most `C` and Bockstein depth at most `d` imply
length at most `Cd`.  A contracting homotopy `dh+hd=p^d id` exists exactly
when `d` bounds the largest Smith exponent, so it is a certificate, not an
independent source of the bound.  The full `Phi_q` window has odd depth zero
and dyadic depth one, while arbitrary primitive source planes have unbounded
depth.  This must therefore be proved for the actual Roy lattice through its
projection to `source/ker(Phi_q)`.

## 2. Excluded shortcuts

The archive now contains exact counterexamples to the main generic
substitutes:

1. A saturated kernel need not have a short nonzero return; a relative last
   minimum is required.
2. Passing the Bezout degree threshold does not control Bezout height.
3. Exterior independence does not amortize a scalar contact divisor.
4. A shared target does not pay contact once: `pi I_r` has length `r`, and
   the actual literal T4 endpoint realizes this defect through `g_x Phi_q X`.
5. An ambient primitive matrix can restrict to `pi^e I_r` on a primitive
   saturated short plane, with length `er`.
6. Primitive Pluecker normalization of the full rectangular packet can erase
   the selected prime labels; the selected row-labelled minor must remain the
   owner.

These exclusions do not refute a primitive-saturated same-object theorem.
They specify what such a theorem must contain.

## 3. Numerical ledger

On the active schedule

```text
t0=6/5, t1=3/5, kappa=32/25, u=27/20, r=N^(3/5+o(1)),
```

the established or conditional exponents are:

| term | exponent |
|---|---:|
| rank-r Roy gain | `39/20` |
| coefficient exterior | `8/5` |
| largest previously booked linear cost | `47/25` |
| old unnormalized shared-contact target | `38/25` (invalidated) |
| conditional growing-system Shidlovsky cost | `9/5` |

The gain exceeds `47/25` by `7/100`, but this is not yet a closure ledger:
the metric comparison from Roy/T2 to the literal Schur line and the residual
Roy-plane Smith depth are unbounded.  The Shidlovsky entry
is conditional on both an explicit growing-system derivative bound
`c_2(B)=O(B^2)` and descent of the selected analytic minor to the same
integral T4 line.  Existing fixed-system theorems provide neither bridge.

## 4. Frontier-tool routing

The supplied analytic-number-theory and transcendence-theory catalogue has
been routed to the exact gates.

* Generalized Shidlovsky/Pade theory is the closest supplier of analytic
  rank, but currently lacks uniform growing-dimension constants and integral
  T4 descent.
* Harmonic analysis, large sieve, and restricted invertibility may prove the
  paired relative-rank statement, but do not control local Smith depth.
* Fitting ideals and Bockstein pages give the correct local integer
  certificate, but bounded contracting depth is equivalent to the missing
  Smith bound.
* Arakelov saturation exactly removes the fixed `g_x^r` on the literal
  Schur-metrized line; it does not identify a separately defined Roy/T2
  metric.
* Bost--Kunnemann extension theory types the adjacent jet lifting problem
  exactly: the intrinsic quotient metric, the saturated Smith index, and the
  distance from the orthogonal splitting to integral splittings are three
  separate charges.  The graded contents
  `g_s=Delta_(s+1)/Delta_s` form a divisibility chain, and one terminal seed
  plus its derivative orbit on each constant plateau gives an exact basis of
  the adjacent image lattice.  For each plateau end the shortest seed has
  exact squared norm `g_s^2/kappa_s+delta_s^2`.  No current bound makes this
  quantity subcritical uniformly at all required ends.
  Here `delta_s` is now identified with the shortest representative of one
  canonical class in `F_(s+1)^*/F_(s+1)`, with an explicit Gram-inverse
  phase and Poisson theta formula.  It is not a generic covering point.
  Primitive flags can still have unbounded distinguished-class distance, and
  the literal packet `(A,B,s)=(1,3,6)` has `delta_s^2=794`; active
  high-redundancy control remains open.
  Reverse Minkowski gives the strongest generic compiler now located:
  `mu(F_(s+1))` is at most a polylogarithmic factor times the maximum
  normalized determinant of all projected quotient lattices.  Hence the
  vector branch reduces to a same-lattice maximum projected-slope theorem
  together with the rank-one bound `g_s/sqrt(kappa_s)`; average
  Bombieri--Vaaler slope does not imply either worst-direction statement.
  Exact quotient duality sharpens this further: at logarithmic exponent
  scale the maximum over every projected rank is equivalent, within a
  polynomial factor, to the shortest vector of the dual jet-kernel lattice.
  The worst vector can be a dense confluent Pade direction rather than a
  coordinate projection or the full determinant.  The older square
  confluent-minor no-go does not refute the active redundant rectangle: its
  corresponding bad exponent is `N^(9/10+o(1))`, below the required
  `N^(1+o(1))` ceiling.  The rank-one upper bound remains open.
  It is now enough to prove the weaker short-shell observability statement:
  literal integral relations of norm at most `exp(N^(1+o(1)))` need only
  span the jet kernel over `Q`; they need not form an integral basis.  This
  gives `lambda_1(F^*)>=1/rho_obs(F)` and reduces the gate to finite
  block-Toeplitz observability.  The present estimates can still miss
  `N^(23/20+o(1))` additive channels.  A scalar high-order
  Newton/Krawtchouk breaker cannot repair this: preserving order `T` forces
  `(X-1)^r` and hence spectral degree at least `r`, while only
  `N^(3/5+o(1))` node degree is available.
  A finite sufficient certificate is now exact.  If `m=A+1` short integral
  polynomial rows form `U(x)` with `det U=c(x-1)^T` and row-degree sum `T`,
  all legal translates form a rational basis of every finite jet kernel.
  Equivalently, the mixed short shell must have top Fitting divisor
  `(x-1)^T` and one degree-`T` leading minor.  Existence of such a
  height-`exp(N^(1+o(1)))` active mixed-Forney certificate remains open.
* The intrinsic full adjacent determinant has a second exact formulation.
  With `H_s=det(J_s J_s^t)/Delta_s^2`, a positive integer primitive Pluecker
  energy, its squared ratio is `H_T/H_(T+q)`.  Low-rate monotonicity
  `H_(s+1)>=H_s` would give the determinant bound with no loss, while the
  weaker energy-drop bound `O((T^2/n) polylog n)` is already subcritical at
  exponent `9/10`.  Differentiation now proves the exact transfer
  `Q_s(A,B)>=Q_(s-1)(A-1,B)` for `Q_s=H_(s+1)/H_s`; the ordinary-value Hahn
  formula then proves `H_(s+1)>=H_s` for
  `s<=A+floor(B/2)`.  The active cutoff lies beyond that range.  Stronger
  disjoint-window additivity gives
  `Q_s(A,B)>=sum_h m_h^2 Q_(s-r_h)(a_h,B)` with nonzero integers `m_h`.
  Taking `a_*=ceil(2(s+1)/(B+1))-1` rigorously reduces the active problem to
  Hermite cores of rate at most `1/2`; at the active powers
  `a_*=N^(15/20+o(1))<A` and `N^(9/20+o(1))` disjoint windows are available.
  The complete depth-one half-rate theorem `Q_d(1,B)>=1` is now proved: the
  two one-layer windows have common index `d!/g_d(1,B)`, divisible by every
  prime at most `d`, and that primorial square dominates the terminal Hahn
  loss.  The uniform higher-depth inequality `Q_d(a,B)>=1` remains open.
* On the actual selected plane, the finite obstruction is now exact.  For
  `R,L:S_Z->Z^r`, `rank R=r`, `rank[R;L]=2r`,
  `[Z^r:L(ker_Z R)]=Delta_(2r)([R;L])/Delta_r(R)`.  With conditional Schur
  matrix `C`, the minimum-representative quotient covolume is this relative
  divisor divided by `sqrt(det C)`.  Thus Smith depth and Schur leverage
  must be booked together on one determinant line.  Exterior contraction
  now supplies that integral determinant section without individual short
  lifts; it still does not prove the actual paired frame, bound its mixed
  determinant, or identify the Roy metric with the literal T4/T2 metric.
* Two scalar theta values recover paired rank exactly only on the same
  labels and source: `rank[Q_theta0;Q_theta1]=rank[L;R]`.  The existing
  adaptive Gamma theorem supplies only `theta=1`, while complete-return
  levels change the row maps.  The exact missing same-label theorem is the
  matroid-parity condition `Omega_N(z)^r!=0` for
  `Omega_N=sum_i z_i(L_i wedge R_i)` on `S_short`.
  Overcomplete Hermite value/normal pairs now beat the short-space defect:
  `qK` labels give at least `qK-T-C` complete pairs.  A full-pool transport
  to `(L_i,R_i)` is rank-impossible.  The former filtered
  rank-`r` `(NJ_r)+(BT_r)` route is also impossible at the conservative
  origin cutoff because its clean block is zero.  A repaired version must
  re-anchor at the actual common-order edge, prove an `r`-step flag drop, and
  then prove `dim E_r(S_short intersect Lambda_(T+r))>=r`.  Once the latter
  holds, a pool of at least `B` distinct primes gives exact same-label
  selection with no additional matroid loss.
* Arithmetic Riemann--Roch could compute the adjacent determinant only after
  a based PD-jet direct-image model reproduces the literal jet lattice and
  Schur/Quillen metric anomaly; it would still control a sum of slopes, not
  the last minimum.
* Integral p-adic Hodge and prismatic/Nygaard methods become quantitative
  only after the Roy-selected literal cone is realized with its integral
  lattice and a bounded-width filtration.
* The optimized arithmetic-geometry catalogue refines that proposal to a
  `LiteralRoyBKFModification` whose HN polygon must equal the actual Smith
  polygon of `Phi_q|X_Roy`.  Such a modification and its Frobenius owner are
  not constructed, and it would not supply the real metric bridge by itself.
* Ax--Schanuel and o-minimality can exclude characteristic-zero structural
  rank drops but do not provide effective integer height or primitive
  content.
* Iwasawa/Newton methods become applicable only after constructing a
  stationary same-object transfer complex whose characteristic element owns
  these Smith lengths.
* Mahler systems and t-motives are design models for multiplicity
  amplification; no characteristic-zero transfer preserving `W=exp Z` and
  the product-formula owner is known.
* A balanced Mahler gauge removes a paired determinant shear but retains
  fixed-lattice projective spread `Theta(T)=N^(27/20+o(1))`.  Exact finite
  experiments also show that large improvements in real singular values can
  coexist with a plateau in integral lift height; after `A>=T+q-1`, widening
  the `Z` box is provably invisible to the adjacent quotient.
* Single explicit seed families do not close the vector-level gate.  A
  Newton/Stepanov monomial reaches order at most `A+B<T`, while the standard
  diagonal extremal Hermite--Pade seed has an unavoidable central-binomial
  coefficient with logarithmic height `Omega(T)`.  Any positive explicit
  construction must use multidirection integral cancellation in the
  underdetermined kernel.

## 5. Research assessment

The exact models and diagnostic toolchain are mature enough to reject false
closures quickly, but the proof chain still lacks a genuinely new theorem.
A reasonable internal planning assessment remains

```text
METHODOLOGY / DIAGNOSTIC TOOLCHAIN MATURITY:   about 70 percent
CURRENT PROOF-CHAIN COMPLETENESS:              about 25--35 percent
SUBJECTIVE CHANCE THIS CURRENT ROUTE CLOSES:   about 8--20 percent
```

These are not statistical probabilities.  The literal contact obstruction
removed one proposed closure mechanism; same-line Arakelov saturation
recovered its fixed scalar part, and adaptive selected-prime rank removed a
different gate.  Overcomplete parity compression and exact Schur covariance
remove the abstract pair-count and block-shear losses.  The risk is now
concentrated in constructing an adaptive boundary with rank-`r` flag drop
and restricted truncated-tail survival,
the same-object conditional Schur/mixed-determinant bound, and the global
Roy/weighted-T2 Gram comparison.  Individual short-kernel lifting is no
longer a gate for the actual determinant consumer.

## 6. Immediate decision tests

1. Is there a row-labelled `I`, `|I|=r`, for which `(R_I,L_I)` has rank
   `2r` on the actual Roy-short span, equivalently
   `Omega_N(z)^r!=0` for the same-label parity form?  Concretely, can the
   proved overcomplete return/normal Hermite pool retain a common rank-`r`
   set after the actual projections?  The conservative `(NJ_r)` formulation
   is now excluded; the replacement is an intrinsic/adaptive `r`-step flag
   drop followed by `dim E_r(S_short intersect Lambda_(T+r))>=r`.
2. Can the actual Roy/weighted-T2 norm be identified with the transported
   Schur metric on the literal saturated line, or can its determinant ratio
   be booked subcritically?
3. Does the actual Roy lattice project to `source/ker(Phi_q)` with
   subcritical relative divisor
   `Delta_(2r)([R_I;L_I])/Delta_r(R_I)` uniformly in `N`, or can the exact
   normalized mixed determinant be bounded directly through its exact
   conditional Schur identity (1.3c), with any ambient content charged
   adelically?
4. At every graded-content plateau end, is
   `log sqrt(g_s^2/kappa_s+delta_s^2)<=N^(1+o(1))` in the active anisotropic
   rectangle?
5. Can a new full-determinant consumer be constructed with all seven
   same-object fields in the consumer-trace audit, and can its intrinsic
   Pluecker-energy drop be bounded by proving the half-rate Hermite core
   inequality, or at least by `O((T^2/n) polylog n)`?
6. Do the translated short local relation spaces span the entire literal
   jet kernel over `Q` at height `exp(N^(1+o(1)))`, equivalently can a
   mixed-Forney/Fitting certificate with determinant `(x-1)^T` be emitted?

A positive answer to the first three and the applicable branch of Questions
4--5 makes product-formula closure the next gate.
Failure of the second question ends the current literal exterior route.

## 7. Direct supporting reports

* `MULTIAUXILIARY-EXTERIOR-CONTACT-AMORTIZATION-AUDIT.md`
* `T4-ADAPTIVE-PLUCKER-CHART-ADELIC-CLOSURE-AUDIT.md`
* `T4-LITERAL-MULTIAUXILIARY-LOCAL-SMITH-CONTACT-AUDIT.md`
* `ROY-SHORT-SPACE-CONTACT-BOCKSTEIN-FITTING-CRITERION.md`
* `T4-ROY-SELECTED-SAME-PLANE-RELATIVE-SMITH-METRIC-AUDIT.md`
* `T4-ORIGIN-JET-DUAL-SHORT-RELATION-OBSERVABILITY-AUDIT.md`
* `T4-ORIGIN-JET-DERIVATIVE-REDUNDANCY-HAHN-TRANSFER-AUDIT.md`
* `T4-HALF-RATE-HERMITE-CORE-DEPTH-ONE-PRIMORIAL-AUDIT.md`
* `T4-MULTISCALE-SHORT-SHELL-MIXED-FORNEY-DETERMINANT-AUDIT.md`
* `T4-ROY-SELECTED-EXTERIOR-KERNEL-CONTRACTION-BYPASS-AUDIT.md`
* `T4-ROY-SAME-LABEL-TWO-THETA-PAIRED-FRAME-AUDIT.md`
* `T4-ACTUAL-SAME-LABEL-FILTERED-MATROID-INTERSECTION-AUDIT.md`
* `T4-OVERCOMPLETE-HERMITE-PAIR-PARITY-COMPRESSION-AUDIT.md`
* `T4-NEXT-JET-RANK-FILTRATION-GAUGE-AFFINE-FIBRE-AUDIT.md`
* `T4-NEXT-JET-CONSTRAINED-DISCREPANCY-AUDIT.md`
* `T4-BT-R-TRUNCATED-LOG-TAIL-PRIME-POOL-RESTRICTION-AUDIT.md`
* `T4-ROY-SELECTED-PRIMITIVE-BOUNDARY-SCHUR-ENERGY-AUDIT.md`
* `T4-ROY-LITERAL-CONDITIONAL-SCHUR-STRUCTURE-AUDIT.md`
* `T4-ROY-LITERAL-T2-DETERMINANT-METRIC-BLOCK-SHEAR-AUDIT.md`
* `ANALYTIC-TRANSCENDENCE-FRONTIER-ROUTING-2026-11-28.md`
* `ARITHMETIC-ALGEBRAIC-GEOMETRY-FRONTIER-ROUTING-2026-11-28.md`
* `AAG-FEISHU-REV24-INCREMENTAL-GATE-AUDIT-2026-11-28.md`
* `AAG-MATURE-THEOREM-SUPPLIER-AUDIT-2026-11-28.md`
* `T4-ORIGIN-JET-ADJACENT-QUOTIENT-HEIGHT-AUDIT.md`
* `T4-ORIGIN-JET-GRADED-CONTENT-PLATEAU-THEOREM.md`
* `T4-ORIGIN-JET-MONOMIAL-SEED-EXTENSION-AUDIT.md`
* `T4-ORIGIN-JET-CYCLIC-DERIVATIVE-SPLITTING-AUDIT.md`
* `T4-MAHLER-BALANCED-GAUGE-FIXED-LATTICE-HEIGHT-AUDIT.md`
* `T4-ACTIVE-ADJACENT-PRIMITIVE-SMALL-SPLITTING-EXPERIMENT.md`
* `T4-ORIGIN-JET-GRADED-DISCRIMINANT-CLASS-DUALITY-AUDIT.md`
* `T4-ORIGIN-JET-EXPLICIT-SEED-FAMILY-BARRIER.md`
* `T4-ORIGIN-JET-DETERMINANT-LINE-EXTENSION-BYPASS.md`
* `T4-ACTUAL-ROY-DEEP-KERNEL-DETERMINANT-CONSUMER-TRACE-AUDIT.md`
* `T4-ORIGIN-JET-INTRINSIC-SCHUR-SMITH-RATIO-AUDIT.md`
* `T4-ORIGIN-JET-MAXIMUM-PROJECTED-SLOPE-DUALITY-EXPERIMENT.md`
* `T4-SHORT-GRADED-CONTENT-LITERATURE-SUPPLIER-AUDIT.md`
* `T4-SAME-OBJECT-ARAK-SATURATION-ACTUAL-METRIC-BRIDGE-AUDIT.md`
* `T4-PRIMITIVE-RESIDUAL-CONE-BOCKSTEIN-AUDIT.md`
* `T4-FILTERED-PAIRED-INITIAL-MINOR-ACTUAL-AUDIT.md`
* `SCHANUEL-SAME-LINE-CLOSURE-LEDGER-2026-11-28.md`
* `T4-DERIVATIVE-CONORMAL-EXTERIOR-CONTENT-AUDIT.md`
* `T4-BOUNDARY-ROY-ADELIC-QUOTIENT-BUNDLE-AUDIT.md`
* `ROY-ADJACENT-PRODUCT-FORMULA-CLOSURE-SPEC.md`
