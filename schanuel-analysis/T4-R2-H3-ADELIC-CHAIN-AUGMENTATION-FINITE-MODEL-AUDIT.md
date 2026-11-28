# T4 rank-two, height-three adelic chain-augmentation finite model

Date: 2026-11-27

## 1. Verdict

There is a minimal rank-two, `H=3` based chain model in which the relation
owner and the Archimedean Roy norm are attached from the start to the same
source orientation.  It uses no complex interpolation inverse.  The model
also shows exactly why the present polydisc halo does not yet instantiate
it.

Let

```text
B_3=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)).             (1.1)
```

For a split transverse Jacobian `J=diag(u,v)`, put

```text
F=diag(1,1,1,2,1,2),
R=diag(1,u,v,u^2,uv,v^2),
A_a=diag(a,1,1,1,1,1),
M=A_a R F=diag(a,u,v,2u^2,uv,2v^2).                   (1.2)
```

Here `det F=4` is the ordinary rank-two `H=3` jet factorial, and

```text
det R=(uv)^4=Delta^4.                                  (1.3)
```

Use the two based complexes

```text
C_M: 0 -> S=Z^6 --M--> T=Z^6 -> 0,
C_B: 0 -> S=Z^6 --B--> T_B=Z^5 -> 0,                  (1.4)
```

where `B` is obtained by deleting the first, constant row of `M`.  With
`z=e_(0,0)` and `c` the deleted row,

```text
Bz=0,        c=a e_(0,0)^*,        (c/a)(z)=1.         (1.5)
```

Thus `S=Zz direct-sum ker(c/a)` is an integral split-kernel augmentation.
The determinantal contents are

```text
Delta_6(M)=4a(uv)^4,
Delta_5(B)=4(uv)^4,
Delta_6(M)/Delta_5(B)=a.                               (1.6)
```

The full determinant line owns `4a Delta^4`; the adjacent relative line
owns exactly the weight-one relation integer `a`.  The conormal and ordinary
jet factors cancel as common bulk in the relative line.

At infinity, let `Y:S_C -> C^6` be the six-by-six Roy multijet map on six
selected coefficient columns, and give the source orientation
`omega=e_1 wedge ... wedge e_6` the **forward** seminorm

```text
||omega||_(infty,full)=|det(RY)|=|Delta|^4 |det Y|.    (1.7)
```

This definition applies `Y` and `R` forward; it never forms `Y^(-1)`.  If
all entries of `Y` are at most `exp(-U)`, Hadamard gives the expected six
small factors.

For the adjacent line one needs more than smallness.  The same integral
kernel generator must survive analytically:

```text
pi_B RY z=0.                                           (1.8)
```

In the split local-metric model `Y=diag(y_0,...,y_5)`, condition (1.8) holds
and the relative Archimedean scalar is exactly `y_0`.  Hence the relative
line has one Roy-small factor, matching the weight of the owner `a`.  This
does **not** yet make `y_0` and `a` one global arithmetic section.  A
normalized evaluation-compatible chain augmentation would force `y_0=a`,
as Section 3 explains.  It does not retain the six-factor determinant gain.

For a general Roy matrix, (1.8) is not a consequence of polydisc smallness.
An arbitrarily small perturbation

```text
Y_tau=epsilon(I+tau E_(1,0)),                          (1.9)
```

has `pi_B Y_tau z=epsilon tau e_1 !=0`.  If `tau` is transcendental, the
kernel of `pi_B Y_tau` is spanned by `(1,-tau,0,...,0)` and contains no
nonzero rational, hence no nonzero integral, vector.  Restoring a split by
a complex basis change is precisely the post-hoc interpolation route ruled
out by `T4-R2-DETERMINANT-LINE-INTERPOLATION-NOGO-AUDIT.md`.

