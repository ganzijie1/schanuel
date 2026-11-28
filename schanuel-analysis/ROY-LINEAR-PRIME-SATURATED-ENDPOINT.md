# Roy endpoint over the noncoordinate linear-prime family

Date: 2026-11-26

## 1. Scope and verdict

Fix an integer `s` and the noncoordinate principal prime

```text
q_s=V-sU,                 p_s=(q_s) subset Z[U,V].          (1.1)
```

This note constructs, for every finite degree, a saturated integral normal
form, a complete coefficient-bearing source label set, a four-face label
complex, and literal lowering matrices.  Every production column is made
from one and the same selected Roy polynomial `P`; no canonical replacement
of `P` is used.  The construction works uniformly in all integer values of
`s`, and `(V-U)` is the specialization `s=1`.

The main new point is that source lowering is made closed by retaining the
finite derivative collar

```text
P, partial_Z P, ..., partial_Z^A P,     A=deg_Z P.          (1.2)
```

This gives an exact same-`P` intertwining matrix.  Merely keeping the
columns of `P` itself would not be lowering-stable.

The result is a genuine all-parameter primitive-linear-prime supplier.  It
is not an arbitrary-prime supplier: a unimodular linear relation coordinate,
a length-one split resolution, and a tangent derivation are essential.  Nor
does the four-face label complex
constructed below provide the production returned-face homotopy required
by FFR-1--FFR-7.  FREA and Schanuel are not claimed.

## 2. Saturated normal form in every degree

Let `A_D` be the lattice of polynomials of total degree at most `D`, and let

```text
T_D=<1,U,...,U^D>_Z,
rho_(s,D):A_D -> T_D,       f(U,V) |-> f(U,sU).              (2.1)
```

Multiplication by `q_s` gives

```text
mu_(s,D):A_(D-1) -> A_D,    h |-> (V-sU)h.                  (2.2)
```

**Theorem 2.1.**  For every `D>=0`,

```text
0 -> A_(D-1) --mu_(s,D)--> A_D --rho_(s,D)--> T_D -> 0      (2.3)
```

is split exact over `Z`.  In particular `ker rho_(s,D)` is exactly
`q_s A_(D-1)`, not merely its rational saturation, and `T_D` is the actual
saturated quotient lattice.

**Proof.**  Divide successively by the monic polynomial `V-sU`, treating
`V` as the main variable.  The remainder is uniquely in `Z[U]` and is
exactly `f(U,sU)`.  In the ordered bases consisting first of
`1,U,...,U^D` and then the monic `V`-leading columns
`q_s U^iV^j`, the combined map

```text
[section | mu_(s,D)]:T_D direct_sum A_(D-1) -> A_D          (2.4)
```

is unitriangular.  Hence its determinant is `1`.  `square`

Thus the production normal-form tensor from
`ROY-COEFFICIENT-FUNCTORIAL-PRODUCTION-ENDPOINT.md` is now literal:

```text
rho_N=rho_(s,D),
rho_N(U^iV^j)=s^j U^(i+j).                                  (2.5)
```

No Smith localization is hidden in (2.5).

### 2.1 Arbitrary primitive homogeneous linear prime

The construction is not restricted to a monic equation.  Let

```text
q_(alpha,beta)=beta V-alpha U,       gcd(alpha,beta)=1,     (2.6)
```

and choose Bezout integers `u,v` with `u beta+v alpha=1`.  Put

```text
X=uU+vV,            Q=beta V-alpha U.                      (2.7)
```

The change `(U,V) -> (X,Q)` has determinant `1`, with inverse

```text
U=beta X-vQ,        V=alpha X+uQ.                           (2.8)
```

Consequently `Z[U,V]=Z[X,Q]` as based polynomial lattices.  Division by
`Q` is integral, the quotient basis is `(1,X,...,X^D)`, and

```text
rho_(alpha,beta)(U^iV^j)=beta^i alpha^j X^(i+j).            (2.9)
```

Thus (2.3) remains split exact, with determinant `1`, for every primitive
homogeneous linear prime.  The family `(V-sU)` is the chart
`(alpha,beta,u,v)=(s,1,1,0)`.

