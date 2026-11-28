# Arithmetic-algebraic-geometry frontier routing

Date: 2026-11-28

## 0. Scope and verdict

This note routes the updated arithmetic-algebraic-geometry catalogue to the
three active Schanuel gates.  Its strongest immediate contribution is not a
new source of transcendence.  It is a coordinate-free adelic identity that
removes the fixed conormal content `g_x^r` without pretending that its local
Smith length is bounded.

```text
FILTERED PAIRED INITIAL-MINOR CRITERION:          PROVED
LITERAL ORIGIN-KERNEL PAIRED MINOR:               PROVED IN TESTED PACKETS
MULTINODE SAME-LEVEL VANDERMONDE UNIT DESIGN:      PROVED
ROY-SHORT PAIRED INITIAL MINOR:                    OPEN
SAME-OBJECT ARAKELOV SATURATION IDENTITY:         PROVED
FIXED SCALAR CONTENT CANCELS ADELICALLY:          PROVED
LITERAL T4 USES THAT SAME SATURATED LINE:          PROVED
ROY/T2 METRIC USES THE LITERAL SCHUR LINE:         OPEN
RESIDUAL HOMOTOPY IFF SMITH DEPTH IS BOUNDED:      PROVED
ARBITRARY PRIMITIVE-PLANE SMITH DEPTH IS BOUNDED:  FALSE
ACTUAL ROY-PLANE SMITH TRANSVERSALITY:             OPEN
PRISMATIC REALIZATION OF THE LITERAL T4 CONE:     NOT CONSTRUCTED
TAYLOR--WILES DATA FOR THE T4 CONE:               ABSENT
CONDENSED REPACKAGING SHORTENS SMITH DEPTH:       FALSE
SOLID EXTERIOR/COMPLETION EXACTNESS INTERFACE:     NOT CONSTRUCTED
DERIVED T4 OBSTRUCTION CLASS:                      NOT COMPUTED
ARAKELOV FULL-2r ADELIC LEDGER:                    PARTIALLY CONSTRUCTED
SCHANUEL PROVED:                                  FALSE
```

### Updated catalogue routing: three literal interfaces

The expanded catalogue sharpens three routes, but none is an automatic
inequality.

1. **Arakelov/Hermitian determinant line.**  The selected-prime two-channel
   map and the complete `2r` repeated-line return now live on one explicit
   adelic determinant line.  Arithmetic intersection, determinant of
   cohomology, or Bost slopes are relevant only if they bound the complex
   norm of this same `A_fin`; an average slope on a reselected quotient is
   insufficient.
2. **Solid/condensed completion.**  Solid tensor products may provide a
   clean exact category in which completion commutes with the required top
   exterior and mapping cone.  The needed theorem is an explicit
   comparison proving that the integral lattice, saturation indices, and
   determinant norm are unchanged.  Condensed repackaging alone cannot
   reduce a Smith exponent or create Roy smallness.
3. **Derived/prismatic obstruction bookkeeping.**  The cotangent complex
   can package the missing `J_1,J_2,J_3` lifts as an obstruction class, and
   a prismatic or syntomic realization could compare finite and filtered
   realizations.  This becomes useful only after constructing the literal
   T4 object and proving the obstruction vanishes with a subcritical height
   bound.  No such realization is currently emitted.

Coleman/Chabauty, Langlands/Shtuka, and unlikely-intersection machinery do
not presently act on the required coefficient determinant.  They remain
conditional routes until a concrete functor sends the derivative orbit and
its four-face complex to their native geometric objects while preserving
the selected labels and metrics.

## 1. Paired analytic ownership and multilevel theta

For one adaptive row-labelled set `I`, write `R_I` for the boundary packet
and `L_I` for the clean tail/readout packet.  The exact rank gate is

```text
rank(L_I|ker R_I)
 =rank([R_I;L_I])-rank(R_I)=r.                      (1.1)
```

The derived intersection of the two linear zero loci only restates (1.1)
unless it supplies an effective transverse degeneration.  A directly useful
version is the following filtered lemma.

### FilteredPairedInitialMinor

Let a filtered short space contain vectors
`a_1,...,a_r,b_1,...,b_r`.  Suppose that, in compatible filtered bases, the
paired matrix has blocks

