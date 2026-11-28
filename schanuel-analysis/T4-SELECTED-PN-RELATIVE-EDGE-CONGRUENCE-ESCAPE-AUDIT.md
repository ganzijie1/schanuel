# Selected-P_N relative-edge congruence escape audit

Date: 2026-11-28

## 0. Verdict

The relative node-adjunction construction extends algebraically from the
fixed polynomial `P_*` to a variable selected polynomial.  If

```text
P(Z,W)=sum c_(ij) Z^i W^j,
q_(m,k)=S_U^m L^kP,
S_U P=P(Z+U,2W),       L=partial_Z+W partial_W,
```

then every orbit-packet minor is a polynomial in the coefficients of `P`
and in `U`.  The low six-row determinant

```text
Delta(P,U)=det(q_(0,0),q_(0,1),q_(0,2),q_(1,0),q_(1,1),q_(1,2))
```

is not the zero polynomial, because at

```text
P_*=1+2Z+3Z^2+(2-Z+Z^2)W
```

it equals

```text
-216(U^4-12U^3+12U^2-2).                            (0.1)
```

Thus rank-six relative edges form a nonempty Zariski-open set.  A polynomial
grid or a predeclared theta packet can escape this rank-degeneracy locus if
the restriction of `Delta` to the packet is nonzero.

This does **not** by itself preserve the required torsion mark.  Nonzero
`2`-primary Smith data is a congruence condition, not the complement of an
ordinary characteristic-zero hypersurface.  There is, however, an exact
stable congruence cylinder.  Embed `P_*` in every larger coefficient box.
If an actual Roy-selected polynomial satisfies

```text
P_N == P_* (mod 16) coefficientwise,                 (0.2)
```

then at `U=1` its six-column raw orbit lattice has the same `2`-primary
Smith factors as the toy packet:

```text
(1,1,1,1,2,4),                                      (0.3)
```

and its relative node edge has

```text
H_0(C_(O,N))[2-infinity] = Z/2 direct-sum Z/4.       (0.4)
```

The old order-two half-boundary certificate also persists and gives a
labelled exact order-two class detected by coefficient-of-`Z` modulo two.

Condition (0.2) is not merely unsupplied: it is incompatible with the actual
Roy origin filtration.  The Roy disk contains `z=0`, so an actual selected
polynomial satisfies `P_N(0,1)=0` for large `N`, because this value is an
integer of absolute value less than one.  But `P_*(0,1)=3`, contradicting
(0.2) modulo 16.  Thus the fixed `P_*` cylinder proves a local stability
theorem but cannot be the production cylinder.

The correct replacement is to find, inside the full origin-jet kernel
modulo 16, a different marked residue template with at least the required
order-two Smith class, and then prove that a same-owner Roy/theta packet
hits it.
Neither step is currently supplied.  In particular, `rank > degree`,
rational short-span dimension, and Zariski escape do not prove the required
2-adic hit.

Finally, the two parameter fibres have a precise but limited comparison.
For every integral `P_N` satisfying (0.2), `Delta(P_N,1)` has 2-adic
valuation three, hence `Delta(P_N,U)` is a nonzero polynomial in `Z[U]`.
Since `log 2` is transcendental,

```text
Delta(P_N,log 2) != 0.                                (0.5)
```

So the analytic orbit fibre has the same rank six.  Its real vector space
does not carry the integral Smith group (0.4); specialization
`U=1 -> U=log 2` is not an integral lattice isomorphism.  The family proves
rank compatibility, not transport of the finite torsion mark.  It also
does not give a uniform lower bound for the analytic minor.  Indeed the
toy value has absolute size only about `0.00530458538`; nonvanishing and
usable conditioning are separate requirements.

```text
SELECTED_RELATIVE_EDGE_RANK_OPEN: PROVED
UNIVERSAL_LOW_MINOR_NONZERO: PROVED
MOD16_PSTAR_CYLINDER_PRESERVES_2PRIMARY_SMITH: PROVED
MOD16_PSTAR_CYLINDER_PRESERVES_ORDER2_MARK: PROVED
MOD16_PSTAR_CYLINDER_COMPATIBLE_WITH_ROY_ORIGIN_FILTER: FALSE
POLYNOMIAL_GRID_ESCAPE_PROVES_SMITH_MARK: FALSE
THETA_PACKET_RESIDUE_HIT_SUFFICES_WITH_SAME_SMALLNESS_OWNER: PROVED
UNIFORM_FILTERED_MARKED_MOD16_TEMPLATE_EXISTS: PROVED
FILTERED_MARKED_TEMPLATE_FINITE_T6: PROVED
FILTERED_SEED_MULTIPLICATION_UNIFORM_IN_T: PROVED
CURRENT_ROY_SHORT_BODY_HITS_FILTERED_MARKED_CYLINDER: OPEN
SAME_MAP_INTEGRAL_METRIC_RANK_RELATIVE_EDGE: OPEN
H12_UNIFORM_WINDOW_SELECTED_RELATIVE_EDGE_SUPPLY: OPEN
SINGLE_GOOD_SCALE_SUFFICES: FALSE
U1_TO_LOG2_RANK_COMPARISON: PROVED
U1_TO_LOG2_INTEGRAL_SMITH_TRANSPORT: FALSE
U1_TO_LOG2_UNIFORM_MINOR_LOWER_BOUND: OPEN
SELECTED_RELATIVE_NODE_EDGE: CONDITIONAL_ON_FILTERED_CONGRUENCE_ESCAPE
SCHANUEL_PROVED: FALSE
```