## 3. Same-selected-polynomial production source

Write the selected Roy polynomial as

```text
P(Z,W)=sum_(0<=i<=A,0<=j<=J) p_(i,j) Z^i W^j.              (3.1)
```

Let `D_ZW=partial_Z+W partial_W`, let `w_m=3*2^m`, and set

```text
sigma_m(F)=F(mU+V,w_m).                                     (3.2)
```

For fixed cutoffs `0<=m<M`, `0<=k<=K`, `0<=n<=H`, retain the
complete derivative collar `0<=a<=A`.  The live and relation labels are

```text
x=(m,k,n,a,epsilon),       epsilon in {0,1},
h_x=U^n q_s^epsilon,                                      (3.3)
C_x(P)=h_x sigma_m(D_ZW^k partial_Z^a P).
```

The ambient degree cutoff is `D=H+A+1`; the `epsilon=1` columns are literal
relation boundaries and reduce to zero.  The quotient endpoint is

```text
Phi_(s,P)[U^r,x]
 =[U^r] rho_(s,D)(C_x(P)),       epsilon=0,                 (3.4)
Phi_(s,P)[U^r,x]=0,              epsilon=1.
```

Every entry of (3.4) is an integer linear form in the same coefficients
`p_(i,j)`.  Therefore it is the contraction of one fixed integer tensor
with the selected Roy vector.  The relation columns and their labels are
retained even though their quotient images vanish; deleting them would
erase the based relation resolution.

The four production faces are labelled without ambiguity by

```text
F_mult^-: n=0,       F_mult^+: n=H,
F_jet^- : k=0,       F_jet^+ : k=K.                        (3.5)
```

Intersections carry all simultaneous labels, including `epsilon` and `a`.
Thus corners are not silently assigned to only one face.

### 3.1 Evaluation augmentation

Let `(xi,eta)` be the selected relation point with
`beta eta-alpha xi=0`, and put `tau=u xi+v eta`.  The inverse formulas
(2.8) give `(xi,eta)=(beta tau,alpha tau)`.  Hence evaluation factors
through the same saturated normal form:

```text
ev_(xi,eta)=ev_tau rho_(alpha,beta),
ev_(xi,eta)(Qh)=0.                                         (3.6)
```

On a production label its value is literally

```text
tau^n D_ZW^k partial_Z^a P((m beta+alpha)tau,w_m)           (3.7)
```

for `epsilon=0`, and zero for `epsilon=1`.  Thus the evaluation row uses
the same selected `P` and kills the actual relation boundaries; no second
representative is introduced after saturation.

## 4. Exact lowering matrices

Use the tangent derivation

```text
theta_s=partial_U+s partial_V,       theta_s(q_s)=0.         (4.1)
```

It induces ordinary `d/dU` on the quotient.  Direct differentiation gives
the all-parameter identity

```text
theta_s C_(m,k,n,a,epsilon)(P)
 =n C_(m,k,n-1,a,epsilon)(P)
  +(m+s) C_(m,k,n,a+1,epsilon)(P),                         (4.2)
```

where an out-of-range label is zero.  Define the integral source lowering
matrix `L_s` by the right side of (4.2), and define

```text
L_T(U^r)=r U^(r-1).                                        (4.3)
```

Then, on the full coefficient-bearing source and for the same selected
`P`,

```text
L_T Phi_(s,P)=Phi_(s,P) L_s.                               (4.4)
```

Both summands in (4.2) strictly reduce the weight

```text
wt(n,a)=n+(A-a).                                           (4.5)
```

Consequently repeated lowering terminates in at most `H+A+1` steps.  It
preserves `epsilon`; hence it commutes with the based relation differential
`mu_(s,D)`.  This proves literal lowering stability, rather than existence
of an unspecified preimage after localization.

For the general prime (2.6), replace `U^n` by `X^n` and use

```text
theta_(alpha,beta)=beta partial_U+alpha partial_V.          (4.5a)
```

Then `theta(X)=1`, `theta(Q)=0`, and the exact source matrix is obtained from

