# Roy-coefficient functorial production endpoint

Date: 2026-11-26

## 1. Verdict

The selected Waldschmidt--Roy polynomial is existential, but this is not an
obstruction to a literal endpoint: after one coefficient vector has been
selected, the Macaulay endpoint is functorial and integral in that vector.
For a declared saturated relation quotient and declared source labels there
is a fixed integer tensor `T_N` such that

```text
M_N(p_N)=sum_(i,j) p_(i,j) T_(N,i,j).                    (1.1)
```

Thus no canonical formula for `p_N` is required.  The same literal
coefficient vector used in the Roy small-value estimates can be substituted
in (1.1); there is no change of object at this step.

The corpus does not currently emit the tensor `T_N` for an arbitrary fixed
hypothetical relation prime.  Its specifications name `F_N`, `R_N^sat` and
`Phi_N`, but do not supply simultaneously the saturated normal-form basis,
the labelled multiplier/orbit--jet source basis, and the integral reduction
matrix.  Consequently the production endpoint cannot be reconstructed from
the existing Roy degree, height and evaluation inequalities alone.

This report emits the nearest literal family.  For the coordinate relation
prime `(V)`, every polynomial

```text
P(Z,W)=a_0+a_1 Z+a_2 Z^2+(b_0+b_1 Z+b_2 Z^2)W             (1.2)
```

has an exact same-polynomial endpoint `M(P)=[c(P);B(P)]`.  On its rank-jump
stratum the returned factor and the localization denominator are explicit.
The earlier fixed `3 x 8 / 2 x 8` packet is one specialization of this
family, rather than an isolated matrix.

This closes a coefficient-functorial compiler and a coordinate-prime
production family.  It does not emit the arbitrary-prime endpoint, the
production lowering operators, FREA, or Schanuel.

## 2. General coefficient-functorial compiler

Let the selected coefficient vector in the literal Roy monomial box be

```text
p=(p_(i,j)),     P_p(Z,W)=sum_(i,j) p_(i,j) Z^i W^j.       (2.1)
```

Fix, independently of `p`, all of the following finite data:

```text
rho_N:A_N -> R_N^sat,       an integral saturated normal-form map;
(r_0=1,r_1,...,r_t),        the declared target basis;
L_N={(m,k,h)},              labelled node, jet and multiplier columns;
sigma_m:(Z,W) |-> (mU+V,3*2^m).                            (2.2)
```

For `D=partial_Z+W partial_W`, define the integer column

```text
T_(m,k,h;i,j)=coordinates_(r_0,...,r_t)
  rho_N(h sigma_m(D^k(Z^i W^j))).                          (2.3)
```

All constants `3*2^m` and all binomial/falling-factorial coefficients are
integers, so `T` is an integer tensor.  Linearity gives, literally,

```text
M_N(p)[:,(m,k,h)]
 =sum_(i,j) p_(i,j) T_(m,k,h;i,j).                        (2.4)
```

The first target row is the specified constant class and its deletion is
`B_N(p)`.  Equations (2.3)--(2.4) are a symbolic emission of the endpoint,
not an existence argument.  They also show the exact missing input: `p_N`
need only be selected, while `rho_N`, both bases and the complete source
label set must be supplied by the relation/four-face construction.

For reference, before relation reduction the monomial formula is

```text
D^k(Z^i W^j)
 =sum_(r=0)^min(k,i) binom(k,r) (i)_r j^(k-r) Z^(i-r)W^j, (2.5)
```

with `0^0=1`.  Hence the unreduced tensor is completely explicit.  What is
not determined by Roy's coefficient box is the integral map `rho_N` to the
actual saturated relation quotient.

## 3. Literal coordinate-prime family

Take the relation prime `(V)`, target basis `(1,U,U^2)`, nodes `m=0,1`, jets
`k=0,1`, and multipliers `h=1,V`.  Order the source exactly as

```text
s_1=(0,0,1), s_2=(0,0,V), s_3=(0,1,1), s_4=(0,1,V),
s_5=(1,0,1), s_6=(1,0,V), s_7=(1,1,1), s_8=(1,1,V).       (3.1)
```

Reduction modulo `(V)` kills the even columns.  Put

```text
g_0=a_0+3b_0,                    g_1=a_1+3(b_0+b_1),
C_0=a_0+6b_0,                    C_1=a_1+6b_1,
C_2=a_2+6b_2,
D_0=a_1+6(b_0+b_1),              D_1=2a_2+6b_1+12b_2,
D_2=6b_2.                                                (3.2)
```

Direct application of (2.5) gives the same-polynomial matrix

```text
M(P)= [g_0 0 g_1 0 C_0 0 D_0 0]
      [  0 0   0 0 C_1 0 D_1 0]
      [  0 0   0 0 C_2 0 D_2 0],

B(P)= [0 0 0 0 C_1 0 D_1 0]
      [0 0 0 0 C_2 0 D_2 0].                            (3.3)
```

This is already a parameterized `M_N(p_N)`: every entry is evaluated from
the same six selected coefficients, and the target is the literal saturated
quotient.  Indeed the finite monomial lattice splits unimodularly into
monomials with `V`-degree zero and those divisible by `V`.

Let

```text
Delta=C_1 D_2-C_2 D_1.                                  (3.4)
```

On the open rank stratum

```text
Delta !=0,       (g_0,g_1)!=(0,0),                       (3.5)
```

one has `rank B=2` and `rank M=3`.  Since the two nonzero boundary columns
are rationally independent, every integral vector in `ker B` has zero
coefficients on `s_5,s_7`; therefore

