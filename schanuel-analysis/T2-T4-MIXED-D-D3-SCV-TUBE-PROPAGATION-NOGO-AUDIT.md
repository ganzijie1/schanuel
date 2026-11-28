# Mixed `D,D_3` tube propagation: SCV/Remez audit

Date: 2026-11-28

## 0. Verdict

Let

```text
F(z,w)=P(x+z+w,y exp(z+3w)),
F(z,0)=P(x+z,y exp z).
```

The Roy estimate controls the second expression.  No theorem using only
holomorphy, smallness on `w=0`, and an ambient height majorant can propagate
that smallness to a tube with

```text
rho_N=exp(-N^(gamma+o(1))),       3/20<=gamma<3/4.
```

This is not merely absence of a known theorem.  The sharp affine family
`F(z,w)=epsilon+(M-epsilon)w` proves that such analytic data require
`gamma>=u=27/20`.  Thus ordinary several-complex-variable continuation,
three-lines, Cartan sublevel estimates, and pluripotential two-constant
arguments are rigorously excluded as suppliers for the active window.

There is one narrower question which this counterexample does not decide:
quantitative inversion of restriction to the exponential curve inside the
finite-dimensional polynomial class of bidegree `(A,B)`.  The restriction is
injective, but no located result gives the anisotropic inverse norm required
for `(A,B)=(N^(6/5+o(1)),N^(3/5+o(1)))`.  That is the only live analytic
opening from this audit.

