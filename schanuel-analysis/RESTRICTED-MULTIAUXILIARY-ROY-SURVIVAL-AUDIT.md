# Restricted multi-auxiliary Roy survival: exact jet blocks and the remaining quotient

Date: 2026-11-27

## 1. Verdict

The dimension obstruction in the raw independent-small-column audit is too
coarse for the actual Roy production rows.  The coefficient-linearized
endpoint is not an arbitrary map

```text
Q:F_(A,B) -> Y.
```

It is the vectorization of the coefficient-functorial tensor

```text
T_G:F_(A,B) -> Hom(S_Roy,R_G^sat),
T_G(P)=M_G(P).                                             (1.1)
```

Two exact submaps of (1.1) have now been isolated.

1. At the single Roy node `(m,n)=(0,1)`, the first `B+1` invariant jets
   form a square operator-Vandermonde block.  It is injective and has an
   explicit inverse of logarithmic norm

   ```text
   O(B log(A+B+2)).                                       (1.2)
   ```

2. The full scalar Roy node/jet matrix is a confluent collocation matrix for
   the real exponential-polynomial system

   ```text
   {(y+t)^i 3^j exp(jt): 0<=i<=A, 0<=j<=B}.
   ```

   This is an extended complete Chebyshev system.  Consequently any set of
   distinct nodes with total jet multiplicity at least
   `(A+1)(B+1)` gives a full-column-rank scalar sampling map.  The present
   Roy ranges satisfy this capacity inequality.

It follows that every rationally independent family of raw Waldschmidt
columns remains independent both in the coefficient-jet tensor endpoint and
in the complete raw analytic sampling space.  In particular, the previous
abstract possibility that the endpoint kills the *entire* short space does
not occur at either of these two actual maps.

This does not yet construct `GradedAlternatingRoyConsumer`.  The corpus has
no based map proving that the later relation/conormal/four-face totalization
retains this injective block, and full rank alone supplies neither a
subcritical lower singular-value bound in the actual weighted metric nor an
integer alternating return.  The remaining map is now precise:

```text
raw coefficient/analytic jet image
       --q_T4--> actual totalized T4 endpoint.             (1.3)
```

The missing theorem is restricted injectivity and metrized content control
for `q_T4` on the selected short image, not generic survival through an
unspecified endpoint.

```text
COEFFICIENT_JET_RESTRICTED_SURVIVAL: PROVED
RAW_ANALYTIC_ROY_RESTRICTED_SURVIVAL: PROVED
ABSTRACT_R_CURVE_EQUALS_N^t0_RANK_OBSTRUCTION: INAPPLICABLE_TO_FULL_JET_TUPLE
CONTROLLED_SINGLE_NODE_COEFFICIENT_BLOCK_INVERSE: PROVED
ACTUAL_T4_TOTALIZATION_RESTRICTED_SURVIVAL: OPEN
ACTUAL_WEIGHTED_SMALL_SINGULAR_VALUE: OPEN
INTEGER_ALTERNATING_RETURN: OPEN
PRINCIPAL_THICKENED_SYMBOL_RANK: PROVED
PRINCIPAL_THICKENED_ACTUAL_FOUR_FACE_REALIZATION: OPEN
GRADED_ALTERNATING_ROY_CONSUMER: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. The real coefficient-linear endpoint

Write

```text
F_(A,B)=Z<Z^i W^j:0<=i<=A,0<=j<=B>,
P(Z,W)=sum_j p_j(Z)W^j,
D=partial_Z+W partial_W.                                 (2.1)
```

Let `G(U,V)` be the fixed irreducible two-log relation, let `rho_G` be the
declared saturated finite normal-form map, and use the production labels

```text
sigma_m(Z,W)=(mU+V,3*2^m).
```

For every source label `(m,k,h)`, the genuine coefficient tensor has entries

```text
T_G[(alpha;m,k,h),(i,j)]
 = coeff_alpha rho_G(h sigma_m(D^k(Z^iW^j))).             (2.2)
```

Thus `M_G(P)=T_G(P)` is linear in the coefficients of `P`, although the
selected endpoint `M_G(P)` is itself a map from production columns to
relation coordinates.  Treating `M_G(P)` as though it were a fixed linear
map from coefficient columns to the final T4 target confuses these two
levels.

Project the vectorized tensor (2.2) to the columns

```text
(m,k,h)=(0,k,1),          0<=k<=B.                       (2.3)
```

Before changing the relation-coordinate basis this gives

```text
J_(A,B,3)(P)=((D^kP)(V,3) mod G)_(0<=k<=B).              (2.4)
```

Since `y=log 3` is transcendental, the relation `G` cannot belong to
`Q[V]`; for a principal irreducible curve relation,

```text
(G) intersect Q[V]=0.                                    (2.5)
```

Therefore the polynomial coefficient block in `V` occurring in (2.4) is a
literal rational subblock of the relation quotient.  Integral content of
its embedding in the chosen saturated basis is a later finite-owner issue;
it does not affect rational injectivity.

## 3. Exact operator-Vandermonde block

Put `c!=0` and retain `c=3` for the actual node.  If the output polynomial
coefficients are ordered by `(k,d)` and the input coefficients by `(j,i)`,
then the square block of (2.4) is

```text
J[(k,d),(j,i)]
 = c^j binom(k,i-d) (i)_(i-d) j^(k-i+d),                 (3.1)