```text
R2_H3_SPLIT_CHAIN_AUGMENTATION_MODEL:                  CONSTRUCTED
FULL_FINITE_DETERMINANT_OWNER:                         4_A_DELTA_TO_4
ADJACENT_FINITE_OWNER:                                 A
FULL_ARCHIMEDEAN_SMALL_FACTORS:                        SIX
ADJACENT_ARCHIMEDEAN_SMALL_FACTORS:                    ONE
POSTHOC_COMPLEX_INVERSE_USED:                          FALSE
GENERIC_SMALL_ANALYTIC_MATRIX_HAS_INTEGRAL_SPLIT_KERNEL: FALSE
POLYDISC_SMALLNESS_IMPLIES_ANALYTIC_CHAIN_AUGMENTATION: FALSE
SCALABLE_TEMPLATE_CONDITION:                           NORMALIZED_EVALUATION_COMPATIBLE_SKI
NORMALIZED_EVALUATION_COMPATIBLE_SKI:                  OPEN
SCHANUEL_PROVED:                                       FALSE
```

The finite model is therefore a valid type template, but not yet a scalable
supplier.  Scaling requires a new exact chain statement, not a stronger
small-value or conditioning estimate.

## 2. Chain groups and determinant lines

Put `S` in degree one and `T` (respectively `T_B`) in degree zero.  Since
`M` is nonsingular,

```text
H_1(C_M)=0,
card H_0(C_M)=|det M|=4|a(uv)^4|.                      (2.1)
```

For `C_B`,

```text
H_1(C_B)=Zz,
H_0(C_B)=direct-sum(Z/u,Z/v,Z/(2u^2),Z/(uv),Z/(2v^2)). (2.2)
```

The deleted row `c` maps the primitive free kernel `Zz` to `aZ`.  The
canonical adjacent determinant-line map therefore has image ideal `aZ`.
Equivalently it is the ratio of the maximal determinantal contents in
(1.6).  This is the six-label analogue of the exact SKI form

```text
M(tz+x)=(at,Bx),       x in ker(c/a).                  (2.3)
```

No Smith determinant is charged separately for each symmetric grade:
`4Delta^4` occurs identically in the full and deleted-row bulk and cancels
before the relative owner is read.

The construction works for a general integral `2 by 2` transverse matrix
as a full determinant statement because

```text
det(direct_sum_(h=0)^2 Sym^h J)=det(J)^4.              (2.4)
```

The diagonal chart is used only to display the adjacent split and its Smith
content without extra notation.  A scalable general-J model must carry an
integral based symmetric-power block and prove that its common bulk remains
identical on both adjacent faces.

## 3. The two possible adelic packages

The model exposes two, and only two, natural packages.

### 3.1 Full six-dimensional package

Use the source orientation `omega`, the finite map `M`, and the forward
Archimedean map `RY`.  The local data are

```text
finite:       M(omega)=4aDelta^4 times the target orientation,
infinity:     ||omega||=|Delta|^4 |det Y|.             (3.1)
```

This keeps all six small factors.  However, it is a rank-six determinant
class.  Under simultaneous scaling of the six selected polynomial columns
by `q`, both determinants have weight six.  It is not the old weight-one
CommonRoy generator unless a new rank-six arithmetic consumer is built.

Moreover, merely declaring (3.1) to be an adelic metric gives no product
formula.  The Archimedean norm is an arbitrary evaluation metric unless one
proves that all finite and infinite local realizations come from one global
determinant morphism.  For generally transcendental Roy nodes there is no
number-field element whose ordinary places are represented by `det Y`.

### 3.2 Adjacent split-kernel package

Use the relative line `det(C_M) tensor det(C_B)^(-1)`.  Its finite image is
`aZ`.  A local split metric such as (1.8) realizes it by the scalar remaining
on `z`; this by itself is only metrized local data.

A genuine integral chain augmentation is stronger.  Let

```text
ev_S:S -> C                                               (3.2)
```

be the actual Roy evaluation functional on the source columns.  It must
come with a target augmentation

```text
epsilon_T:T -> C,
epsilon_T(E)=1,
ev_S=epsilon_T o M.                                    (3.3)
```

