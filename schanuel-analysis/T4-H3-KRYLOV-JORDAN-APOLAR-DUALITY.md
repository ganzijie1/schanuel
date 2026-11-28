# Krylov--Jordan and apolar duality for the confluent endpoint kernel

Date: 2026-11-28

## 0. Result

The confluent jet matrix admits an exact scalar-polynomial model.  Let

```text
M=s^2,       N=floor(s^2/2),
X=diag(0,...,s-1) tensor I_s + I_s tensor L_s,
(L_s)_(r,r-1)=r,       v=1_s tensor e_0.
```

Then the divided-power jet row of degree `h` is

```text
Abar[h,:]=(X^h v)^t/h!.                             (0.1)
```

There is an explicit symmetric invertible matrix

```text
J=I_s tensor H_s,
(H_s)_(r,s-1-r)=binom(s-1,r),                       (0.2)
```

such that `JX=X^tJ`.  Since `v` is cyclic for `X`, every coefficient vector
has a unique form

```text
c=J p(X)v,       deg p<M.                           (0.3)
```

Under this isomorphism, the kernel condition becomes

```text
c in ker(Abar[0:N,:])
iff ell(x^h p)=0 for 0<=h<N,
ell(f)=sum_(j=0)^(s-1) f^(s-1)(j).                 (0.4)
```

The coordinates and Euclidean norm are

```text
c_(j,r)=binom(s-1,r) p^(s-1-r)(j),                 (0.5)
c_corner=p(s-1),
||c||_2^2=sum_(j=0)^(s-1) sum_(k=0)^(s-1)
 binom(s-1,k)^2 |p^(k)(j)|^2.                      (0.6)
```

Thus the corner Christoffel problem is exactly a scalar Sobolev extremal on
the codimension-`N` space of polynomials orthogonal to the signed confluent
moment functional `ell`.  The binomial weights are structural, not a fit to
the finite central-binomial data.