```

with the entry zero unless `0<=i-d<=k` and with `0^0=1`.
Equivalently, on `Q[Z]_(<=A)^(B+1)`,

```text
Y_k=sum_(j=0)^B c^j (partial+j)^k p_j.                   (3.2)
```

Set

```text
Z_h=sum_j c^j j^h p_j.
```

The block factorization is

```text
Y_k=sum_(h=0)^k binom(k,h) partial^(k-h) Z_h,
J=L_partial V_(0,...,B) diag(c^0,...,c^B).                (3.3)
```

Here `L_partial` is lower unitriangular and `V_(0,...,B)` is the ordinary
integer Vandermonde matrix.  Hence

```text
det J
 =[c^(B(B+1)/2) product_(j=1)^B j!]^(A+1) !=0.           (3.4)
```

This is the exact block matrix requested by restricted endpoint survival.
It is a submatrix of the vectorized coefficient-functorial production
endpoint, not a surrogate random frame.

The inverse is also explicit.  First undo the triangular differential
transform:

```text
Z_k=sum_(h=0)^k binom(k,h)(-partial)^(k-h)Y_h.            (3.5)
```

Then use the Lagrange polynomials for the integer nodes `0,...,B` to recover
`c^j p_j`.  Their denominators `j!(B-j)!` divide `B!`, so every entry of the
inverse coefficient matrix has denominator dividing

```text
d_(B,c)=c^B B!.                                          (3.6)
```

For the coefficient sup norm, (3.5) and Lagrange interpolation give the
convenient uniform bound

```text
||J^(-1)||_(infinity)
 <= H_(A,B):=(B+1)^(B+1)(A+1)^B,       |c|>=1.           (3.7)
```

Indeed `||partial^r||_infinity<=A^r`, and the sum of the absolute
coefficients of each unnormalized Lagrange numerator is at most
`(B+1)^B`.  The determinant in (3.4) is enormous, but the relevant inverse
cost is only

```text
log H_(A,B)=O(B log(A+B+2)).                             (3.8)
```

This is a concrete instance of common-bulk cancellation: charging the full
determinant would be the wrong height.

## 4. Consequence for all independent short columns

Let `P_1,...,P_r` be any rationally independent columns in `F_(A,B)`, in
particular the simultaneous short columns supplied by the affine-box
argument.  Since (3.4) is nonzero,

```text
wedge^r J(P_1,...,P_r) !=0.                              (4.1)
```

No position or genericity hypothesis on the short space is required.  If
`X` is their coefficient matrix and both sides use the natural coefficient
Euclidean norms, (3.7) yields

```text
||wedge^r JX||_2
 >= (sqrt((A+1)(B+1)) H_(A,B))^(-r)
       ||wedge^r X||_2.                                  (4.2)
```

For

```text
A=N^(t0+o(1)), B=N^(t1+o(1)), r=N^(rho+o(1)),
(t0,t1,rho,u)=(6/5,3/5,<=33/50,27/20),
```

the logarithmic loss in (4.2) has exponent at most

```text
rho+t1 <= 63/50 < 27/20=u.                              (4.3)
```

Thus the natural coefficient-jet block has a genuinely subcritical
restricted-angle cost even when charged once for all `r` columns.  This
does not include the unknown comparison to the actual T2 metric or the
integral content of a later T4 quotient.

## 5. Full raw analytic sampling is also injective

Put `x=log 2`, `y=log 3`, and

```text
f_P(t)=P(y+t,3 exp(t)).                                  (5.1)
```

Then the literal Roy rows satisfy

```text
f_P^(k)(mx)=(D^kP)(mx+y,3*2^m),                         (5.2)
```

and their matrix on the coefficient basis is

```text
A_Roy[(m,k),(i,j)]
 =3^j 2^(mj) sum_(a=0)^min(i,k)
   binom(k,a)(i)_a j^(k-a)(mx+y)^(i-a).                  (5.3)
