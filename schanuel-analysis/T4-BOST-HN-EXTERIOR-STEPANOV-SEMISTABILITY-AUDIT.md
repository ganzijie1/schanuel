# Bost exterior slopes, near-semistability, and the Stepanov boundary

Date: 2026-11-28

## 0. Verdict

Let

```text
E_N=Z^D,  J_T:E_N->Z^T,  F_N=ker J_T,
D=(A+1)(B+1),  d=D-T.
```

There is a literal algebraic observation family which detects every rational
direction of `F_N`: append the jets of orders `T,...,D-1`.  The full confluent
matrix `J_D` is nonsingular, so

```text
R_tail=(J_T,...,J_(D-1))|F_N:F_N,Q -> Q^d             (0.1)
```

is an isomorphism.  Consequently all exterior powers of (0.1) detect every
subspace, including every destabilizing HN piece.  This resolves the logical
separation issue, but not the metric one.  Its rows reach order `D`, and the
only immediate standard-basis operator estimate is on the scale governed by
`D=N^(9/5+o(1))`, far above the admissible `N^(1+o(1))` height.  No
subcritical estimate for the restriction to `F_N` has been proved.  Dividing
rows by factorials does not lower the adelic morphism height: rational scalar
rescaling is cancelled by the product formula.

The complex Roy-halo evaluations have the opposite properties.  They are
exponentially small on the exact-order kernel, but at a nonzero algebraic
`z` their matrices contain `exp(z)` and are not morphisms of vector spaces
over a number field.  Thus the small analytic map and the all-place algebraic
map are not presently the same map.

Perfectness, multiple-orthogonal normality, and total positivity do not by
themselves repair this.  A strictly totally positive four-column moment
matrix has an explicitly saturated rank-two kernel whose last minimum divided
by its geometric-mean scale tends to infinity.

Stepanov's method maps exactly onto the *one-vector* auxiliary-polynomial
part of the construction, but its finite-field gain uses Frobenius and the
zero-versus-pole divisor count on an algebraic curve.  The characteristic-zero
exponential graph has neither the inseparable Frobenius compression nor an
algebraic degree for the restricted exponential polynomial.  Stepanov therefore
does not currently supply an all-HN-quotient observation or a primitive Roy
metric bound.