```text
             a       b
R_I        A_0     higher
L_I       higher    D_0,                              (1.2)
```

where `det gr(A_0)` and `det gr(D_0)` are nonzero and every term using an
off-diagonal block has strictly larger filtration degree.  Then the initial
term of the `2r` minor is

```text
in det([R_I;L_I])=det(gr A_0) det(gr D_0),            (1.3)
```

so the paired map has rank `2r`.  If the two initial determinants are units
over a DVR, the minor is primitive there.

This is the precise possible use of multilevel theta: different theta levels
must create disjoint leading pivots for `R_I` and `L_I`; merely increasing
multiplicity or packet size is insufficient.  The certificate is an explicit
initial minor or, equivalently, Tor-independence of the two linear Koszul
quotients.  It must also retain Roy-small integral vectors with coefficient
loss `o(N^u)`.

The literal packet now gives a sharper design.  On the full saturated origin
kernel the clean rows `h=1,...,q` are triangularly equivalent to the next `q`
origin jets, and exact clean/boundary block minors exist in every tested
packet.  Using one node for all levels is locally nonprimitive: at a labelled
prime `p` its clean determinant contains `p^(q(q-1)/2)`.  Taking `q` distinct
short-interval prime nodes and the common level `h=q` replaces this factor by
a Vandermonde which is a unit at every selected label prime.  The remaining
algebraic statement is `TruncatedLogTailSurjectivity` for the literal tail
map; it is full rank in the tested packets but open in general.  More
importantly, none of these calculations proves the same paired rank after
restriction to the actual Roy-short space.

The adjacent origin-jet quotient is now separated from that tail map.  The
minimal boundary-box Hermite inverse gives a common-denominator rational
right inverse for

```text
J_[T,T+q):F_T/F_(T+q) -> Q^q,                       (1.4)
```

and return to the ordinary monomial lattice costs one extra `(m-1)!`, where
`m=ceil((T+q)/(B+1))`.  Its integral image index is exactly

```text
Delta_(T+q)(J_(T+q))/Delta_T(J_T).                  (1.5)
```

Thus rational algebraic splitting is proved and a unit integral right inverse
is false in general.  The available splitting has log height
`N^(27/20+o(1))`; the active individual-lift target is `N^(1+o(1))`.
`ActiveAdjacentPrimitiveSmallSplitting` is therefore still open.  This does
not imply `TruncatedLogTailSurjectivity`, because (1.4) vanishes on
`F_(T+q)`, precisely where the truncated-log boundary map is defined.

The integral assembly of (1.4) can now be made exact.  Put

```text
g_s=Delta_(s+1)(J_(s+1))/Delta_s(J_s).
```

The derivation `D=partial_Z+W partial_W` proves `g_s|g_(s+1)`.  On every
constant plateau, one generator at the terminal level and its derivative
orbit form an exact basis of that block of the adjacent image lattice.
Concatenating the plateau orbits gives an exact image-lattice basis, although
not necessarily diagonal Smith coordinates.  Hence the remaining height
problem is rank one at the plateau ends

```text
S={s<T+q-1:g_s!=g_(s+1)} union {T+q-1}.              (1.6)
```

For `s in S`, let `Pi_s` be the real orthogonal projector onto `ker J_s`,
`kappa_s=j_s Pi_s j_s^t`, and let `delta_s` be the distance from the real
orthogonal lift of `g_s` to the integral splitting torsor.  The shortest
required seed has the exact norm

```text
H_s^2=g_s^2/kappa_s+delta_s^2.                       (1.7)
```

Thus `ActiveAdjacentPrimitiveSmallSplitting` reduces to bounding (1.7) by
`exp(2N^(1+o(1)))` at all plateau ends.  This is the precise
Bost--Kunnemann extension inequality that is still missing.

That reduction is necessary only for a vector-level splitting.  If the
downstream consumer retains the complete deeper-kernel determinant and the
orthogonal quotient metric, determinant functor multiplicativity removes the
extension class exactly:

```text
covol(F_T/F_(T+q))
 =product_(s=T)^(T+q-1) g_s/sqrt(kappa_s)
 =[Delta_(T+q)/Delta_T]
   sqrt(det(J_TJ_T^t)/det(J_(T+q)J_(T+q)^t)).        (1.8)
```