```

The functions

```text
(y+t)^i 3^j exp(jt),       0<=i<=A, 0<=j<=B             (5.4)
```

form an extended complete Chebyshev system on the real line.  A short proof
uses induction on the frequencies.  Applying `(d/dt-B)^(A+1)` kills the
top frequency and, by repeated Rolle, lowers the number of zeros by at most
`A+1`; the remaining exponential polynomial has one fewer frequency.
Starting with ordinary polynomials proves that a nonzero member of (5.4)
has at most `(A+1)(B+1)-1` real zeros counted with multiplicity.

It follows that Hermite collocation at distinct real nodes is nonsingular
whenever the sum of the assigned multiplicities is

```text
L=(A+1)(B+1).                                           (5.5)
```

Consequently the rectangular matrix containing all rows

```text
0<=m<=M,       0<=k<=K
```

has full column rank as soon as

```text
(M+1)(K+1)>=L.                                          (5.6)
```

The standard exponents give

```text
s0+s1=97/50 > 9/5=t0+t1,                               (5.7)
```

so (5.6) holds for all sufficiently large `N`.  Hence the raw analytic Roy
map also preserves every independent short family.  The often quoted
`N^t0` curve-section rank counts one section; it cannot be used as the rank
of the complete node/jet tuple.

## 6. What this theorem does not supply

There are three strict boundaries.

First, full rank is not a useful lower singular-value estimate in the
normalized Roy metric.  The affine-box construction deliberately finds
many integral vectors whose analytic images are very small.  The ECT
argument proves only that their exterior image is nonzero.  Existing
confluent determinant estimates can charge a supercritical full-window
cost, so they cannot be inserted as the missing weighted bound.

Second, a scalar or rank-one contraction can destroy the new independence.
Even `J=I_2` followed by the row `[1,0]` has rank one.  Thus coefficient-jet
survival cannot be renamed a growing arithmetic determinant.  One must emit
the actual analytic minor and an integer/product-formula return on the same
object.

Third, rational injectivity does not own the integral relation-section
content.  For the primitive relation `2U-V`, the classes

```text
1,V,...,V^A
```

map to `1,2U,...,2^A U^A`; their index in the saturated `U`-power lattice is

```text
2^(A(A+1)/2).                                           (6.1)
```

This does not affect (4.1), but it proves that a saturated-basis comparison
and its Smith owner cannot be omitted.  A fixed-prime Groebner comparison
may control this cost per selected direction; that comparison has not been
attached to the actual totalized T4 basis.

## 7. Infinitesimal thickening gives the predicted rank, with qualifications

The same-endpoint graph-conormal repair is impossible: adjoining an identity
conormal component changes `S/(f)` into a different homology object.  The
honest replacement is the principal infinitesimal thickening `S/(f^H)`.
At the level of the selected Roy polynomial, this route has an exact positive
rank theorem.

Let

```text
S=Q[U,V],       f=G(U,V),       d=deg f,
Y_h(P)=(D^hP)(V,3) in Q[V].                              (7.1)
```

For `1<=H<=B+1`, define the explicit thickened production map

```text
Theta_H(P)=sum_(h=0)^(H-1) f^h Y_h(P) mod f^H.            (7.2)
```

This is not the forbidden graph enlargement of `S/(f)`: its target really is
the new endpoint `S/(f^H)`.  The map

```text
(q_0,...,q_(H-1)) |-> sum_h f^h q_h mod f^H,
q_h in Q[V],                                               (7.3)
```

is injective.  If a sum in (7.3) vanishes, reduction modulo `f` gives
`q_0=0` because `(f) intersect Q[V]=0`; division by `f` and induction gives
all remaining `q_h=0`.

The first `H` rows of the operator matrix in Section 3 have exact rank

```text
H(A+1).                                                    (7.4)
```

Indeed the columns `j=0,...,H-1` form the square operator-Vandermonde minor

```text
det=[3^(H(H-1)/2) product_(j=1)^(H-1)j!]^(A+1).           (7.5)
```

Equations (7.3)--(7.5) prove

```text
rank_Q Theta_H=H(A+1),                H<=B+1,
rank_Q Theta_H=(A+1)(B+1),            H>=B+1.             (7.6)
```

Thus the expected symbol rank is not merely a Hilbert-function heuristic for
a principal relation: it is realized by one explicit map using the same
`P` and its actual invariant Roy jets.

The cutoff is also explicit.  Since

```text
deg(f^hY_h)<=A+hd,                                        (7.7)
```

the literal target must retain degree `A+(H-1)d`.  For a fixed relation and
`H=N^(rho+o(1))` with `rho<=33/50<t0`, this is an `o(A)` forward halo.  If one
insists on the old degree-`A` cutoff, the top `hd` coefficient rows are cut
off and (7.6) cannot be quoted unchanged.

The ordinary Hilbert calculation agrees with this construction.  For a
principal nonzerodivisor,

```text
gr_f(S/(f^H))
 =direct_sum_(h=0)^(H-1) (f^h)/(f^(h+1))
 =direct_sum_(h=0)^(H-1) S/(f),                           (7.8)