```text
TAIL_JET_MAP_DETECTS_ALL_RATIONAL_DIRECTIONS: PROVED
TAIL_JET_MAP_SUBCRITICAL_ADELIC_HEIGHT_PROVED: FALSE
STANDARD_TAIL_HEIGHT_AVAILABLE_BOUND: N^(9/5+o(1))
RATIONAL_SCALAR_NORMALIZATION_LOWERS_BOST_HEIGHT: FALSE
ROY_HALO_MAP_IS_NUMBER_FIELD_ADELIC: FALSE
TOTAL_POSITIVITY_IMPLIES_NEAR_SEMISTABILITY: FALSE
PERFECT_SYSTEM_NORMALITY_IMPLIES_NEAR_SEMISTABILITY: FALSE
STEPANOV_FINITE_FIELD_FROBENIUS_TRANSFER_TO_EXP_GRAPH: FALSE
STEPANOV_PROVIDES_ALL_HN_QUOTIENT_DETECTION: FALSE
ACTIVE_NEAR_SEMISTABILITY_DEFECT_O_N: OPEN
LOCAL_PACKET_HN_TRANSPORT: DEFINED
CONSECUTIVE_LOCAL_KERNELS_GENERATE_F_OVER_Q: PROVED
INTEGRAL_LOCAL_COKERNEL_IS_SMITH_TORSION: PROVED
LOCAL_TRANSFER_GROUP_CONTENT_RATIO: PROVED
MINIMAL_LOCAL_WINDOW_BV_HEIGHT_POWER: 3/2
MESOSCOPIC_WINDOW_BV_HEIGHT_POWER_AT_BETA_11_20: 19/20
SLIDING_WINDOW_MIN_SLOPE_TRANSFER: PROVED
RESIDUE_SERRE_DUAL_KERNEL_MODEL: PROVED
HN_DUAL_PROJECTION_REFORMULATION: PROVED
SOBOLEV_CHRISTOFFEL_PROJECTOR_MODEL: PROVED
RANK_ONE_EXACT_SEMISTABILITY: FALSE
CAUCHY_BINET_RANK_ONE_DEFECT_POWER: 27/10
INTEGRAL_2SATURATED_PACKET_GENERATION: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. What exterior Bost inequalities would have to prove

Put `mu=deg(F_N)/d`.  A defect bound `delta_N` sufficient for the last
successive minimum is the quotient inequality

```text
mu(Q) >= mu-delta_N                                  (1.1)
```

for every nonzero saturated quotient `Q` of `F_N`.  Equivalently, for every
saturated sublattice `G` of rank `d-q`, degree additivity requires

```text
deg(G) <= (d-q)mu+q delta_N.                         (1.2)
```

Thus one must control every exterior rank, not merely `deg(F_N)`.  If a
single number-field morphism `Phi:F_N,Q->Y` is injective, each
`wedge^(d-q) Phi` detects every `G` in (1.2), and Bost's injective slope
inequality can compile suitable target-slope and morphism-height bounds into
(1.2).  This is a genuine noncircular route.

Coordinate projections of `wedge^(d-q)F_N` do detect each individual
Pluecker line, but only give the trivial ambient bound `deg(G)<=O(rank log D)`.
They do not produce the negative relative term `(d-q)mu` required in (1.2).
Likewise, a functional on `F_N` descends to a prescribed quotient `F_N/G`
only when it annihilates `G`; selecting such a low-height combination is the
primitive Pluecker/right-inverse problem.  Calling that selection an exterior
power does not remove the circularity.

At the active scales the average homogeneous exponent is `9/10`, whereas the
allowed coefficient exponent is `1`.  Hence

```text
delta_N=o(N)                                         (1.3)
```

would be more than enough; standard `O(log d)` slope-comparison errors are
harmless.  No current argument proves (1.3).

## 2. A real all-direction map, and why its height is wrong

For columns `(i,j)`, the full jet matrix is

```text
J_D[h;(i,j)]=(h)_i j^(h-i),  0<=h<D.                (2.1)
```

Its confluent Vandermonde determinant is nonzero.  If `P` lies in `F_N` and
all jets of orders `T,...,D-1` also vanish, then `J_D(P)=0`, hence `P=0`.
This proves (0.1), and every exterior power of (0.1) is injective.

However the largest row index is `D-1`.  Even before taking determinants,
entries contain `(h)_i j^(h-i)`.  The available standard-basis logarithmic
operator estimate is only

```text
O(D log(D+B))=N^(9/5+o(1)),                          (2.2)
```

which is supercritical relative to `N`.  Replacing `J_h` by `J_h/h!` moves
the factorial from the infinite place to finite denominators.  For any
`c in Q*`, normalized adelic morphism height satisfies

```text
h(c Phi)=h(Phi)                                      (2.3)
```

by the product formula.  Thus divided derivatives are not an adelic height
discount.

On the other hand, exact origin order plus `log H<=N` makes
`P(z,exp z)` tiny throughout the Roy halo.  But for nonzero algebraic `z`,
Lindemann--Weierstrass makes `exp(z)` transcendental.  Such evaluation is a
complex linear functional, not a number-field adelic morphism with finite
places.  A valid bridge would need algebraic approximants `(z_v,w_v)` at all
places and one product-formula-compatible error estimate, or a different
algebraic realization of the halo.  This bridge is open.

## 3. Perfect systems and total positivity do not imply semistability

Fix an integer `M>=3` and consider the moment matrix at the increasing nodes
`1,2,M+1,M+2`:

```text
      [1 1   1   1]