```text
theta C_(m,k,n,a,epsilon)
 =n C_(m,k,n-1,a,epsilon)
  +(m beta+alpha) C_(m,k,n,a+1,epsilon).                   (4.5b)
```

Hence saturation and lowering stability hold in every primitive linear
chart, not only after rationalizing a nonmonic relation.

There is also a jet shift

```text
J e_(m,k,n,a,epsilon)=e_(m,k+1,n,a,epsilon)                 (4.6)
```

for `k<K`; its missing `k=K+1` terms are exactly the upper jet face.  The
downshift has missing `k=-1` terms on the lower jet face.  These shift
matrices commute with `L_s`, because `D_ZW` commutes with `partial_Z`.

## 5. Complete four-face incidence labels

For each fixed `(m,a,epsilon)`, attach the standard cellular complex of the
rectangle `{0,...,H} x {0,...,K}`.  Its based cells are

```text
v_(n,k),
e^m_(n,k): v_(n,k)->v_(n+1,k),
e^j_(n,k): v_(n,k)->v_(n,k+1),
z_(n,k),                                                   (5.1)
```

and the integer incidence matrices are

```text
d_1 e^m_(n,k)=v_(n+1,k)-v_(n,k),
d_1 e^j_(n,k)=v_(n,k+1)-v_(n,k),
d_2 z_(n,k)=e^m_(n,k)+e^j_(n+1,k)
             -e^m_(n,k+1)-e^j_(n,k).                      (5.2)
```

Thus `d_1 d_2=0` integrally.  The four boundary edge sets are precisely
`n=0,n=H,k=0,k=K`, with the usual corner incidences.  Tensoring (5.2) with
the two-term based relation complex (2.3), using the total-complex sign,
gives explicit matrices whose consecutive products vanish.

This is the complete **label and incidence** supplier.  It must not be
confused with the stronger FFR returned-error statement.  To obtain that
statement one must still emit an ambient contraction `h` for the actual
Roy complex and prove that its truncation commutator factors through these
incidence cells.  No such `h` is asserted here.

## 6. Rank jump, return, localization, and costs

The derivative collar makes the adjacent rank jump visible.  For every
node `m`,

```text
rho C_(m,k,0,A,0)(P)
 =D_ZW^k(partial_Z^A P)(0,w_m) in Z.                       (6.1)
```

Hence, if any scalar in (6.1) is nonzero, `Phi_(s,P)` contains a nonzero
pure constant column.  If `B_(s,P)` denotes deletion of the constant row,
then

```text
rank Phi_(s,P)=rank B_(s,P)+1.                              (6.2)
```

The exact positive return and the exact localization denominator for the
declared primitive complement are computed on this same matrix:

```text
a_(s,P)=Delta_(r+1)(Phi_(s,P))/Delta_r(B_(s,P)),
r=rank B_(s,P),                                            (6.3)
```

followed by the Smith/complement formula

```text
D_(s,P)=lcm_i d_i/gcd(d_i,b_i).                            (6.4)
```

Here `d_i` are the nonzero Smith factors of `B` on a primitive complement
to a returned vector, and `b_i` are the constant-row coordinates in the
same Smith basis.  Equations (6.3)--(6.4) are constructive integer
algorithms; they do not replace `P` and do not use a rational normal form.

For completeness, the lattice proof of (6.3)--(6.4) is as follows.  The
kernel of an integral map to a free lattice is saturated.  On the rank-jump
stratum, the restriction of the constant row to `ker B` has image `aZ`;
the exterior determinantal-divisor identity gives exactly (6.3).  Choose a
primitive `e in ker B` with `c(e)=a`, split

```text
ker B=Ze direct_sum K_0,       S=Ze direct_sum S_0,         (6.4a)
```

with `K_0 subset S_0` and `c(K_0)=0`.  In Smith bases of
`B:S_0/K_0 -> sat(im B)`, write `B x_i=d_i y_i` and `c(x_i)=b_i`.
The resulting rational shear functional has `lambda(y_i)=b_i/d_i`;
therefore (6.4) is precisely its least positive integral denominator for
that declared complement.  This proves
primitive return and localization for every finite member of the family,
not only for a sampled matrix.