## 1. The universal relative determinant

Let `Lambda_(A,B)` have its monomial basis.  Form the coefficient matrix

```text
M(P,U)=(q_(0,0),q_(0,1),q_(0,2),q_(1,0),q_(1,1),q_(1,2)). (1.1)
```

Every entry is integral-linear in the coefficient vector `c(P)` and
polynomial in `U`.  Hence every `r x r` minor is homogeneous of degree `r`
in `c(P)`.  For a six-row minor,

```text
deg_c Delta=6,             deg_U Delta<=3A,           (1.2)
```

because only the last three columns contain the translation parameter.
The calculation (0.1) proves that the selected low minor is a genuine
polynomial, so

```text
Omega_rank={P: Delta(P,U) is not identically zero}
```

is a nonempty Zariski-open cone over `Q`.

Suppose a same-owner packet `R_1,...,R_s` is fixed before choosing the
winning polynomial and every bounded integral combination remains in the
Roy halo after the evident triangle-inequality loss.  Put

```text
P(t)=sum_(a=1)^s t_a R_a.
```

If `Delta(P(t),U)` is not identically zero, ordinary multivariate
interpolation gives some

```text
t in {0,...,6}^s
```

for which it remains nonzero as a polynomial in `U`.  This is the exact
polynomial-grid escape statement.  It costs at most `6s` in norm and
therefore only `O(log s)` in logarithmic height/smallness when `s` is a
power of `N`.

The premise that the restriction is nonzero is essential.  A large packet
may lie wholly in the determinant hypersurface.  Dimension alone excludes
this only when one has an independently proved rank/codimension comparison
for the actual determinant locus or an explicit packet point outside it.

## 2. The stable 2-adic cylinder

At `U=1`, write `M_*` for (1.1) at `P_*`.  Its Smith form is

```text
Smith(M_*)=(1,1,1,1,2,108),                           (2.1)
```

so the cumulative 2-adic determinantal-divisor valuations are

```text
alpha_1,...,alpha_6=(0,0,0,0,1,3).                  (2.2)
```

All are strictly below four.  If (0.2) holds in a larger coefficient
lattice, then

```text
M(P_N,1) == embedded M_* (mod 16).                    (2.3)
```

For every `k`, corresponding `k`-minors are congruent modulo 16.  A minor
of `M_*` attaining `alpha_k<4` keeps exactly that valuation, while no other
minor can acquire valuation below `alpha_k`.  Therefore all six values in
(2.2) are unchanged.  Rows outside the six low monomials are zero for
`P_*` and divisible by 16 for `P_N`, so they cannot lower a valuation below
four.  This proves (0.3).

The old-node three-column packet has 2-adic Smith factors `(1,1,1)` and
remains 2-saturated under (2.3).  Since the six columns have rank six, the
relative quotient by the old-node saturation has no kernel and its cokernel
is the same 2-primary saturation quotient.  This proves (0.4).

There is also a direct mark proof, stronger than merely reading a Smith
form.  Let

```text
a=(-2,-2,-4,2,3,-1)^t,       chi=coefficient_of_Z mod 2. (2.4)
```

For the toy packet,

```text
M_* a=18 e_Z.                                        (2.5)
```

Write `M(P_N,1)=M_*+16E`, allowing the additional rows of `M_*` to be zero.
Then

```text
x_N=M(P_N,1)a/2=9e_Z+8Ea                            (2.6)
```

is integral and `2x_N` is a raw boundary.  Moreover `chi` annihilates the
raw packet and the old-node saturation modulo two, while

```text
chi(x_N)=1 mod 2.                                    (2.7)
```

Thus the image of `x_N` in the relative edge has exact order two.  This is
the deformation of the labelled `9[Z]` mark; it does not choose a generator
after Smith normalization.