A_M = [1 2 M+1 M+2].                                (3.1)
```

Every ordered `2x2` minor is the positive difference of two nodes.  Hence
(3.1) is a strictly totally positive rank-two configuration, and every
two-column interpolation problem is normal.  Its integral kernel has the
saturated basis

```text
u=(1,-1,-1,1),
v=(M-1,-M,1,0).                                     (3.2)
```

The vector `u` has sup norm one.  For an independent vector `a u+b v`, one
has `b!=0`; its fourth coordinate is `a`, while its second coordinate is
`-a-bM`.  Therefore

```text
||a u+b v||_infinity >= M/2.                        (3.3)
```

Moreover

```text
det Gram(u,v)=4(M^2+1).                              (3.4)
```

Thus the last minimum grows like `M`, while the covolume-per-rank scale grows
like `sqrt(M)`.  The HN defect is unbounded.  This does not prove that the
specific consecutive, confluent matrix `J_T` is unstable; it proves that
strict total positivity, Chebyshev-system perfectness, interlacing, and
multiple-orthogonal normality alone cannot prove its near-semistability.
Quantitative bounds on actual Neville/recurrence coefficients in the fixed
Roy gauge would be additional input, not a consequence of normality.

The Bost--Chen approximate tensor-product inequalities also do not close the
gap: `F_N` is a kernel, not a proved semistable tensor or Schur factor, and a
kernel of a morphism between semistable ambient bundles can have arbitrarily
uneven quotient slopes.

### 3.1 A noncircular use of multiple-orthogonal recurrences

Perfect systems can still contribute if their nearest-neighbour recurrences
are used quantitatively rather than qualitatively.  Let `V_s` be integral
local/profile kernel lattices embedded in `F_N`, and consider the sum map

```text
sigma: direct_sum_s V_s -> F_N.                     (3.5)
```

If (3.5) is surjective over `Q`, has controlled integral cokernel, and has
subcritical adelic height in the fixed Roy gauges, the surjective slope
inequality gives, schematically,

```text
mu_min(F_N) >= min_s mu_min(V_s)-h(sigma)-index_cost. (3.6)
```

This is not the low-height dual-splitting circle: the map is the literal sum
of actual local kernel inclusions.  It does, however, require a last-slope
bound for every `V_s`, not merely one short vector in each packet.

The rational surjectivity in (3.5) can in fact be proved.  Put

```text
r=ceil(T/(A+1)).                                    (3.7)
```

For any `r` consecutive spectral nodes, the first `T` rows of their full
confluent Wronskian have rank `T`: extend them to all `(A+1)r` rows and use
the nonzero confluent Vandermonde determinant.  Let `V_s` be the kernel
supported on the `r+1` consecutive blocks `s,...,s+r`.  Given a global
relation, the preceding `r` blocks span the target, so its last nonzero block
can be cancelled by an element of `V_s`.  Descending induction on the last
block proves

```text
sum_s V_s,Q = F_N,Q.                                (3.8)
```

Thus `sigma_Q` is a proved surjection.  What is not controlled is the index
of the integral image, particularly its 2-primary part, and the local last
slopes.  Clearing inverse confluent minors naively can cost a full determinant
and is not a subcritical estimate.

For adjacent Mahler/multiple-orthogonal profiles, polynomial-size recurrence
coefficients would cost `O(log N)` per move.  Two potentially safe path
lengths are

```text
B=N^(3/5+o(1)),
T/(A+1)=N^(3/20+o(1))/log N.                        (3.9)
```

Both give `o(N)` cumulative transport cost.  A path of `T` individual jet
moves would instead be supercritical.  Thus the precise useful object is an
`(A+1)`-jet block recurrence, or a spectral nearest-neighbour recurrence,
whose transition matrices are primitive, 2-saturated, polynomially bounded,
and compatible with the Roy metric.  Ordinary normality and interlacing do
not prove any of these arithmetic properties.

### 3.2 Exact integral cokernel and the block transfer group

Take each `V_s` to be the saturated integral kernel on its window and let

```text
L_loc=sum_s V_s subset F_N.
```

Form the integer matrix `G_loc` whose columns are integral bases of the
embedded `V_s`.  Since (3.8) proves that the saturation of its column lattice
in `Z^D` is exactly `F_N`, there is a canonical identity

```text
F_N/L_loc = Tor(Z^D/im G_loc).                      (3.10)
```

Hence the invariant factors of the integral cokernel are precisely the
nonzero Smith factors of `G_loc`; in particular

```text
|F_N/L_loc| = gcd(all d x d minors of G_loc),
delta_2(F_N/L_loc)=max_i v_2(s_i).                  (3.11)
```

The second equality is exactly the Bockstein-closure depth from the primitive
support audit.  It is a terminal invariant factor, not the sum of the
valuations.

There is also a fixed one-step transfer group.  Let `I` be the image lattice
of the first `r` node blocks in `Z^T`, let `C` be the next block, and put

```text
H=(I+C)/I.
```

If `Delta_T(M)` denotes the gcd of the full-rank `T`-minors of `M`, then

```text
|H|=[I+C:I]=Delta_T(J_r)/Delta_T(J_(r+1)).          (3.12)
```

Equivalently, `H=Z^(A+1)/pr_last(V_0)`, so all its invariant factors are
obtained from the Smith form of the last-block projection of one saturated
window kernel.  Spectral translation by `s` multiplies the jet target by the
integer unitriangular matrix for multiplication by `exp(sz)`.  Therefore the
same group `H` governs every translated window.

Filtering by the last spectral block shows that every successive quotient of
`F_N/L_loc` is a subquotient of `H`.  Consequently

```text
|F_N/L_loc| divides |H|^(B-r),
delta_2(F_N/L_loc) <= (B-r) v_2(|H|).               (3.13)
```

This bound is rigorous but may be far from sharp because extensions need not
accumulate the largest exponent.  In the exact model `(A,T)=(1,10)`, one has
`H=Z/36`; for `B=6,7,8` the global Smith torsion is respectively
`Z/36`, `(Z/36)^2`, `(Z/36)^3`.  Thus the total index grows, while the actual
binary closure depth remains exactly two.  For `(A,T)=(2,7)` the tested local
transfer group is trivial.

This locates the finite-place problem more sharply than a global determinant:
one needs the largest invariant exponent of the stationary transfer
extensions, not their total order.  A uniform splitting, bounded-exponent
theorem, or direct minimum-`v_2` block chart would prove

```text
delta_2(F_N/L_loc) log D=o(N).                      (3.14)
```

The minimum-`v_2` fundamental-circuit theorem makes each individual window
2-saturated without any support-exchange assumption.  It does not by itself
saturate the sum of overlapping windows: the transfer group (3.12) is the
remaining gluing obstruction.  Applying Bockstein closure to `L_loc` repairs
it exactly, with logarithmic height charge `O(delta_2 log d)`, but (3.14) is
still open at active scale.

### 3.3 The minimal window is metrically too small

The proved rational generation theorem must not be mistaken for the desired
slope theorem.  For the minimal width `r+1`, the local kernel rank is only

```text
(r+1)(A+1)-T=Theta(A)=N^(6/5+o(1)).                 (3.15)
```

The same Gram-determinant ledger that gives global Bombieri--Vaaler power
`9/10` then gives the local average-height power

```text
2*(27/20)-6/5=3/2.                                  (3.16)
```

Thus even perfect near-semistability of the minimal packet would not put its
last minimum below `exp(N)`.  Minimal fundamental circuits are useful for
finite-place gluing, not as the Archimedean source of short generators.

The window theorem works equally for any width `W` with
`(W-1)(A+1)>=T`.  If `W=N^(beta+o(1))` and `beta>3/20`, its kernel rank has
power `6/5+beta`, and the homogeneous average-height power becomes

```text
3/2-beta.                                           (3.17)
```

Consequently one must take

```text
1/2<beta<3/5.                                       (3.18)
```

For example `beta=11/20` gives power `19/20`.  The sum map from all such
sliding window kernels is still rationally surjective.  With orthogonal
direct-sum source metrics, each output coefficient occurs in at most `W`
windows, so

```text
h_infinity(sigma)<=1/2 log W+O(1),                  (3.19)
```

and every finite-place operator norm is at most one.  This part is safely
subcritical.  The genuine remaining metric assertion is near-semistability
of one stationary **mesoscopic** window kernel, with defect `o(N)`.  Its
integral transfer group is still given by (3.12), replacing `r` by `W-1`,
and is expected to improve as more columns enlarge the image lattice; no
uniform invariant-exponent bound is yet proved.

More precisely, equip the direct sum of all width-`W` window kernels with
orthogonal Hermitian norms at infinity and the max norms at finite places.
All windows are isometric: translating the spectral nodes multiplies the
target jets by an integral unitriangular matrix and merely shifts coefficient
coordinates.  The direct-sum minimum slope is therefore the minimum slope of
the stationary window at nodes `0,...,W-1`.  The literal sum morphism is
surjective over `Q` by the same right-block elimination as (3.8).  Bost's
surjective minimum-slope inequality and (3.19) prove the unconditional
reduction

```text
mu_min(F_(A,B,T))
 >= mu_min(F_(A,W-1,T))-1/2 log W-O(1).             (3.20)