No `delta_s` occurs in (1.8).  Arithmetic Riemann--Roch, Arakelov slopes,
and determinant-of-cohomology should therefore target (1.8) directly when
their output feeds the same full exterior line.  The affine extension
distance must still be retained for individually short lifts, a standalone
short quotient plane, or paired ownership on the actual Roy-short space.
Using (1.8) in those vector-level settings would be invalid.

For the latter branch, the torsor is now more specific than a generic CVP.
At each plateau end it is one canonical discriminant class in
`F_(s+1)^*/F_(s+1)`; its character is an explicit rational Gram-inverse
phase and Poisson summation gives an exact phased theta formula.  This opens
a target-class theta route, but neither primitivity nor the discriminant
order bounds its minimum.  A literal small packet already has a nontrivial
half-kernel class with squared distance `794`.

For a worst-class upper bound, the strongest audited generic compiler is the
reverse Minkowski theorem.  Up to a polylogarithmic factor it bounds the
covering radius by

```text
mu_det(F_(s+1))
 =max_W sqrt(dim W^perp)
          det(pi_(W^perp)F_(s+1))^(1/dim W^perp).    (1.9)
```

Thus the vector branch would close from a same-lattice maximum
projected-slope bound for (1.9), together with a bound for
`g_s/sqrt(kappa_s)`.  This is narrower than arbitrary affine CVP but
strictly stronger than an average Arakelov degree or a homogeneous Siegel
lemma.

Two proposed Archimedean shortcuts have also been separated.  A balanced
Mahler gauge cancels paired determinant shear but leaves projective endpoint
spread `Theta(T)=N^(27/20+o(1))` in the fixed ordinary lattice.  In exact
small packets, real singular values can improve by six orders of magnitude
while the best certified integral lift height plateaus.  Moreover, once
`A>=T+q-1`, new `Z`-columns lie in both jet kernels, so no further widening
in `A` can improve even the true quotient optimum.  The remaining task is
therefore an anisotropic integral covering/extension bound, not Euclidean
conditioning alone.

## 2. The fixed conormal factor is an exact adelic owner

Let `A` be a DVR, `E,F` finite free, and let

```text
phi=g psi:E -> F                                      (2.1)
```

have rank `r` over the fraction field.  Both maps have the same rational
image, so put

```text
Lambda=im(phi_K) intersect F=im(psi_K) intersect F.   (2.2)
```

Smith form, or multiplication of the determinant section by `g^r`, gives
the exact local identity

```text
length_A(Lambda/im phi)
 =r v_A(g)+length_A(Lambda/im psi).                   (2.3)
```

On the same Archimedean determinant line, for every source exterior `omega`,

```text
||wedge^r phi(omega)||
 =|g|^r ||wedge^r psi(omega)||.                       (2.4)
```

For global rational `g`, the sum of the changes in (2.3) and (2.4) is zero
by the product formula.  Therefore the literal endpoint result

```text
D_T4,X ~ I_(8m) direct_sum g_x Phi_q X               (2.5)
```

does not require a false bound on `r v_p(g_x)`.  Fixed conormal content can
be divided out exactly, provided this is done on one predeclared adelic
determinant line.

Call this statement `SameObjectArakelovSaturationIdentity`.  Applying it to
T4 still requires four checks:

1. `phi` and `psi` retain the same row-labelled `I`;
2. both saturations occur inside the same rational image in the literal T4
   target;
3. the Roy and weighted T2 norms are induced from that determinant line, or
   the determinant of their comparison map is booked exactly;
4. no minor, quotient, or metric is reselected after division by `g_x`.

For the literal T4 reduction the first two items are now proved: after its
eight integral unit pairs are split, the residual metric is the transported
Schur quotient, and `Phi_q X` and `g_x Phi_q X` have the same rational image
and saturation in that one literal target.  The third item is the present
hard bridge.  Thus `g_x^r` is no longer an unexplained contact loss, but the
Roy/T2 metric comparison is not thereby proved.

## 3. Derived determinant interpretation

If the contact is a regular Cartier/lci intersection, the two-term literal
T4 complex `C_I` should admit a determinant triangle of the form

