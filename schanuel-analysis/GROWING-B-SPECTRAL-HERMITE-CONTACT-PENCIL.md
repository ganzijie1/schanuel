# Growing-B spectral-Hermite contact pencils

Date: 2026-11-28

## 0. Verdict

Let

\[
 D=\partial_Z+W\partial_W
\]

and evaluate all jets at the single fixed integral node `W=1`.  For every
pair of integers

\[
 1\le B\le A,
\]

there is an affine pencil

\[
 P_T=F-TG\in\mathbf Z[T,Z,W],\qquad
 \deg_ZP_T\le A,quad \deg_WP_T\le B,             \tag{0.1}
\]

such that, for the `K=A+1` **consecutive genuine jets**

\[
 q_k(T,Z)=(D^kP_T)(Z,1),\qquad 0\le k<K,          \tag{0.2}
\]

the adjacent primitive-Pluecker defect is at least `B`.  Equivalently,
with the sign convention

\[
 h_{\rm cert}(M)=
 \log\|\operatorname{pl}_{\rm prim}S_+(M)\|_2-
 \log\|\operatorname{pl}_{\rm prim}S(M)\|_2,     \tag{0.3}
\]

one has

\[
 h_{\rm cert}(M)\ge B\log|M|+O_{A,B}(1)          \tag{0.4}
\]

as `|M|` tends to infinity outside a finite set.  Thus the defect is
positive in precisely the direction that obstructs an additive upper
bound.  Since

\[
 B\ge {AB\over A+1}={AB\over K},                  \tag{0.5}
\]

this proves the requested lower-bound scale on an anisotropic infinite
subfamily.  In particular

\[
 A=m^2,\qquad B=m,\qquad K=m^2+1                 \tag{0.6}
\]

has `B/K -> 0`, `AB/K ~ m -> infinity`, and defect at least `m`.

```text
GROWING_B_FIXED_NODE_SAME_SOURCE_FAMILY:          PROVED
FIXED_NODE_CAN_BE_INTEGRAL_W_EQ_1:                PROVED
ALL_K_CONSECUTIVE_D_JETS:                         PROVED
NUMBER_OF_PRESCRIBED_CONTACT_FIBERS:              B+1
NONCONSTANT_PROLONGATION_GCD:                     ONE
FULL_PROLONGATION_GCD_DIVISIBLE_BY:               PRODUCT(T-t_i)
PRIMITIVE_ADJACENT_DEGREE_DEFECT:                 AT_LEAST_B
ANISOTROPIC_AB_OVER_K_TENDS_TO_INFINITY:          PROVED
ACTIVE_K_MUCH_GREATER_THAN_A_WINDOW:              OPEN
SCHANUEL_PROVED:                                  FALSE
```

The result does not yet cover the active window `K-A -> infinity`.  It
does prove that growing spectral degree does not force the contact factors
to cancel in `S_+`.

## 1. The invariant and the two prolongations

Let `C(T)` be the `(A+1) by K` coefficient matrix of the polynomials (0.2)
in `1,Z,...,Z^A`.  Here `K=A+1`, so `C(T)` is square.  Let `S(C)` be the
coefficient matrix of all `q_k,Zq_k` in `Q[Z]_{<=A+1}`, and let `S_+(C)` be
obtained by deleting its constant-coefficient row.  If `M(T)` has generic
full row rank, define

\[
 \deg\operatorname{pl}_{\rm prim}M
 =\max_I\deg\det M_I-
   \deg\gcd_I(\det M_I).                          \tag{1.1}
\]

The defect used below is

\[
 \delta(P_T)=
 \deg\operatorname{pl}_{\rm prim}S_+(C)-
 \deg\operatorname{pl}_{\rm prim}S(C).           \tag{1.2}
\]

This fixes both the normalization and its sign.

## 2. A square spectral-Hermite interpolation map

Put

\[
 E_{A,B}=\{H\in\mathbf Q[Z,W]:
             \deg_ZH\le A,\ \deg_WH\le B\}.
\]

Its dimension is `(A+1)(B+1)`.  For a rational number `lambda`, define

\[
 J_\lambda(H)=
 ((D^kH)(\lambda,1))_{0\le k\le A}.              \tag{2.1}
\]

There exist `B+1` distinct rational numbers
`lambda_0,...,lambda_B` for which

\[
 J=(J_{\lambda_0},\ldots,J_{\lambda_B}):
 E_{A,B}\longrightarrow(\mathbf Q^{A+1})^{B+1}  \tag{2.2}
\]

is an isomorphism.

Here is a determinant proof, included to exclude a generic-interpolation
assumption.  On the monomial `Z^aW^j`, the `(lambda,k)` entry is