```

The integral cokernel does not invalidate (3.20): it is already encoded in
the finite-place norms of the same rational surjection, whose integral
matrix has operator norm at most one.  The Smith/Bockstein defect remains
essential for transporting the prescribed mod-16 class, but not for the
rational minimum-slope inequality.  Hence the Archimedean/HN problem is now
rigorously localized to one mesoscopic stationary window.

### 3.4 Residue/Serre-dual coordinates for the stationary window

There is an exact coordinate model that exposes both the finite-place and
Archimedean parts of this remaining problem.  Put `m=A+1`, take the stationary
nodes `0,...,W-1`, put `D=mW`, `d=D-T`, and define

```text
Q_W(X)=product_(j=0)^(W-1) (X-j)^m.                (3.21)
```

For `S in Q[X]` with `deg S<d`, set

```text
Theta(S)(z)=sum_(j=0)^(W-1) Res_(X=j)
             exp(Xz) S(X)/Q_W(X).                 (3.22)
```

If

```text
S(X)/Q_W(X)=sum_(j,k) c_(j,k)/(X-j)^k,
```

then the coefficient of `z^i exp(jz)` in `Theta(S)` is
`c_(j,i+1)/i!`.  For every `h<T`, the sum of the finite residues of
`X^h S(X)/Q_W(X) dX` is zero because its order at infinity is at most `-2`.
Consequently `J_T Theta(S)=0`.  Partial fractions make `Theta` injective, and
both spaces have dimension `d`; hence

```text
Theta: Q[X]_<d  -->  ker(J_T)                     (3.23)
```

is an isomorphism.  The checker verifies (3.23) exactly in three confluent
examples, including the nonvanishing of the first unforced jet on the top
monomial.

The actual integral coefficient lattice is therefore

```text
Lambda_res={S: c_(j,i+1)/i! is integral for every i,j},
Theta(Lambda_res)=ker(J_T) intersect Z^D.          (3.24)
```

This is useful but not yet a semistability theorem.  It identifies a possible
same-basis tool chain: generalized factorials or `p`-orderings for (3.24) at
finite places, and derivative-discrete orthogonal polynomials for the norm of
(3.22) at infinity.  Choosing an unrelated `p`-optimal basis and Euclidean
optimal basis would lose the adelic degree comparison and is therefore
circular.

It also reveals a boundary hazard.  The highest principal-part coefficient is

```text
c_(j,m)=(-1)^(m(W-1-j)) S(j)/(j!(W-1-j)!)^m.      (3.25)
```

Between an endpoint and a central node the logarithmic factorial imbalance is
`mW log 2+O(m log W)`.  Thus a finite interval is not literally a stationary
Toeplitz problem; translation symmetry only compares whole windows, while
inside one window the two boundaries can create a much larger scale than the
required `o(N)`.  Any Fourier/Toeplitz proof must either cancel (3.25) in the
same integral lattice or include an explicit boundary-layer argument.  No such
cancellation is currently proved, so near-semistability remains open rather
than inferred from bulk translation symmetry.

### 3.5 Exact dual-projection form of the HN problem

The arbitrary-quotient quantifier can be converted into one concrete
arithmetic distance problem.  Let `L=ker(J_T) intersect Z^D`, let `F_R` be its
real span, and let `Pi_F` be orthogonal projection onto `F_R`.  Since `L` is
saturated, restriction of integral coordinate functionals is onto and

```text
L^dual = Z^D/(row_Q(J_T) intersect Z^D),            (3.26)
||[y]||_(L^dual)=||Pi_F y||_2.                      (3.27)
```

Indeed the kernel of `Z^D -> Hom(L,Z)` is precisely the saturated integral
part of the rational jet row space, while the minimum-norm representative of
the corresponding real functional is its orthogonal projection.  If `[y]` is
primitive, it defines a saturated rank-one quotient of `L`; its quotient
covolume is `1/||Pi_F y||_2`.  More generally, a primitive rank-`q` family
`[y_1],...,[y_q]` has quotient covolume

```text
1/||Pi_F y_1 wedge ... wedge Pi_F y_q||.            (3.28)
```

Thus the full HN assertion is exactly a lower bound for all primitive exterior
projection volumes, relative to the average covolume of `L`.  This is stronger
and more precise than bounding the ordinary singular values of `J_T`: the
vectors are integral classes modulo the saturated row lattice.

In a kernel basis matrix `K`, the projector is explicitly

```text
Pi_F=K(K^t K)^(-1)K^t
    =I-J_T^t(J_T J_T^t)^(-1)J_T.                   (3.29)