```text
GENERIC_SCV_PROPAGATION_TO_ACTIVE_TUBE: FALSE
GENERIC_REQUIRED_RADIUS_EXPONENT: 27/20
ACTIVE_ALLOWED_RADIUS_EXPONENT: [3/20,3/4)
THREE_LINES_SUPPLIER: FALSE
CARTAN_SUBLEVEL_SUPPLIER: FALSE
PLURIPOTENTIAL_SUPPLIER_FROM_SLICE: FALSE
ONE_VARIABLE_REMEZ_SUPPLIER_FOR_NORMAL_JETS: FALSE
SPECIAL_ANISOTROPIC_RESTRICTION_INVERSE: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Sharp generic propagation theorem

Fix `z` and suppose `F(z,w)` is holomorphic for `|w|<1`,

```text
|F(z,w)|<=M,                 |F(z,0)|<=epsilon<=M.
```

Apply Schwarz's lemma to

```text
g(w)=(F(z,w)-F(z,0))/(2M).
```

Since `g(0)=0` and `|g|<=1`, for `|w|<=rho<1`,

```text
|F(z,w)|<=epsilon+2M rho.                         (1.1)
```

The order `M rho` cannot be improved from these hypotheses.  Indeed

```text
F_*(z,w)=epsilon+(M-epsilon)w                     (1.2)
```

has ambient norm at most `M`, trace norm exactly `epsilon`, and

```text
F_*(z,rho)=epsilon+(M-epsilon)rho.                 (1.3)
```

For the active ledger,

```text
epsilon_N=exp(-2N^(u+o(1))),       u=27/20,
M_N=exp(N^(kappa+o(1))),           kappa=63/50<u.
```

Putting `rho_N=exp(-N^(gamma+o(1)))` into (1.3), retaining an
`exp(-N^(u+o(1)))` tube estimate requires

```text
gamma>=u=27/20.                                    (1.4)
```

But mixed Cauchy at transverse depth `B=N^(3/5+o(1))` requires

```text
gamma<u-3/5=3/4.                                   (1.5)
```

The two conditions are disjoint.  This makes the height-only continuation
barrier exact at the power-exponent level.

The map

```text
(z,w) -> (x+z+w,y exp(z+3w))
```

has Jacobian determinant `2y`.  At the nonzero orbit points it is locally
biholomorphic, so the free normal term in (1.2) is genuine local SCV freedom,
not a coordinate artifact.

## 2. Method-by-method exclusion

### 2.1 Identity and quantitative unique continuation

The hypersurface `w=0` is not a uniqueness set in two complex variables:
`wG(z,w)` vanishes there for every holomorphic `G`.  Quantitative unique
continuation from a hypersurface therefore needs normal Cauchy data, a PDE
coupling the normal direction, or a finite-dimensional inverse estimate.
None is present in the Roy slice theorem.

### 2.2 Three-lines and Hadamard-type convexity

Three-lines controls an interior line from bounds on two boundary lines.  A
single central line gives no outward normal control.  The affine extremizer
(1.2) already satisfies every one-variable convexity principle and saturates
the missing `M rho` term.  Applying three-lines in `z` only improves the trace;
it creates no information in `w`.

### 2.3 Cartan and sublevel-set estimates

Cartan estimates control the exceptional set where a normalized holomorphic
function is small.  They do not determine an unobserved normal Taylor
coefficient.  Replacing `F` by `F+wG` preserves its complete trace on `w=0`
while changing every normal estimate.  A normalization on the ambient bidisc
reduces this only to (1.1), which is already too weak.

### 2.4 Pluripotential theory

The slice is pluripolar: `log|w|` is plurisubharmonic and equals `-infinity`
on `w=0`.  Hence its ambient relative pluripotential measure/capacity cannot
provide a nondegenerate two-constant interpolation.  This is the potential-
theoretic form of the same obstruction; a nonpluripolar thick set or extra
normal data would be required.

### 2.5 Remez and Turan--Nazarov

Remez/Turan--Nazarov inequalities can propagate smallness of the one-variable
exponential polynomial

```text
z -> sum_(m=0)^B p_m(x+z)y^m exp(mz)               (2.1)
```

along the `z`-curve.  They do not by themselves estimate `partial_w^bF(z,0)`.
Brudnyi--Yomdin's norming-set formulation makes the missing datum explicit:
one needs a norming constant for the chosen finite-dimensional ambient class,
not merely a Remez inequality within the trace class.

## 3. The sole surviving special-class target

Let `V_(A,B)` be the polynomials with `deg_X<=A`, `deg_Y<=B`, and define

```text
Res(P)(z)=P(x+z,y exp z),
T_b(P)(z)=partial_w^b P(x+z+w,y exp(z+3w))|_(w=0).
```

Because `z` and `exp z` are algebraically independent over `C`, `Res` is
injective on each `V_(A,B)`.  Equivalently, (2.1) is an exponential
polynomial and exact knowledge on a disk determines all its coefficients.
The issue is quantitative conditioning.

A useful theorem must bound the inverse operators

```text
C_b(A,B;R)=sup_(P!=0) ||T_b(P)||_R / ||Res(P)||_R,  0<=b<=B,  (3.1)
```

in the active anisotropic box, with enough saving that Taylor summation or
mixed Cauchy yields a tube exponent `gamma<3/4`.  It must also preserve the
integer/finite-place ledger.  A qualitative injectivity statement is useless;
so is a bound whose logarithm is at the full coefficient dimension scale
`AB=N^(9/5+o(1))`.

Kadyrov--Lawrence prove sharp Bernstein--Walsh growth of order
`n^(d+1) log n` for a different, isotropic exponential-curve problem.  Their
result warns that inverse restriction can be very ill-conditioned, but it
does not settle (3.1): the curve, degree body, and requested normal operators
are different.  It is evidence, not a no-go theorem for the active box.

Finite tangential jets are definitely insufficient.  For

```text
Q_T(X,Y)=T!Y-sum_(n=0)^T (T!/n!)X^n,
```

one has `D^kQ_T(0,1)=0` for `0<=k<=T` but
`EQ_T(0,1)=T!`.  Thus any successful inverse theorem must use the full disk
norm and special finite-dimensional structure, not merely the Roy jet list.

## 4. Literature audit

1. A. Brudnyi and Y. Yomdin, *Norming Sets and Related Remez-type
   Inequalities*, J. Aust. Math. Soc. 100 (2016), 163--181,
   <https://arxiv.org/abs/1312.6050>.  It gives the correct norming-set
   language and several-variable/Turan--Nazarov extensions, but no active
   anisotropic inverse bound (3.1).
2. S. Kadyrov and M. Lawrence, *Bernstein-Walsh inequalities in higher
   dimensions over exponential curves*, <https://arxiv.org/abs/1412.1668>.
   It proves sharp large condition numbers in a related isotropic problem;
   it is not directly transferable to the present additive-exponential curve.
3. O. Friedland and Y. Yomdin, *An observation on the Turan--Nazarov
   inequality*, <https://arxiv.org/abs/1107.0039>.  Its metric-entropy
   refinement strengthens sampling on the one-variable trace but supplies no
   transverse coefficient.

## 5. Reproduction

Run

```text
python computations/check_t2_t4_mixed_d_d3_scv_tube_nogo.py
```

The checker verifies the Jacobian, the sharp affine extremizer, the disjoint
exponent windows, the truncated-exponential jet witness, and the annihilating
ODE for small exponential-polynomial trace spaces.