```text
a(P)=gcd(g_0,g_1),
cont_3(M(P))=a(P) cont_2(B(P))=a(P)|Delta|.               (3.6)
```

Bezout coefficients `u g_0+v g_1=a(P)` give the primitive returned vector

```text
e(P)=u s_1+v s_3,       B(P)e(P)=0,       c(P)e(P)=a(P).  (3.7)
```

Thus the primitive return is computed without choosing a different Roy
polynomial.

## 4. Exact SKI/localization field on this family

Choose the complement containing the primitive kernel vector

```text
k_0=-(g_1/a)s_1+(g_0/a)s_3
```

and the original `s_5,s_7` directions.  The row `c` restricted to the
boundary image lattice is the functional

```text
ell((C_1,C_2))=C_0,       ell((D_1,D_2))=D_0.             (4.1)
```

It extends over `Z^2` exactly when the rational solution

```text
lambda_1=( C_0 D_2-C_2 D_0)/Delta,
lambda_2=(-C_0 D_1+C_1 D_0)/Delta                         (4.2)
```

is integral.  For this declared complement the least localization
denominator is

```text
D(P)=lcm( |Delta|/gcd(|Delta|,C_0 D_2-C_2 D_0),
           |Delta|/gcd(|Delta|,-C_0 D_1+C_1 D_0) ).       (4.3)
```

After localization at `D(P)`, the shear

```text
(c,y) |-> (c-lambda(y),y)                                 (4.4)
```

puts `M(P)` into the split-kernel adjacent form.  Formula (4.3) is an exact
same-object field; it is not yet a subcritical estimate and it does not
assert stability under production lowering operators.

For

```text
P_*(Z,W)=1+2Z+3Z^2+(2-Z+Z^2)W,
```

equations (3.2)--(3.3) recover the earlier packet, `Delta=-132`, `a=1`, and
the displayed complement of that report has the stronger integral SKI
property `D=1`.

## 5. Why the remaining fields cannot be recovered

There are two independent non-recovery statements.

First, degree and height bounds do not determine the adjacent arithmetic.
Both `P_*` above and

```text
P_2(Z,W)=2+2Z+Z^2+Z^2W                                  (5.1)
```

are primitive and lie in the same bidegree box with coefficient height at
most `3`.  Yet (3.3) gives

```text
P_*:  (rank M,rank B,a)=(3,2,1),
P_2:  (rank M,rank B,a)=(3,2,2).                         (5.2)
```

The constant polynomial `1` in the same box has no `2 -> 3` rank jump at
all.  Therefore an endpoint consumer must receive the selected coefficient
vector; it cannot infer `a`, the rank stratum or the cofactors from Roy's
size parameters.  This does not challenge Roy smallness: it proves only
that the existential output must be retained as data.

Second, even a fixed coefficient vector does not determine the relation
reduction.  For the same `P`, reduction by `(V)` substitutes `V=0`, whereas
reduction by the equally prime relation `(V-U)` substitutes `V=U`.  Already
the four columns with multiplier `1` differ.  Their target matrices cannot
be identified without an emitted normal-form map and a based comparison.
Ranks or an abstract quotient do not recover that map.

The current corpus contains conditional constructions of `R_N^sat` and
finite prototypes, but no file supplies the arbitrary-prime `rho_N`, the
full production source labels and the selected coefficient vector under one
object key.  Consequently (2.4) is the exact compiler waiting for those
fields, not a proof that they already exist in the required based integral
form.

## 6. Minimal next supplier

The remaining production supplier can now be shortened to

```text
RoyRelationTensorEndpoint(N,mathfrak_p,p_N):
  roy_basis          = literal monomial basis containing p_N;
  source_labels      = complete multiplier/orbit--jet/four-face labels;
  saturated_basis    = (1,r_1,...,r_t) of R_N^sat;
  rho_N              = integral normal-form/saturation matrix;
  T_N                = tensor (2.3), checked against rho_N;
  M_N                = contraction T_N . p_N;
  B_N                = deletion of the labelled constant row;
  lowering_matrices  = declared operators on the same source labels;
  object_binding     = literal identity with the Roy-small p_N.           (6.1)
```

Once these fields are emitted, rank, `a_N`, the optimal localization
denominator and cofactor charts are constructive finite lattice operations.
No additional canonical choice of `p_N` is needed.

## 7. Status

```text
ARBITRARY-SELECTED-COEFFICIENT FUNCTORIAL FORMULA       PROVED
SAME-P COORDINATE-PRIME PARAMETRIC ENDPOINT             EMITTED
RANK STRATUM AND RETURNED FACTOR a(P)                   PROVED
FIXED-COMPLEMENT LOCALIZATION D(P)                      PROVED
EARLIER FIXED PACKET IS A SPECIALIZATION                VERIFIED
ROY DEGREE/HEIGHT DATA DETERMINE ADJACENT ENDPOINT      FALSE
COEFFICIENT VECTOR ALONE DETERMINES RELATION QUOTIENT   FALSE
ARBITRARY-PRIME SATURATED TENSOR T_N                    OPEN
PRODUCTION LOWERING-STABLE COMPLEMENT                   OPEN
FINITE-CUTOFF FREA                                      OPEN
SCHANUEL                                                NOT CLAIMED
```

## 8. Checker

Run

```text
python computations/check_roy_coefficient_functorial_production_endpoint.py
```

The checker derives (3.3) by symbolic differentiation and quotient
reduction, verifies the general rank/content/return formulas on bounded
primitive samples, checks (4.3), recovers the fixed packet, verifies (5.2),
and exhibits the two different relation reductions.  Its largest matrix is
`3 x 8`.