```

The checker verifies saturation, (3.29), and the dual norm identity in three
confluent models.  Formula (3.29) identifies the legitimate Fourier route:
derive a block Christoffel--Darboux or Toeplitz-plus-boundary description of
`Pi_F`, then prove an arithmetic exterior lower bound for primitive classes.
A spectral estimate for real vectors alone is insufficient, and a lattice
lower bound without the boundary correction from (3.25) is likewise
insufficient.  This projected-volume inequality is the remaining single-window
Bost target; it is not yet proved at defect `o(N)`.

### 3.6 The precise orthogonal-polynomial object

Formula (3.29) is a discrete Sobolev Christoffel projector.  On polynomials of
degree `<T` define

```text
<p,q>_(m,W)=sum_(j=0)^(W-1) sum_(i=0)^(m-1)
             p^(i)(j) q^(i)(j).                    (3.30)
```

In the monomial basis its Gram matrix is exactly `J_T J_T^t`.  If
`v(x)=(1,x,...,x^(T-1))^t`, the reproducing kernel is

```text
K_T(x,y)=v(x)^t(J_T J_T^t)^(-1)v(y).               (3.31)
```

Consequently the row-space projector, indexed by coefficient coordinates
`(i,j)`, is

```text
(I-Pi_F)[(i,j),(i',j')]
 =partial_x^i partial_y^(i') K_T(x,y)|_(x=j,y=j'). (3.32)