```text
det C_I
  = det C_I^prim tensor det(I/I^2)^(tensor r).        (3.1)
```

Equation (3.1) is a geometric owner for the scalar factor in (2.3).  It is
useful only if its integral models and Archimedean metrics are the literal
ones.  Non-lci embedded torsion or a different T2 quotient can add a residual
determinant and an adjacent Pluecker ratio.  Derived language does not make
those terms vanish.

Consequently the next construction target is
`LciContactDeterminantTriangle`, not a general appeal to a cotangent complex.

## 4. Residual contact after saturation

After removing fixed conormal content, let

```text
C_I^prim=[E --psi--> F]                               (4.1)
```

be the same based perfect cone.  Its residual Fitting divisor is measured by
the Bockstein filtration:

```text
length H^1(C_I^prim)_tors=sum_(j>=1) dim K_j.          (4.2)
```

A contracting homotopy on the residual torsion cone is an exact reformulation,
not an independent shortcut.  If

```text
d h+h d=p^d id,                                       (4.3)
```

then `p^d` kills its torsion.  Conversely, Smith coordinates construct such
an `h` exactly when `d` is at least the largest Smith exponent.  Together with
`dim H^1(C_I^prim/p)<=C`, this gives

```text
length H^1(C_I^prim)_tors<=C d.                       (4.4)
```

For the full `Phi_q` window the residual odd-primary depth is zero and the
dyadic depth is one.  This does not descend to an arbitrary primitive source
plane: already for `q=1`, primitive rank-one planes can have any prescribed
Smith depth.  The exact remaining local theorem is therefore
`RoyKernelTransversality`: the actual Roy lattice must project to
`source/ker(Phi_q)` with subcritical Smith exponents.

Integral p-adic Hodge or prismatic theory would help only after realizing
the literal saturated cone as a genuine log-prismatic or syntomic perfect
complex, proving bounded Nygaard width and a Frobenius slope gap, and showing
that comparison preserves its literal lattice.  Finite cohomological
amplitude alone does not bound torsion exponent.

Taylor--Wiles patching currently has no deformation ring, Hecke action,
level tower, or control theorem attached to the T4 cone.  Even freeness of a
hypothetical patched module would not prevent deep specialization without a
transverse regular sequence.  Condensed/solid completion preserves the
finite free matrix, its Fitting ideals and its Smith exponents; it improves
bookkeeping for inverse limits but cannot shorten Bockstein depth.

## 5. Immediate program

The updated catalogue yields four exact tasks, in order:

1. Decide which adjacent consumer is actually retained.  For a full
   determinant-line consumer, bound the intrinsic Schur--Smith ratio (1.8).
   For a vector-level consumer, prove `ShortGradedContentGenerators` by
   bounding the distinguished discriminant-class theta minimum in (1.7).
2. Prove the same-label matroid-parity condition
   `Omega_N(z)^r!=0`, `Omega_N=sum_i z_i(L_i wedge R_i)`, on the actual
   Roy-short space.  Overcomplete value/normal Hermite pairs now give at
   least `qK-T-C` complete labels on that actual space when
   `qK>T+C`.  A full-pool intertwiner to the clean rows is impossible by
   their rank-`A` cap.  The former filtered `(NJ_r)+(BT_r)` target cannot use
   the conservative origin cutoff: Cauchy integrality makes its clean block
   identically zero.  It must first re-anchor at the intrinsic common-order
   edge and prove an `r`-step flag drop.  At such an anchor the boundary half
   reduces exactly to
   `dim E_r(S_short intersect Lambda_(T+r))>=r`; a pool of at least `B`
   distinct primes then solves same-label selection with no further loss.
3. Build the metrized `LciContactDeterminantTriangle` and verify that the
   literal Roy/T2 comparison realizes equations (2.3)--(2.4) with `g=g_x`.
4. On the resulting `2r` Roy-small frame, use primitive exterior contraction
   and prove a subcritical normalized mixed-determinant/Schur bound.  No
   short integral kernel basis is required by the determinant consumer; any
   ambient source content must either be retained or charged at every place.

The selected-plane Smith target in item 4 is now canonical.  For the paired
maps `R,L` on the based Roy-short lattice its exact index is

```text
[Z^r:L(ker_Z R)]=Delta_(2r)([R;L])/Delta_r(R).
```