Modulo 16 is a convenient uniform modulus because every cumulative
valuation in (2.2) is below four.  It is not claimed to be minimal.

## 3. Why rank escape is not Smith escape

The good-rank condition is characteristic-zero and open.  The marked
condition is locally constant on a nonempty 2-adic cylinder.  These are
different geometries.

For example, an integral square matrix can have nonzero determinant and
odd determinant.  Its cokernel then has no 2-primary class at all.  A
Schwartz--Zippel estimate, Combinatorial Nullstellensatz, or a
`packet rank > polynomial degree` argument can find a point off
`Delta=0`; none forces

```text
v_2(determinantal divisors)=(0,0,0,0,1,3).           (3.1)
```

For the richer toy Smith type, define the good set

```text
G_16^Pstar={c mod 16: orbit packet has (3.1) and chi-mark nonzero}. (3.2)
```

The class of `P_*` lies in `G_16^Pstar`, so this set is nonempty.  The HNF
attachment only requires an exact labelled order-two class.  Let
`G_16^mark` be the larger set where the six-column packet has rank six, the
old packet is 2-saturated, and a specified half-boundary is detected by a
mod-two terminal character.  Then `G_16^Pstar` is contained in
`G_16^mark`; the extra `Z/4` factor is useful but not required for that map.

However, production also lies in an origin-filtered linear submodule.  Put

```text
J_T(P)=((D^hP)(0,1))_(0<=h<T).                       (3.3)
```

Integrality plus Roy smallness gives `J_T(P_N)=0` over `Z` through
`T=N^(27/20-o(1))`.  Already its first coordinate excludes the `P_*`
cylinder:

```text
J_1(P_*)=P_*(0,1)=3 not==0 mod 16.                   (3.4)
```

The relevant local existence problem is therefore

```text
G_16^mark intersect ker(J_T mod 16) != empty.         (3.5)
```

Nonemptiness of `G_16^Pstar` alone says nothing about (3.5).  As `T` and the
coefficient box grow, (3.5) is a structured finite-ring incidence theorem,
not the fixed six-coefficient calculation of Section 2.

It is not empty in the first nontrivial filtered model.  In bidegree
`(3,2)`, the explicit polynomial

```text
P_dag=
 -4W^2Z^3+6W^2Z^2+15W^2Z-9W^2
 -10WZ^3-15WZ^2-12W
 +Z^3+3Z^2+15Z+21                                  (3.6)
```

satisfies

```text
(D^hP_dag)(0,1)=0,             0<=h<6,
Smith(M(P_dag,1))=(1,1,1,1,1,2),
Smith(M_old(P_dag,1))=(1,1,1).                       (3.7)
```

The last new-node column is even.  Its half is integral and is detected
modulo two by the coefficient-of-`W` character, so it gives an explicit
relative order-two class.  Thus origin filtering and a marked relative edge
are compatible; the obstruction is uniform depth and selection, not a
formal incompatibility.

There is an explicit construction for arbitrary depth:

```text
P_(dag,r)=Z^r P_dag.                                  (3.8)
```

It has origin order at least `r+6`, and
`T4-FILTERED-SEED-MULTIPLICATION-UNIFORM-SMITH-THEOREM.md` proves for every
`r>=0` that the old block is primitive, the full Smith form is
`(1,1,1,1,1,2)`, and the half-column mark is detected by coefficient-of-`W`
modulo two.  Thus an ambient filtered marked residue exists at every depth.
The Roy-small packet must still be proved to hit its residue.

## 4. Same-owner theta packet interface

Let `K_N` be the actual balanced Roy body and let

```text
R_1,...,R_s in K_N intersect Lambda_N               (4.1)
```

be a packet for which all required node/jet values use the same analytic
operator and the same object key.  If there are a filtered good residue
`g_N` and integers such that

```text
g_N in G_16^mark intersect ker(J_T mod 16),
0<=t_a<16,       sum t_a R_a == g_N (mod 16),        (4.2)
```

then

```text
P_N=sum t_a R_a                                (4.3)
```

satisfies the filtered good cylinder.  It has coefficient norm at most
`15s` times the packet bound and every Roy halo value is at most `15s`
times the common halo bound.  For `s=N^(O(1))`, both losses are
`exp(o(N^u))`; thus the same smallness owner survives.  Dividing (4.3) by
its coefficient gcd is not allowed, because it can destroy (4.2).

This gives the precise positive theorem:

```text
FilteredCongruenceCylinderThetaEscape(N):
  packet       actual Roy-small R_1,...,R_s under one owner;
  template     g_N lies in G_16^mark intersect ker(J_T mod 16);
  reduction    g_N belongs to span_(Z/16){R_a mod 16};
  complexity   s=N^(O(1));
  conclusion   one selected P_N has the rank-six relative edge and a
               labelled order-two mark; membership in G_16^Pstar gives
               the stronger Z/2+Z/4 primary homology.
```