```

This identity is exact and is checked through the second equality in (3.29).
It rules out importing ordinary Hahn-polynomial estimates without proof: the
active object is a growing-order derivative Sobolev system with
`m=N^(6/5+o(1))`, not the scalar counting measure.  The needed new theorem is
a Christoffel--Darboux or Riemann--Hilbert asymptotic for (3.30), uniform into
the boundary layer, followed by an arithmetic lower bound for every primitive
minor of the complementary projector `Pi_F`.  Such an estimate would feed
directly into exterior Bost; bulk eigenvalue bounds alone would not.

### 3.7 What maximal-minor integrality proves, and a rank-one counterexample

Let `S=row_Q(J_T) intersect Z^D` be the saturated jet-row lattice.  For an
integral representative `y` of a nonzero dual class, Gram's determinant
identity and Cauchy--Binet give

```text
||Pi_F y||^2
 =det Gram(S+Zy)/det Gram(S).                       (3.33)
```

If `[y]` is primitive in `Z^D/S`, then `S+Zy` is a primitive integral lattice.
Its covolume is at least one.  Orthogonal-complement duality gives
`covol(S)=covol(L)`, so the uniform arithmetic bound is

```text
||Pi_F y|| >= 1/covol(L).                           (3.34)
```

Equivalently, the logarithmic covolume of every primitive rank-one quotient is
at most `log covol(L)`.  This is the exact gain supplied solely by integer
maximal minors.  Even adding a `D-T` nonzero-minor count would improve (3.34)
by only a square root of `D-T`, hence by `O(log D)` after taking logarithms.

At the active mesoscopic scale, the average log-covolume per rank has power
`3/2-beta`, while the rank has power `6/5+beta`.  Hence

```text
log covol(L)=N^(27/10+o(1)),                        (3.35)
```

independently of `beta`.  Thus (3.34) permits a rank-one slope defect of power
`27/10`, and is drastically supercritical.  Cauchy--Binet plus nonvanishing or
gcd-one maximal minors cannot by itself prove the required `o(N)` bound; a
quantitative distribution theorem for the primitive minors is indispensable.

Exact rank-one semistability is in fact false even for a consecutive
confluent window.  Take

```text
m=2, W=6, T=4, d=8,
y=(44,-30,20,-18,7,-9,1,-3,0,0,0,0).              (3.36)
```

For a saturated kernel basis `K`, the abstract dual coordinates `K^t y` have
gcd one, so `[y]` is primitive.  Exact rational computation gives

```text
||Pi_F y||^2=416/4825,
det(K^t K)=6991425,
(416/4825)^8 * 6991425 < 1.                         (3.37)
```

The last inequality is precisely

```text
-log ||Pi_F y|| > log(covol(L))/d;                  (3.38)
```

the associated rank-one quotient has slope strictly below the average.  Its
logarithmic defect is about `0.240`.  This is a rigorous finite mesoscopic
counterexample (the minimal width is three, whereas `W=6`), and the checker
verifies the full certificate.  It does **not** yet prove an asymptotic
counterexample for `m=N^(6/5+o(1))`, `W=N^(beta+o(1))`; exact experiments show
the defect growing with `m` and `T/m`, but converting that pattern into a
uniform family remains open.  The correct target is therefore rank-one
*near*-semistability with an explicit `o(N)` defect, not exact semistability.

## 4. Exact Stepanov dictionary

The classical Stepanov construction on a curve `C/F_q` chooses a nonzero
rational function with controlled poles and multiplicity at the rational
points.  If its total pole degree is `D_pole`, it vanishes to order at least
`m` at `N-e` points, and it is nonzero, then the divisor identity gives

```text
m(N-e) <= D_pole.                                   (4.1)
```

For the present exponential-jet problem the formal dictionary is

```text
Stepanov auxiliary function     <-> P(Z,W)
tangent/Hasse derivatives       <-> L^h P, L=d/dZ+W d/dW
high multiplicity               <-> J_T(P)=0
dimension/Riemann--Roch choice  <-> homogeneous Siegel/Bombieri--Vaaler
zero-versus-pole budget         <-> Roy zero/small-value estimate.
```

The first three arrows are exact.  The last arrow is not an algebraic
transfer.  Bombieri's presentation uses a Frobenius morphism of order `q`;
pullbacks are `q`-th powers and acquire high multiplicity while their pole
growth is controlled.  Algebraically, `d(X^p)/dX=0` in characteristic `p`.
In characteristic zero it equals `pX^(p-1)`, and the exponential graph
`W=exp Z` is Zariski dense rather than an algebraic curve carrying a pole
divisor for `P(Z,exp Z)`.

Ordinary characteristic-zero multiplicity counting gives only
`sum multiplicities <= degree` for a polynomial, or Bezout intersection for
algebraic curves.  It supplies no Frobenius compression.  A theta lift that
simulates repeated multiplicity analytically is not a substitute unless it
also provides an algebraic endomorphism, finite-place divisibility, and the
same-map height bound.

Finally, Stepanov's dimension argument constructs one nonzero auxiliary
function.  It controls a first minimum.  It neither builds `d` independent
short vectors nor detects every HN quotient of `F_N`.  To become relevant to
the present last-minimum gate it would need a **vector-valued Stepanov
system**: one algebraic observation morphism whose every exterior power has
subcritical adelic height and whose restriction to `F_N` is injective.  The
tail jets prove injectivity but fail the height bound; the Roy halo proves
analytic smallness but is not adelic.  This is the precise remaining target.

## 5. Active target

The viable new statement is:

```text
AdelicHaloExterior:
  construct Phi_N:F_N,Q -> Y_N over a number field such that
  (a) Phi_N is injective;
  (b) every wedge^r Phi_N has normalized height giving (1.2) with
      delta_N=o(N);
  (c) the finite-place component preserves the marked mod-16 class;
  (d) the complex component is dominated by the actual Roy halo.
