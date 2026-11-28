# The symbolic-power barrier to relation amplification

## 1. Generic curve relation in a dimension-two counterexample

Let `xi=(xi_1,xi_2)` have transcendence degree one over `Q`.  The evaluation
kernel

```text
I={Q in Q[X,Y] : Q(xi_1,xi_2)=0}
```

is a height-one prime ideal.  Since `Q[X,Y]` is a unique factorization
domain,

```text
I=(P)
```

for an irreducible polynomial `P`.  Thus `xi` is the generic point, over
`Q`, of the plane curve `P=0`; it is not a special algebraic point on that
curve.

For the logarithmic pressure test, a hypothetical dependence of
`log(2),log(3)` has exactly this form.  In the general dimension-two
Schanuel counterexample, one can apply the same argument to any pair of
primary coordinates whose joint transcendence degree is one.

## 2. Full-jet multiplicity theorem

Let `Q in Q[X,Y]`.  Suppose all partial derivatives of `Q` of total order
less than `k` vanish at `xi`.  Then

```text
P^k divides Q.                                (1)
```

In particular, if `Q` is nonzero,

```text
deg Q >= k deg P.                            (2)
```

### Proof

For `k=1`, the assertion is the definition of `I=(P)`.  Suppose it is known
at order `k`, and all derivatives of `Q` of order less than `k+1` vanish at
`xi`.  By the induction hypothesis write

```text
Q=P^k R.
```

Choose a partial derivative `D` of order `k` transverse to the smooth generic
point of `P=0`.  On the curve, the product rule reduces to

```text
D(P^k R)|_(P=0) = k! (D_1 P)^k R|_(P=0)
```

after choosing a first-order transverse derivative `D_1`; all terms retaining
a factor `P` vanish.  The generic point of an irreducible characteristic-zero
curve is smooth, so `D_1 P` is nonzero in its function field.  Since the left
side vanishes at `xi`, genericity implies `R(xi)=0`, hence `P` divides `R`.
This proves (1) by induction.  Degree additivity gives (2).

Equivalently, the ordinary and symbolic powers of this principal prime agree:

```text
I^(k)=I^k=(P^k).
```

No deep symbolic-power theorem is needed here; principality makes the argument
elementary.

## 3. Consequence for Padé--Hadamard amplification

Write a simultaneous approximation in the form

```text
h_n=a_n xi+e_n.
```

If a rational polynomial `Q` is required to cancel every Taylor contribution
of total error degree below `k`, then the hypothesis of Section 2 applies.
Therefore its degree is at least `k deg P`.  Coefficientwise Hadamard
evaluation of `Q^h(a_n,h_n)` then pays at least the same factor `k` in the
naive tensor degree that it gains in analytic error order.

This proves that the power-neutrality calculation in
`MULTILOG-COMMON-KERNEL.md` is not an artifact of choosing `Q=P^k`:
`P^k` already has the least possible degree among all rational polynomials
with universal order-`k` vanishing at the generic curve point.

## 4. The only remaining polynomial escape

The theorem concerns cancellation in every ambient error direction.  A
particular Padé construction may have error cycles spanning only a proper
subspace.  It could then seek directional rather than full-jet cancellation.
This is the precise loophole:

```text
find a rational direction D such that D(P) vanishes on P=0,
or arrange the dominant error cycles to be tangent to P=0.
```

For a constant rational direction `D`, the first alternative is already very
rigid.  The identity `D(P)=0` says that, after a rational linear change of
coordinates, `P` depends on only one linear form.  For logarithms of
multiplicatively independent algebraic numbers, this would force a forbidden
rational linear/algebraic relation by Hermite--Lindemann.

Consequently a viable all-degree construction cannot merely impose higher
ordinary multiplicity on the unknown relation.  It must do at least one of
the following:

1. create nonconstant cycle directions adapted to the curve tangent;
2. use a vector bundle or connection in which successive cancellations are
   not ambient polynomial jets;
3. exploit a symmetric-tensor lattice whose arithmetic cost is genuinely
   smaller than polynomial degree.

This narrows the proposed high-dimensional holonomy route to a directional
cycle-filtration problem.

## 5. The directional loophole closes for the current two-log kernel

Use the notation of `SIMULTANEOUS-LOG-PADE-HADAMARD.md`.  The two endpoint
remainders are

```text
E_2,n = integral_0^(1/2) K_n(t) dt,
E_u,n = integral_0^(1/3) K_n(t) dt.
```

The dominant error saddle `alpha` lies in `(0,1/3)`.  The difference

```text
E_2,n-E_u,n = integral_(1/3)^(1/2) K_n(t) dt
```

is governed by the strictly smaller saddle `beta` in `(1/3,1/2)`.  The
integrand has constant sign on each open interval and `alpha` is
nondegenerate, so ordinary Laplace asymptotics give

```text
E_2,n/E_u,n -> 1.
```

The rational companions satisfy

```text
h_2,n = a_n log(2) + E_2,n,
h_3,n = a_n log(3) + E_2,n + E_u,n.
```

Hence their dominant error direction is exactly

```text
c=(1,2).
```

Suppose `P(log(2),log(3))=0` is the irreducible relation and its first error
mode cancels.  Then

```text
(partial_X+2 partial_Y)P(log(2),log(3))=0.
```

Genericity of the curve point implies that `P` divides this directional
derivative.  Its degree is smaller than `deg P`, so the derivative must be the
zero polynomial.  The kernel of `partial_X+2 partial_Y` on `Q[X,Y]` is

```text
Q[2X-Y].
```

Thus `P=p(2X-Y)` for a univariate polynomial `p`, making

```text
2 log(2)-log(3)=log(4/3)
```

algebraic.  This is impossible: its exponential is the non-one algebraic
number `4/3`, so Hermite--Lindemann says the logarithm is transcendental.

Therefore the one-error term cannot cancel accidentally.  For every
hypothetical algebraic relation of degree `d`, the current common-kernel
Hadamard sequence has exactly one dominant error factor.  Its analytic gap is
the fixed one-step gap, while its naive arithmetic tensor cost grows with
`d`.  Both full-jet and first-direction amplification are now excluded for
this kernel.