\[
 (\partial_Z+j)^kZ^a\big|_{Z=\lambda}.           \tag{2.3}
\]

Take `lambda_i=epsilon mu_i` and coalesce `epsilon` to zero.  The first
nonzero coefficient of the determinant is, up to a nonzero confluent
Vandermonde factor in the distinct `mu_i`, the determinant of

\[
 M_{(s,k),(j,a)}=
 \begin{cases}
 a!\binom{k}{a-s}j^{k-a+s},&a\ge s,\ k\ge a-s,\\
 0,&\text{otherwise},
 \end{cases}                                     \tag{2.4}
\]

where `0<=s,j<=B` and `0<=k,a<=A`.  Falling-factorial elimination in the
`j` columns gives

\[
 |\det M|=
 \left(\prod_{a=0}^A a!\right)^{B+1}
 |\Delta(0,\ldots,B)|^{A+1}R_{A,B},              \tag{2.5}
\]

with

\[
 R_{A,B}=
 \prod_{i=0}^{\lfloor(B-1)/2\rfloor}
 \left(
 {\binom{A-i}{B-2i}\over\binom{B-i}{B-2i}}
 \right)^{B-2i}>0.                               \tag{2.6}
\]

Thus the determinant in (2.2) is a nonzero polynomial in `epsilon`.
Choose any sufficiently general nonzero rational `epsilon`; then all
`lambda_i` are rational and (2.2) is an isomorphism.  Notice the sharp
boundary exposed by this proof: the displayed square coalescent determinant
vanishes when `B>A`.  The construction only claims `B<=A`.

## 3. Installing `B+1` contact fibers in one pencil

Choose distinct integers `t_0,...,t_B`.  For any `G in E_(A,B)`, the
isomorphism (2.2) gives a unique `F in E_(A,B)` satisfying

\[
 J_{\lambda_i}(F)=t_iJ_{\lambda_i}(G)
 \quad(0\le i\le B).                              \tag{3.1}
\]

Set `P_T=F-TG`.  Equations (2.1) and (3.1) give

\[
 (D^kP_{t_i})(\lambda_i,1)=0
 \quad(0\le k\le A).                             \tag{3.2}
\]

These are contacts of all `K=A+1` consecutive jets, not independently
chosen polynomial tuples.

For generic rational `G`, the span at every prescribed contact is exactly

\[
 \operatorname{span}\{q_k(t_i,Z)\}
 =(Z-\lambda_i)\mathbf Q[Z]_{\le A-1}.           \tag{3.3}
\]

The relevant open condition is nonempty.  Indeed, write

\[
 E_A(X)=\sum_{a=0}^A{X^a\over a!},\qquad
 H_i=W-E_A(Z-\lambda_i).                          \tag{3.4}
\]

Along the `D`-orbit through `(lambda_i,1)`, (3.4) becomes
`e^s-E_A(s)=O(s^(A+1))`, so `J_(lambda_i)(H_i)=0`.  Moreover its jets at
`W=1` are `1-E_A^(k)(Z-lambda_i)`; for `0<=k<A` they triangularly span
`(Z-lambda_i),...,(Z-lambda_i)^A`, while the last jet is zero.  Hence
(3.3) holds for `H_i`.

The map `G -> P_(t_i)` is onto `ker J_(lambda_i)`: prescribe arbitrary
jet data for `G` at `lambda_i`, and at every other node put

\[
 J_{\lambda_l}(G)=
 {J_{\lambda_l}(H_i)\over t_l-t_i}.               \tag{3.5}
\]

Then `F=H_i+t_iG` satisfies (3.1).  Thus (3.3) is a nonempty Zariski-open
condition for each `i`; their finite intersection is nonempty.

## 4. Why the deleted-row factors do not reappear

There is one further generic condition: `S_+(C(T))` must have full row rank
for every `T`.  The following avoidance lemma supplies it.

**Deleted-row avoidance lemma.**  For `1<=B<=A`, the locus

\[
 \mathcal B_+=\{H\in E_{A,B}:
       \operatorname{rank}S_+(C_H)<A+1\}          \tag{4.1}
\]

has codimension at least two.

To see the dimension count directly, a left annihilator
`y=(y_1,...,y_(A+1))` of `S_+` says that both functionals

\[
 L_0=(y_1,\ldots,y_{A+1}),\qquad
 L_1=(0,y_1,\ldots,y_A)                           \tag{4.2}
\]