Equations (1.5) and (3.3) give, without an inverse,

```text
ev_S(z)=epsilon_T(Mz)=epsilon_T(aE)=a.                 (3.4)
```

Thus if the polydisc halo proves `|ev_S(z)|<1` and `a` is a nonzero integer,
the normalized chain augmentation gives an immediate contradiction.  This
is the desired same-owner mechanism: the small complex scalar and the
relation integer are not compared by an interpolation inverse; chain
commutativity proves they are the same scalar.

This package has the correct weight one and is directly compatible with the
existing CommonRoy constant line.  It necessarily retains only one small
factor.  That is not a defect of the diagonal example: determinant-line
additivity cancels the five common analytic directions exactly as it cancels
their finite Smith factors.

The required positive theorem is therefore:

```text
NormalizedEvaluationCompatibleSKI(N,p):
  one integral based source S_N and primitive z_N,u_N;
  S_N=Z z_N direct-sum ker(u_N);
  relation maps B_N,M_N with B_N z_N=0 and
      M_N(tz_N+x)=(a_N t,B_N x);
  the actual Roy functional ev_S on the same source basis;
  a target chain augmentation epsilon_T with epsilon_T(E)=1;
  exact commutativity ev_S=epsilon_T o M_N;
  the halo estimate 0<|ev_S(z_N)|<=exp(-N^u+o(N^u));
  every finite comparison and metric distortion owned once;
  no complex basis change or inverse after evaluation.
```

The existing finite SKI supplies the first relation-side lines in fixed
windows.  The polydisc theorem supplies the upper bound for analytic rows.
Neither supplies the target augmentation or the exact commuting equality
in (3.3).  Those are the missing chain-augmentation assertions.  Once they
are supplied, (3.4) and the halo close this finite model rather than merely
improving a norm estimate.

## 4. Why an arbitrary local metric is insufficient

One may always put the norm (1.7) on the abstract integral line.  This
produces a metrized line but no arithmetic contradiction.  An arbitrary
metric on `Z omega` can assign any positive norm to `omega`; the product
formula constrains the standard absolute values of a nonzero algebraic
number, not a freely chosen metric.

Likewise, the tautological transition

```text
g_infty=(RY)M^(-1)                                    (4.1)
```

does not solve the problem.  It is a post-hoc complex inverse, its entries
contain the transcendental evaluations, and on halo-small columns its
inverse has the critical cost proved in the interpolation no-go.  Equation
(4.1) is deliberately absent from the positive finite template.

A genuine adelic construction must instead define one global determinant
class and all its local lattices before selecting the small vectors, then
prove an adelic degree or product identity.  In the chain formulation this
is exactly the commutative split square in
`IntegralEvaluationCompatibleSKI`.

## 5. Extensibility assessment

The model gives a sharp answer.

1. **Finite algebra:** extensible.  Symmetric conormal grades, ordinary-jet
   factorials, and the primitive constant owner coexist in one based
   adjacent complex and have the correct once-paid cancellation.
2. **Archimedean smallness:** extensible as a forward full-determinant norm.
   The polydisc theorem supplies six independent small columns.
3. **Same arithmetic owner:** not yet extensible.  Full determinant and
   adjacent owner have different homogeneity; the weight-correct adjacent
   line needs the normalized evaluation-compatible square (3.3).
4. **Adelic product formula:** absent.  A complex evaluation determinant at
   transcendental nodes is not by itself a local component of a global
   algebraic number.

Thus the finite model is useful: it rules out further conditioning work and
identifies one exact chain statement that would turn the halo into a
weight-one contradiction.  It does not prove that statement or Schanuel's
conjecture.

## 6. Reproduction

Run

```powershell
python computations/check_t4_r2_h3_adelic_chain_augmentation_finite_model.py
```

The checker verifies the chain homology, Smith-content ratio, conormal
determinant exponent, full versus adjacent Archimedean factors, scaling
weights, and the irrational-kernel obstruction.