```

An independent, possibly more concrete target is:

```text
LocalPacketHNTransport:
  choose mesoscopic W=N^(beta+o(1)), 1/2<beta<3/5, and use the
  actual width-W window lattices V_s subset F_N such that
  (a) coker(sigma_Q)=0 for sigma:direct_sum V_s -> F_N [PROVED];
  (b) h(sigma)<=1/2 log W+O(1) [PROVED];
  (c) the stationary V_0 has minimum slope at least mu(F_N)-o(N) [OPEN];
  (d) the largest 2-primary Smith exponent of the gluing cokernel has
      o(N/log D) growth and Bockstein closure retains the mark [OPEN].
```

Multiple-orthogonal nearest-neighbour recurrences and Neville elimination are
plausible suppliers for `(c)` and may control the stationary transfer group
in `(d)`.  The rational assembly and its morphism-height bound no longer need
to be supplied.

This formulation avoids the low-height-splitting circle.  It also records
exactly what must replace the missing Frobenius in any Stepanov-inspired
characteristic-zero construction.  It is not currently proved.

## 6. Machine-checkable audit

Run:

```powershell
python computations/check_t4_bost_hn_exterior_stepanov_semistability.py
```

The checker verifies the tail-jet isomorphism in finite confluent models,
adelic scalar-height invariance in primitive coordinates, the strict-total-
positivity counterexample and its HN spread, the characteristic-`p`
Frobenius derivative boundary, rational sliding-window generation, exact
Smith gluing torsion and stationary transfer examples, the window-sum norm,
the residue and dual-projector models, the exact primitive rank-one slope
counterexample, and the active exponent comparison.

## 7. Primary sources

* E. Gaudron, *Formes lineaires de logarithmes effectives sur les varietes
  abeliennes*, Section 4.5 (slope inequalities):
  <https://lmbp.uca.fr/~gaudron/art5.pdf>.
* E. Gaudron and G. Remond, *Minima, pentes et algebre tensorielle*
  (successive minima versus slopes):
  <https://lmbp.uca.fr/~gaudron/art10.pdf>.
* E. Bombieri, *Counting points on curves over finite fields (d'apres
  S. A. Stepanov)*, Seminaire Bourbaki 430 (1972/73), pp. 234--241:
  <https://www.numdam.org/item/SB_1972-1973__15__234_0.pdf>.
  Bombieri states the high-multiplicity zero/pole mechanism and explicitly
  uses Frobenius pullback and `q`-th powers.
* S. A. Stepanov, *On the number of points of a hyperelliptic curve over a
  prime field*, Izv. Akad. Nauk SSSR Ser. Mat. 33 (1969), 1103--1114,
  cited in Bombieri's primary account.
* W. M. Schmidt, *Equations over Finite Fields: An Elementary Approach*,
  Lecture Notes in Mathematics 536, Springer (1976):
  <https://doi.org/10.1007/BFb0080437>.