```

and, in total degree at most `T`,

```text
dim S_(<=T)/(f^H)
 =binom(T+2,2)-binom(T-Hd+2,2)
 =Hd T-O_d(H^2),             Hd<=T.                      (7.9)
```

The shifted cutoff in (7.7), rather than the unshifted slogan
`H times curve rank`, is the actual finite statement.

Now put `H=N^(rho+o(1))`.  From (7.6), the thickened rank exponent is

```text
min(t0+t1,t0+rho).                                       (7.10)
```

It beats the affine-box exceptional codimension exponent `2u-1=17/10`
exactly when

```text
rho>1/2.                                                  (7.11)
```

At `rho=33/50`, (7.6) has already reached the full coefficient rank
`N^(9/5+o(1))`, above `N^(17/10+o(1))`.  The sharp dimension lemma therefore
forces more than `N^(rho+o(1))` independent short images in (7.2).

The operator inverse and multiplier costs are compatible at the formal
symbol level.  The first-`H` inverse has denominator dividing
`3^(H-1)(H-1)!` and logarithmic norm `O(H log(A+H))`; multiplication by
`f^h` adds degree and logarithmic coefficient height `O_f(H)`.  If both the
jet depth and selected packet rank have exponent `rho<=33/50`, the repeated
operator-angle cost has exponent at most

```text
2rho<=33/25 < 27/20=u.                                  (7.12)
```

This is a favorable budget calculation, not yet a T2 metric identity.

There are four remaining qualifications.

1. The map (7.2) has not been installed in the literal arbitrary-relation
   production/four-face totalization.  Its target, halo and returned faces
   are new endpoint data.
2. Evaluation on the reduced relation kills every layer `f^h`, `h>=1`.
   The useful rows are normal/divided-Hasse coefficient readouts.  On the
   displayed image they return exactly the Roy-small values `Y_h(P)(x,y)`,
   but an intrinsic integral readout on the full saturated endpoint needs a
   conormal splitting or a relative return theorem.
3. The submodule (7.3) can have nontrivial integral index in the saturated
   relation basis.  Rational rank (7.6) does not own its Smith content.
4. For a higher-codimension arbitrary relation prime, (7.8) is replaced on
   an lci chart by symmetric powers of `I/I^2`.  Localization, torsion,
   strict cutoff and descent back to the actual integral endpoint remain to
   be proved.  The principal theorem covers the two-log height-one branch,
   not the full Schanuel quantifier.

Accordingly `ActualThetaJetEndpointRank` is proved for the explicit
principal thickened production map (7.2), but remains open for the declared
all-prime T4 endpoint.

## 8. Narrowed missing theorem

Let `S_short` be the actual simultaneous affine-box short span, let
`J_short` denote either injective map proved above, and let `q_T4` be the
still-unemitted based comparison from that raw production object to the
actual relation/conormal/four-face totalization.  The remaining survival
statement is exactly

```text
TotalizedRestrictedRoySurvival(N,p,r):
  object_binding       same P_i, relation prime, Roy labels and T4 labels;
  comparison_map       explicit based q_T4 on the complete jet block;
  kernel_disjointness  dim q_T4(J_short(S_short)) >= r;
  integral_content     Smith/Pluecker owner of the selected r-image;
  weighted_angle       r-th restricted singular value in the actual T2
                       pullback metric, with total log loss o(r N^u);
  analytic_minor       r Roy-controlled scalar rows with nonzero exterior;
  arithmetic_return    one nonzero integer/algebraic determinant and all
                       denominators/conjugates charged once.
```

`kernel_disjointness` is no longer an arbitrary-position question before
`q_T4`: it is already proved there.  The first missing datum is the literal
map `q_T4`; after it is emitted, the exact finite test is the rank of its
restriction to the displayed operator-Vandermonde image.  The weighted
angle and arithmetic return remain separate even if that rank test passes.

## 9. Reproduction

Run:

```powershell
python computations/check_restricted_multiauxiliary_roy_survival.py
```

The checker constructs (3.1) with exact integers, verifies (3.4), the
factorization, inverse denominators and the constructive recovery formulas
for small windows.  It also verifies the thickened rank formula (7.6), the
shifted principal Hilbert sum (7.9), exact finite restricted-rank examples,
the rank-one contraction warning, the relation-section index (6.1), the
parameter inequalities, and all scope/status anchors.  Its largest matrix
is `16 x 16`.