With the conditional Schur matrix `C`, the same-plane quotient covolume is
this index divided by `sqrt(det C)`.  Consequently the finite divisor and
the Archimedean Schur leverage should be estimated as one combined degree;
restricted invertibility or a large real minor alone cannot bound it.
Exterior contraction now supplies an exact integral determinant section and
deletes the integral-lift covering-radius clause for this consumer.  The
primitive boundary Pluecker/mixed determinant and Roy-to-literal metric
transport remain independent clauses.

The primitive boundary and conditional clean terms now combine exactly:

```text
|det[R_I X;L_I X]|/Delta_r(R_I X)
 =covol_H(ker_Z(R_I X)) sqrt(det C_H).
```

A sharp same-marginals countermodel shows that present separate height,
content, rank and Gram data do not bound this quantity.  Average Bost slopes
and Hadamard estimates therefore cannot replace an actual projected-slope or
signed mixed-determinant theorem.  Conversely, flag-preserving block shears
have zero Schur determinant cost, and a square Smith index cancels exactly
against its pulled-back Gram determinant.  The rewritten fixed `B=5`
comparison now realizes this once-payment with label ownership and its
transported weighted Gram; the global growing Roy/weighted-T2 map and Gram
remain open.

The remaining angle is now the exact canonical-correlation factor

```text
det(I-Sigma_L^(-1)W^t Sigma_R^(-1)W).
```

An actual rank-three literal packet rules out diagonal sign-regularity,
Toeplitz/Hankel structure, and low Toeplitz displacement for the conditional
Gram, so total positivity and scalar Christoffel--Darboux do not directly
bound it.  A controlled integral graph normal form
`[A;B]U=[A_0 A_1;0 B_1]` is sufficient and deletes `A_1` exactly, but no
subcritical integral `U` has been constructed on the Roy-short frame.  The
rewritten `B=5` packet does have a label-preserving weighted bridge; an exact
`B=14` scan refutes extension by any of 364 bounded elementary one-shear
selectors, leaving the growing bridge open.

Arakelov geometry closes the bookkeeping of the fixed scalar factor.  It
does not yet close the metric bridge or the residual contact theorem.

## 6. Routing the optimized catalogue

The revised catalogue sharpens the triage rather than changing the proof
status.  A subsequent filtration audit changes one proposed interface: at
the conservative origin cutoff the next-jet block is zero, so no BKF,
Selmer, discrepancy, or patching language can make that particular block
transverse.  These tools can only be applied after constructing an
intrinsic/adaptive boundary object.

| catalogue family | exact possible contribution | current status |
|---|---|---|
| Arakelov/Hermitian bundles | metrize the one saturated determinant line and apply the product formula | literal T4 scalar closed; Roy/T2 Schur metric bridge open |
| integral p-adic Hodge, `A_inf`, prismatic/Nygaard | bound integral torsion depth through a genuine filtered realization | no realization of the Roy-selected literal cone |
| derived intersections/cotangent complexes | own the conormal determinant and expose non-transverse Tor | useful typing; no quantitative Roy transversality yet |
| Taylor--Wiles patching | kill an obstruction through auxiliary primes and a transverse regular sequence | deformation ring, Hecke action and control tower absent |
| condensed/solid mathematics | make limits and completed tensor products exact | preserves the finite matrix and its Smith exponents |
| Ax--Schanuel/o-minimality | exclude characteristic-zero structural rank drop | no integral unit minor or height bound |
| Langlands, Shtuka, motives | supply compatible realizations when a geometric object already exists | no object matching the present exponential auxiliary packet |
| Chabauty/anabelian methods | constrain rational points through Selmer or fundamental-group data | no direct owner for the active determinant gate |

Revision 24 makes three narrower object-level interfaces worth retaining.

1. `AdjacentJetExtensionEstimate` metrizes
   `0 -> F_(T+q) -> F_T -> Q' -> 0` as a Bost--Kunnemann Hermitian
   extension.  A short lift requires simultaneous control of the intrinsic
   metric of `Q'`, the finite index `Q_sat/Q'`, and the distance of the real
   orthogonal splitting from integral splittings.  Average Bost slope alone
   controls none of these three worst directions.