annihilate all `A+1` jets.  A uniform rank-`A+2` assertion here would be
false, so the annihilator must be stratified.  Let `ell` be the length of
the smallest terminal coordinate interval containing the support of `y`;
that projective stratum has dimension at most `ell-1`.
Falling-factorial elimination in the `j=0,...,B` spectral blocks gives the
exact constraint rank

\[
 \min\{(B+1)\ell,\ 2(A+1)\}.                     \tag{4.3}
\]

Before saturation, rank minus stratum dimension is
`(B+1)ell-(ell-1)=B ell+1>=2`; after saturation it is at least
`2(A+1)-A=A+2`.  The first stratum `ell=1` is exactly vanishing of the
whole leading `Z^A` spectral row and has codimension `B+1`.  Taking the
finite union of the strata proves the lemma, including `B=1`.

For `T` different from all `t_i`, (3.1) gives

\[
 J(P_T)=\operatorname{diag}(t_i-T)J(G).           \tag{4.4}
\]

Consequently `G -> P_T` is an isomorphism of `E_(A,B)`.  The incidence of
pairs `(G,T)` with `P_T in mathcal B_+` has codimension at least two before
the one-dimensional `T` is allowed, hence its projection to the `G`-space
is proper.  At `T=t_i`, (3.3) implies that the full prolongation has image
`(Z-lambda_i)Q[Z]_(<=A)`, and projection away from the constant coordinate
is injective.  Thus `S_+` is full row rank there as well.

It follows that there is a nonempty Zariski-open set of `G` for which

\[
 \gcd\maxmin S_+(C)=1.                            \tag{4.5}
\]

The open condition that `C_G` is invertible is also nonempty: the witness
`G=WZ^A` has jets `(partial_Z+1)^kZ^A`, `0<=k<=A`, which form a basis of
`Q[Z]_(<=A)`.  All the opens used above are defined over `Q`.  Since affine
space over the infinite field `Q` has Zariski-dense rational points, one
may choose a single rational `G` satisfying all of them.

## 5. Determinantal factors and the defect

At every prescribed fiber (3.3), `S(C(t_i))` has rank `A+1` in its
`A+2`-dimensional target.  Therefore every maximal minor vanishes at `t_i`
and

\[
 \prod_{i=0}^B(T-t_i)\mid\gcd\maxmin S(C).        \tag{5.1}
\]

Because `C_G` is invertible, the leading matrices `S(C_G)` and
`S_+(C_G)` have full row rank.  Their raw maximal-minor degrees are exactly
`A+2` and `A+1`.  Equations (4.5)--(5.1) now give

\[
 \deg\operatorname{pl}_{\rm prim}S_+=A+1,
 \qquad
 \deg\operatorname{pl}_{\rm prim}S
 \le A+2-(B+1)=A+1-B.                            \tag{5.2}
\]

Hence

\[
 \delta(P_T)\ge B.                               \tag{5.3}
\]

Extra full-prolongation factors, if present, only increase this lower
bound; they cannot reverse its sign because (4.5) has already removed the
deleted-row loophole.

All parameters selected above are rational, while the `t_i` are integers.
Multiplying `F` and `G` by one fixed common denominator gives (0.1) over
`Z` without changing any rank, gcd degree, or defect.  For integral
specializations `T=M`, `P_M` is integral and

\[
 \log H(P_M)=\log|M|+O_{A,B}(1).                  \tag{5.4}
\]

A primitive polynomial Pluecker vector has specialization content bounded
by a fixed nonzero Bezout integer.  Therefore (1.2) specializes to (0.3)
with slope `delta(P_T)`, proving (0.4).

## 6. Small exact certificate

For `A=3,B=2,K=4`, take `lambda=(1,2,3)`, `t=(2,3,4)`, and `G=WZ^3`.
The interpolation matrix has determinant `248832`.  The uniquely
interpolated pencil satisfies

\[
 \det C(T)=4(T-2)(T-3)(T-4)(27T-263).             \tag{6.1}
\]

Direct selected-minor certificates give

\[
 \gcd\maxmin S_+=1,
 \qquad
 \gcd\maxmin S=(T-2)(T-3)(T-4),                 \tag{6.2}
\]

and raw maximal-minor degrees `(4,5)`.  Thus the primitive adjacent degrees
are `(4,2)` and the defect is exactly `2=B`.

## 7. Reproduction

Run

```powershell
python computations/check_growing_b_spectral_hermite_contact_pencil.py
```

The checker verifies (2.4)--(2.6) on a parameter grid, constructs the exact
`A=3,B=2` pencil over `Q`, checks every prescribed contact and the determinant
(6.1), and uses two selected maximal minors on each side to certify (6.2)
and the raw degrees.  It does not enumerate large minor families.