```text
JET_MATRIX_KRYLOV_JORDAN_MODEL:                     PROVED
BINOMIAL_APOLAR_SYMMETRIZER:                         PROVED
SCALAR_SIGNED_MOMENT_KERNEL_EQUIVALENCE:             PROVED
CORNER_EQUALS_ENDPOINT_VALUE_OF_DUAL_POLYNOMIAL:     PROVED
CENTRAL_BINOMIAL_WEIGHT_BOUND_ALL_S:                 OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The block-Jordan Krylov model

At node `j`, multiplication by the polynomial variable acts on raw jets by

```text
(xf)^(r)(j)=j f^(r)(j)+r f^(r-1)(j).
```

This is the block `jI+L_s`.  Since

```text
exp(zL_s)e_0=(1,z,...,z^(s-1))^t,
```

the `(j,r)` coordinate of `exp(zX)v` is `z^r exp(jz)`.  Coefficient
comparison proves (0.1).  The minimal polynomial of `X` on `v` is

```text
Q_s(t)=product_(j=0)^(s-1)(t-j)^s,
```

of degree `M`.  Hence `v,Xv,...,X^(M-1)v` are independent and (0.3) is an
isomorphism once `J` is known to be invertible.

## 2. Apolar symmetrizer and reflection

For the anti-diagonal matrix in (0.2), the only nonzero comparison in
`H_sL_s=L_s^tH_s` is

```text
(r+1) binom(s-1,r+1)
=(s-1-r) binom(s-1,r).
```

Therefore `JX=X^tJ`.  This is an indefinite apolar symmetry; it is not a
positive inner product and does not imply positivity of inverse Gram entries.

There is simultaneously a reflection symmetry.  If `P` reverses the nodes
and `D=diag(1,-1,...,(-1)^(s-1))`, then

```text
R=P tensor D,       Rv=v,
RXR=(s-1)I-X.                                        (2.1)
```

This recovers the even/odd splitting around `(s-1)/2` and shows that the
reflection and apolar descriptions concern the same finite Jordan system.

## 3. Proof of the scalar moment equivalence

Define

```text
ell(f)=v^t J f(X)v.
```

At each node, `f(jI+L_s)e_0` is the vector
`(f(j),f'(j),...,f^(s-1)(j))`.  The row `e_0^tH_s` selects its last
coordinate, so

```text
ell(f)=sum_j f^(s-1)(j).                             (3.1)
```

For `c=Jp(X)v`, use `(X^t)^hJ=JX^h` to obtain

```text
Abar[h,:]c
=v^t J X^h p(X)v/h!
=ell(x^h p)/h!.                                     (3.2)
```

This proves (0.4).  Formula (0.5) follows by applying `H_s` to the derivative
vector of `p` at each node.  Reindexing its squared Euclidean norm proves
(0.6).

## 4. New exact extremal formulation

Let

```text
V_(s,N)={p in Q[x]:deg p<M and ell(x^h p)=0 for h<N}.
```

Since `p -> Jp(X)v` is an isomorphism from `V_(s,N)` to the jet kernel, the
corner projection norm satisfies

```text
q_s=max_(0!=p in V_(s,N))
 |p(s-1)|^2 /
 [sum_(j,k) binom(s-1,k)^2 |p^(k)(j)|^2].           (4.1)
```

This is equivalent to the previous dual extremal, but it changes the useful
algebra.  The constraints now form a Hankel moment system for the explicit
signed distribution

```text
mu_s=(-1)^(s-1) sum_(j=0)^(s-1) delta_j^(s-1),
```

while the metric is a positive binomial Sobolev norm.  This exposes three
possible tools that were hidden in jet coordinates:

1. finite-distribution apolarity and subresultants for `Q_s`;
2. multiple or Sobolev orthogonal polynomials for the signed functional
   `ell`;
3. reflection of the Jordan system together with the binomial anti-diagonal
   form.

No sign theorem for the endpoint interpolation weight follows automatically:
`J` is indefinite and the earlier negative parity minors remain valid.  The
new target is to combine (4.1) with the endpoint affine class, or to derive a
half-degree apolar complement identity that controls its signed phase.

## 5. Cauchy--apolar transform and a fixed-denominator rational model

Put

```text
Q_s(z)=product_(j=0)^(s-1)(z-j)^s.
```

For `deg p<M`, define

```text
T_s p(z)=ell_x(p(x)/(z-x)).                          (5.1)
```

Leibniz gives the exact partial fractions

```text
T_s p(z)
=(s-1)! sum_(j=0)^(s-1) sum_(k=0)^(s-1)
 p^(k)(j)/(k!(z-j)^(s-k))
=N_p(z)/Q_s(z),                                     (5.2)
```

where `deg N_p<M`.  At infinity,

```text
T_s p(z)=sum_(h>=0) ell(x^h p) z^(-h-1).            (5.3)
```

Consequently

```text
p in V_(s,N)  iff  deg N_p<M-N.                     (5.4)
```

The map `p -> N_p` is an isomorphism on degree-`<M` polynomials.  Indeed,
the principal parts in (5.2) recover every derivative `p^(k)(j)`; if all
vanish, Hermite interpolation gives `p=0`.  Domain and codomain both have
dimension `M`.

Write

```text
N_p(z)/Q_s(z)=sum_(j=0)^(s-1) sum_(m=1)^s
 a_(j,m)/(z-j)^m.                                   (5.5)
```

Setting `m=r+1` in (5.2) and comparing with (0.5) yields

```text
c_(j,r)=a_(j,r+1)/r!,                               (5.6)
||c||_2^2=sum_(j,m) |a_(j,m)|^2/((m-1)!)^2.         (5.7)
```

In particular

```text
p(s-1)=a_(s-1,s)/(s-1)!
=N_p(s-1)/((s-1)!)^(s+1).                           (5.8)
```

The corner norm is therefore the rational extremal

```text
q_s=max_(0!=n, deg n<M-N)
 |a_(s-1,s)/(s-1)!|^2 /
 sum_(j,m)|a_(j,m)|^2/((m-1)!)^2,
 n/Q_s=sum_(j,m) a_(j,m)/(z-j)^m.                  (5.9)
```

This is an exact fixed-denominator rational Hardy/Padé formulation.  At the
half cutoff, the numerator dimension is `M-N=ceil(M/2)`.  It offers a new
route through model spaces, rational Christoffel functions, Bezoutians, and
principal-part operators.  It still controls the unsigned corner norm; a
phase theorem must retain the marked endpoint affine functional.

```text
CAUCHY_APOLAR_NUMERATOR_DEGREE_DUALITY:              PROVED
KERNEL_AS_HALF_DEGREE_FIXED_DENOMINATOR_SPACE:       PROVED
JET_NORM_AS_WEIGHTED_PRINCIPAL_PART_NORM:            PROVED
RATIONAL_MODEL_SIGNED_ENDPOINT_PHASE:                OPEN
```

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_krylov_jordan_apolar.py
```

The checker verifies the matrix identities, cyclicity at representative
sizes, the scalar moment equivalence, the coordinate/norm formulas, and
kernel transport using exact arithmetic.