2. `PDJetDeterminantRealization` asks for a proper arithmetic/PD model whose
   based restriction complex is literally `J_T` and whose quotient metric is
   the transported Schur metric.  Arithmetic Riemann--Roch could then compute
   the adjacent determinant degree and the Quillen anomaly, but not the last
   successive minimum.
3. `LiteralRoyBKFModification` asks for a BKF/Fargues--Fontaine modification
   whose integral specialization is literally `Phi_q|X_Roy` and whose HN
   polygon is its Smith polygon.  This is the sharpest new finite-place
   candidate, but it has neither a canonical Frobenius owner nor an
   Archimedean metric at present.

Accordingly the optimized list supports these three interfaces together with
`RoyShortMultinodeTailTransversality` and the Arakelov comparison identifying
the Roy norm with the transported literal Schur metric.  Merely renaming the
cone in any of these languages does not supply the required inequalities.

The detailed revision-24 delta and mature-theorem audit are recorded in
`AAG-FEISHU-REV24-INCREMENTAL-GATE-AUDIT-2026-11-28.md` and
`AAG-MATURE-THEOREM-SUPPLIER-AUDIT-2026-11-28.md`.  The adjacent quotient
height calculation is in
`T4-ORIGIN-JET-ADJACENT-QUOTIENT-HEIGHT-AUDIT.md`.
The exact plateau compiler and rank-one extension formula are in
`T4-ORIGIN-JET-GRADED-CONTENT-PLATEAU-THEOREM.md` and
`T4-ORIGIN-JET-MONOMIAL-SEED-EXTENSION-AUDIT.md`.  The fixed-lattice Mahler
obstruction and exact finite experiments are recorded in
`T4-MAHLER-BALANCED-GAUGE-FIXED-LATTICE-HEIGHT-AUDIT.md` and
`T4-ACTIVE-ADJACENT-PRIMITIVE-SMALL-SPLITTING-EXPERIMENT.md`.
The vector-level discriminant class, explicit-family barriers, and the exact
determinant-line bypass are in
`T4-ORIGIN-JET-GRADED-DISCRIMINANT-CLASS-DUALITY-AUDIT.md`,
`T4-ORIGIN-JET-EXPLICIT-SEED-FAMILY-BARRIER.md`, and
`T4-ORIGIN-JET-DETERMINANT-LINE-EXTENSION-BYPASS.md`.
The theorem-supplier comparison, including reverse Minkowski, transference,
inhomogeneous proximity, integer-valued polynomials, and Stepanov, is in
`T4-SHORT-GRADED-CONTENT-LITERATURE-SUPPLIER-AUDIT.md`.

The subsequent same-object trace fixes the scope of this routing.  The
current Roy -> T4 -> T2 chain consumes a selected Roy-short determinant, not
the complete adjacent quotient determinant.  Thus arithmetic
Riemann--Roch, BKF/Fargues--Fontaine slopes, or (1.8) can replace the
extension-class estimate only after a new full-determinant consumer is
constructed.  On the intrinsic full quotient one now has the exact energy
ratio

```text
H_s=det(J_s J_s^t)/Delta_s^2 in Z_(>0),
covol(F_T/F_(T+q))^2=H_T/H_(T+q).
```

A low-rate Pluecker-energy growth theorem would therefore be a direct
Archimedean/finite-place compiler for that hypothetical consumer.  For the
existing selected-plane route, exact projected-lattice duality instead
reduces every-rank slope control to one dual shortest-vector inequality.
Neither theorem is presently supplied by revision 24; both are concrete
tests that any proposed Arakelov, prismatic, BKF, or derived realization
must reproduce on the literal lattice.  The consumer trace and the two exact
reductions are recorded in
`T4-ACTUAL-ROY-DEEP-KERNEL-DETERMINANT-CONSUMER-TRACE-AUDIT.md`,
`T4-ORIGIN-JET-INTRINSIC-SCHUR-SMITH-RATIO-AUDIT.md`, and
`T4-ORIGIN-JET-MAXIMUM-PROJECTED-SLOPE-DUALITY-EXPERIMENT.md`.