There is also a directly checkable square subpacket.  Choose one nonzero
constant collar column from (6.1), then choose `r` production columns whose
deleted-row matrix `B_0` is nonsingular on `im B`.  On this subpacket

```text
M_sub=[c_e  c_0; 0  B_0],
a_sub=|c_e|,
lambda=c_0 B_0^(-1),
D_sub=lcm of the reduced denominators of lambda.             (6.4b)
```

The checker constructs this subpacket for each bounded sample and verifies
that the shear by `lambda` gives `[c_e,0;0,B_0]` exactly over
`Z[D_sub^(-1)]`.

For fixed `s`, the relation splitting has column norm at most `1+|s|`, and
`rho_(s,D)` has entries of size at most `(1+|s|)^D`.  The lowering matrix
has column norm at most

```text
H+M+|s|.                                                   (6.5)
```

For the primitive pair (2.6), put
`C=max(1,|alpha|,|beta|,|u|,|v|)`.  The unimodular coordinate maps in
degree `D` have coefficient norm at most `(2C)^D`, while the general
lowering matrix has column norm at most

```text
H+M|beta|+|alpha|.                                         (6.5a)
```

These are fixed-relation costs when the relation prime is fixed.

If `||P||_infinity<=X`, a direct binomial/falling-factorial estimate gives

```text
log ||Phi_(s,P)||_infinity
 <=log X+O((H+A)log(1+M+|s|)
            +J(M+1)+K log(A+J+K+2)).                       (6.6)
```

Hadamard applied to (6.3)--(6.4) is effective, but its general bound is
proportional to the growing endpoint rank.  Therefore this family proves
finite exactness and exposes every fee, but does not prove the required
uniform estimate `log|a_N D_N|=o(N^u)`.  Common-bulk cancellation is still
needed for that estimate.

## 7. What extends and what does not

The construction extends verbatim to every monic affine graph relation
`V-sU-t`: Euclidean division remains integral and saturated, and a translated
tangent derivation gives an analogous finite collar.  Section 2.1 already
covers every primitive homogeneous linear prime, including nonmonic ones,
by a unimodular Bezout coordinate change.  It also extends to a monic
triangular regular sequence when a based polynomial connection is supplied.

It does not extend from primeness alone.  A nonprimitive equation
`d(beta V-alpha U)` introduces genuine `d`-torsion, while a primitive
linear equation is handled by Section 2.1.  For an arbitrary nonlinear
prime there may be no global unimodular relation coordinate, no split
length-one resolution, and no tangent connection for the Roy derivations.
In that setting (2.3), (4.2), and the one-copy cost in (6.5) are precisely
the fields still missing.

## 8. Status

```text
ALL-DEGREE SATURATED NORMAL FORM FOR PRIMITIVE LINEAR p PROVED
SAME-SELECTED-P COEFFICIENT TENSOR                EMITTED
SAME-OBJECT EVALUATION AUGMENTATION               PROVED
COMPLETE DERIVATIVE-COLLAR SOURCE LABELS          EMITTED
EXACT INTEGRAL LOWERING INTERTWINER               PROVED
FOUR-FACE LABELS AND INCIDENCE MATRICES           EMITTED
RANK JUMP ON EXPLICIT LEADING-COEFFICIENT STRATUM PROVED
RETURN / LOCALIZATION FINITE ALGORITHMS            EMITTED
ALL FINITE FEES                                    EXPOSED
ACTUAL FFR TRUNCATION-COMMUTATOR HOMOTOPY          OPEN
SUBCRITICAL ALL-CUTOFF RETURN COST                 OPEN
ARBITRARY RELATION PRIME                           OPEN
FREA                                               OPEN
SCHANUEL                                           NOT CLAIMED
```

## 9. Checker

Run

```text
python computations/check_roy_linear_prime_saturated_endpoint.py
```

The checker verifies the determinant-one splitting in degrees `0` through
`6`, including several nonmonic primitive pairs, derives the
coefficient-bearing endpoint symbolically, proves (4.2), (4.4), and (4.5b),
checks the four-face and total-complex identities, and verifies the rank
jump and exact Smith return on bounded primitive samples.  Its largest
symbolic production matrix has five target rows.