The fixed choice `g_N=P_*` is forbidden by (3.4).  Current Roy theory
supplies many independent vectors over `Q`, but neither the template line
nor the reduction line.  Rational independence does not imply reduction rank: a
full-rank sublattice may lie in `2 Lambda_N`.  Nor does the homogeneous
box collision argument solve the affine target (4.2); differences of two
vectors in one residue class have residue zero.

Consequently the exact remaining gate is

```text
G_16^mark intersect ker(J_T mod 16) intersect
image(L_N -> Lambda_N/16 Lambda_N) is nonempty,       (4.4)
```

where `L_N` is generated by actual Roy-small vectors with the required
common halo.  This is weaker than surjectivity, but it is genuine
inhomogeneous quotient escape.  A multilevel theta construction would close
the gate if its associated-graded packet were proved to contain (4.4), not
merely to have large characteristic-zero rank.

### 4.1 Same-map three-ledger requirement

The Rubinstein v2 family-slope methodology rules out assembling the three
needed facts from unrelated packets.  Here one must emit a single based map

```text
Phi_N:(Z/16)^s -> Lambda_N/16 Lambda_N,
Phi_N(t)=sum t_a R_a,                                  (4.5)
```

with three ledgers attached to the same labelled columns `R_a`:

1. **integrality:** `Phi_N` hits (4.4), and the resulting orbit map has the
   claimed Smith factors and half-boundary character;
2. **metric:** every `R_a`, and hence the bounded winning combination, has
   the common Roy halo and a costed analytic relative-edge norm;
3. **rank/overlap:** the reduction image of this very `Phi_N` meets the
   filtered good set, or a family second-moment theorem forces such a hit.

An integral packet with no halo, an analytic packet with a different
reduction map, and an abstract rank computation cannot be spliced.  The
finite seed (3.6) closes only the first ledger in a toy window.  The current
corpus does not emit (4.5) with all three ledgers.

### 4.2 H12-style window supply

One-scale existence is also insufficient for an asymptotic product-formula
consumer.  The required quantifier is a separate theorem:

```text
UniformSelectedRelativeEdgeWindow:
  for every sufficiently large Z,
  there exists N in [Z,Z^(3/2)] and one map Phi_N as in (4.5)
  satisfying integrality, metric and rank with constants independent of N
  inside the window, and with the same HNF/relative-edge object key.
                                                               (4.6)
```

The constants controlling packet size, halo loss, Smith modulus, analytic
minor inverse and comparison maps must be chosen before `N` in the window.
Neither the fixed `P_*` cylinder nor the finite filtered seed supplies this
quantifier.  This is the direct analogue of the RH draft's H12 gate.

## 5. The `U=1` and `U=log 2` fibres

Under (0.2), the low minor at `U=1` is congruent to `216` modulo 16 and has
exact 2-adic valuation three.  Hence `Delta(P_N,U)` is a nonzero polynomial
with integer coefficients.  The Hermite--Lindemann theorem implies that
`log 2` is transcendental: if it were a nonzero algebraic number, its
exponential could not equal the algebraic number `2`.  Therefore (0.5)
holds with no numerical approximation.

This conditional calculation gives a common relative family over `Z[U]` and nondegenerate base
changes at both parameters.  It does not identify their integral
homologies.  At `U=1` one can take Smith normal forms over `Z`; at
`U=log 2` the matrix is real/transcendental and its cokernel as a real
linear map is zero.  Any consumer of the finite mark must therefore retain
the formal family or an arithmetic fibre and use a separately typed period
comparison.  Substitution alone cannot carry the torsion class into the
analytic fibre.

Nor does transcendence supply a quantitative separation estimate uniform
in `P_N`.  For `P_*`, the absolute value of the determinant at `log 2` is
approximately `0.00530458538`, already much smaller than its integral-fibre
value.  A metric consumer needing an inverse must add a transcendence
measure for the varying polynomial `Delta(P_N,U)` and charge its degree and
height; the present result owns rank only.

## 6. Reproduction

Run

```powershell
python computations/check_t4_selected_pn_relative_edge_congruence_escape.py
```

The checker uses matrices of size at most `8 x 6`.  It reconstructs the
universal orbit packet, verifies (0.1), all Smith and determinantal-divisor
valuations, the half-boundary mark, congruence stability on exact finite
perturbations including extra high rows, polynomial-grid escape in finite
models, the incompatibility `P_*(0,1)=3` with the Roy origin filter, and the
report status contract.