Three subsequent exact reductions sharpen these tests.  Rational spanning
by all literal integral relations of height `exp(N^(1+o(1)))` suffices for
the dual shortest-vector bound, so no short integral basis is required; the
remaining statement is finite block-Toeplitz short-shell observability.
For the full determinant branch, differentiation and the exact ordinary
Hahn norm prove primitive Pluecker-energy monotonicity through
`s<=A+floor(B/2)`.  Additivity over disjoint derivative windows further
reduces the active cutoff to a repeated-node Hermite core of rate at most
`1/2`, with `N^(9/20+o(1))` available windows; uniform monotonicity of that
core remains open.  For the selected-plane branch, the exact relative
Smith--Schur formula above identifies the one combined adelic invariant.
These results and their checkers are recorded in
`T4-ORIGIN-JET-DUAL-SHORT-RELATION-OBSERVABILITY-AUDIT.md`,
`T4-ORIGIN-JET-DERIVATIVE-REDUNDANCY-HAHN-TRANSFER-AUDIT.md`, and
`T4-ROY-SELECTED-SAME-PLANE-RELATIVE-SMITH-METRIC-AUDIT.md`.

Four further results make those reductions callable.  A mixed polynomial
matrix of short relations with determinant `c(x-1)^T` and total row degree
`T` generates every finite jet kernel by legal shifts; this is the exact
finite block-Toeplitz certificate.  The half-rate Hermite theorem is proved
at derivative depth one by a primorial Smith-index gain, while higher depth
remains open.  On the actual selected-plane branch, exterior contraction
constructs the primitive coordinate kernel determinant and evaluates its
clean image as `det([R_I X;L_I X])/Delta_r(R_I X)`, avoiding individual
kernel lifts.  Finally, two theta values recover `[L;R]` only with identical
labels and reduce actual paired selection to `Omega_N(z)^r!=0`; current
complete-return levels do not meet that same-channel condition.  See
`T4-MULTISCALE-SHORT-SHELL-MIXED-FORNEY-DETERMINANT-AUDIT.md`,
`T4-HALF-RATE-HERMITE-CORE-DEPTH-ONE-PRIMORIAL-AUDIT.md`,
`T4-ROY-SELECTED-EXTERIOR-KERNEL-CONTRACTION-BYPASS-AUDIT.md`, and
`T4-ROY-SAME-LABEL-TWO-THETA-PAIRED-FRAME-AUDIT.md`.

The next refinement separates abstract parity from typed transport.
Confluent Hermite interpolation plus parity compression proves
`qK-T-C` complete return/normal pairs on the actual short span in the active
multilevel window.  A filtered matroid-intersection lemma separately reduces
the literal clean/boundary parity gate to `(NJ_r)` and `(BT_r)`, but the
conservative `T_cons` choice makes `(NJ_r)` rank zero.  On an adaptively
re-anchored boundary, the clean flag drop and restricted truncated-tail rank
remain open; after they hold, the prime pool and matroid selection are exact
compilers.  On any resulting frame, the normalized mixed determinant has the exact conditional
Schur formula above, while block Schur covariance deletes all
flag-preserving shear cost and duplicate square-index Gram charges.  See
`T4-OVERCOMPLETE-HERMITE-PAIR-PARITY-COMPRESSION-AUDIT.md`,
`T4-ACTUAL-SAME-LABEL-FILTERED-MATROID-INTERSECTION-AUDIT.md`,
`T4-NEXT-JET-RANK-FILTRATION-GAUGE-AFFINE-FIBRE-AUDIT.md`,
`T4-BT-R-TRUNCATED-LOG-TAIL-PRIME-POOL-RESTRICTION-AUDIT.md`,
`T4-ROY-LITERAL-CONDITIONAL-SCHUR-STRUCTURE-AUDIT.md`,
`T4-ROY-SELECTED-PRIMITIVE-BOUNDARY-SCHUR-ENERGY-AUDIT.md`, and
`T4-ROY-LITERAL-T2-DETERMINANT-METRIC-BLOCK-SHEAR-AUDIT.md`.

## 7. Reproduction

Run:

```powershell
python computations/check_arithmetic_algebraic_geometry_frontier_routing.py
```

The checker verifies a filtered paired initial minor, the exact saturation
length shift, the Archimedean exterior scaling, normalized product-formula
cancellation, and a contracting-homotopy torsion example.
