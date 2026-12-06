# 729. The log product lies on a critical arithmetic trajectory

The finite Fontaine route leaves the cross-realization assertion `FZTR_D`.
There is a different way to arithmeticize the same hypothetical relation
without transporting it to another realization.  It places the relation on
a polynomial differential trajectory over `Q`, exactly the setting of the
2026 counting theorem for algebraic relations.  The resulting trajectory is
newly useful, but it lands on the first dimension not covered by the proved
counting range.

## 1. Reciprocal exponential trajectory

Assume for contradiction that

```text
x = log 2,   y = log 3,   q = x y in Qbar.
```

For a complex parameter `s`, put

```text
z(s) = x exp(s),       w(s) = y exp(-s),
A(s) = exp(z(s)),      B(s) = exp(w(s)).
```

This is a trajectory of the polynomial vector field

```text
xi = z partial_z - w partial_w
     + z A partial_A - w B partial_B                 (1.1)
```

on `A^2 x G_m^2`.  The vector field is defined over `Q`; the hypothetical
algebraic number `q` enters only through the invariant leaf

```text
z(s) w(s) = q.                                       (1.2)
```

Indeed `xi(zw)=zw-zw=0`.  At `s=0`, the trajectory passes through

```text
(x,y,2,3).
```

Thus the unknown logarithms no longer occur as coefficients of the
differential equation.  This repairs the coefficient-field defect of the
naive dilation curve `t -> (2^t,3^t)`.

## 2. Dense rational-time arithmetic points

Let `r=m/n>0` be rational and set `s=log r`.  Then

```text
z = r x,       w = y/r,
A^n = 2^m,     B^m = 3^n.                            (2.1)
```

Consequently `A` and `B` are algebraic, while `w=q/z`.  Since `log 2` is
transcendental by Lindemann--Weierstrass,

```text
trdeg_Qbar Qbar(z,w,A,B) = 1.                         (2.2)
```

The rational times are dense on every real compact subarc.  Their relation
varieties can be written explicitly as

```text
zw-q = 0,   A^n-2^m = 0,   B^m-3^n = 0.              (2.3)
```

For `m,n <= H`, their degrees and logarithmic heights are polynomial in
`H`; the two Kummer equations have degrees `n,m` and coefficient
log-heights `m log 2,n log 3`.

This is precisely the kind of repeated low-dimensional arithmetic incidence
that the counting-relations method needs.  Unlike the Kummer `B_dR` route,
no cross-realization equality has been assumed.

## 3. Reduction to a three-dimensional arithmetic-D trajectory

The four-dimensional presentation cannot be fed directly to the counting
theorem.  The invariant hypersurface `zw=q` contains the entire trajectory,
so its order along the trajectory is infinite; this violates the arithmetic
`D`-property in the four-dimensional ambient space.

On the open set `z!=0`, eliminate `w=q/z` and multiply the restricted vector
field by `z`.  Multiplying a vector field by a nonzero rational function only
reparametrizes its nonsingular trajectories.  In coordinates `(z,A,B)` this
gives the polynomial vector field

```text
xi_q = z^2 partial_z + z^2 A partial_A - q B partial_B. (3.1)
```

It is defined over the number field `Q(q)`.  Its nonboundary solutions are

```text
(z, C exp(z), D exp(q/z)).                            (3.2)
```

The exponentials `exp(i z+j q/z)` for distinct integer pairs `(i,j)` are
linearly independent over `Qbar(z)`: a relation of minimal support, divided
by one term and differentiated, reduces the support unless every exponent
difference is constant, which is impossible for `q!=0`.  Hence `A` and `B`
are algebraically independent over `Qbar(z)`, and

```text
trdeg_Qbar Qbar(z,A,B) = 3.                           (3.3)
```

The same independence shows that a trajectory through a point with
`zAB!=0` is Zariski dense in the three-dimensional torus chart.  Therefore
every proper invariant subvariety is contained in the finite boundary
`zAB=0`.  The finite-invariant-boundary criterion quoted with Definition 3
of the counting paper supplies its arithmetic `D`-property.  Thus all
structural hypotheses of the counting theorem are present after this
reduction.

The correct effective ambient dimension is consequently `N=3`.  Each
rational-time point has arithmetic relation dimension `k=1`.

The proved range of Binyamini--Hirata-Kohno--Kawashima--Salant is

```text
k < sqrt(N)-1.
```

Here this becomes

```text
1 < sqrt(3)-1,
```

which is false.  The reciprocal trajectory therefore sits exactly beyond
the present theorem.

## 4. Why formal coordinate amplification does not cross the wall

Adding coordinates before or after this reduction,

```text
U_(a,b)=exp(a z+b w)=A^a B^b
```

does not increase (3.3): these coordinates already lie in `C(A,B)`.  At a
rational time `r=m/n` they satisfy

```text
U_(a,b)^(m n)=2^(a m^2) 3^(b n^2),                  (4.1)
```

but they are only a redundant monomial embedding of the same
three-dimensional differential field.

Likewise, finitely many rational dilates are algebraic over the original
trajectory coordinates.  Treating the larger coordinate count as the `N`
in the square-root threshold would be invalid: in the redundant ambient
space the trajectory lies in invariant algebraic equations and fails the
arithmetic `D`-property.  Restricting to its Zariski closure returns (3.1)
and dimension three.

## 5. The exact interpolation ledger at the wall

Take coprime positive pairs `(m,n)` with `m,n<=H`.  There are `asymp H^2`
such rational times.  In the reduced `(z,A,B)` space, the corresponding
relation curve is

```text
V_(m,n): A^n=2^m, B^m=3^n,
```

with `z` free.  Its degree and Chow log-height are both `O(H^2)`; for the
height, Bezout gives the same scale from
`m*(m log 2)+n*(n log 3)`.

Let an auxiliary polynomial have total degree `D`.  The ambient coefficient
space has dimension `asymp D^3`.  Restriction to one curve has Hilbert cost
`asymp (m n)D=O(H^2 D)` per imposed trajectory jet.  Imposing multiplicity
`L` on all `asymp H^2` rational-time curves therefore costs

```text
conditions  asymp H^4 D L.
```

The dimension inequality gives at best

```text
L << D^2/H^4,
total selected-branch zero multiplicity
    asymp H^2 L << D^2/H^2.                           (5.1)
```

By allowing `D` to dominate every fixed power of `H`, the exponent in `D`
can approach `2`, but the general Hilbert count never supplies a strict
gain beyond `D^2`.  Philippon's criterion for excluding a
one-dimensional relation variety is itself critical at the square scale.
This reproduces the failed numerical inequality
`1<sqrt(3)-1` without hiding it in theorem notation.

The shared binomial form of the ideals

```text
I_(m,n)=(A^n-2^m, B^m-3^n)
```

is the only available source of a saving over (5.1).  A useful determinant
must exploit dependencies among restrictions to these Kummer curves while
retaining a nonzero selected endpoint.  Generic Hermite interpolation rank
alone gives the count above; a sign, content, or common-factor improvement
is required at the equality wall.

## 6. Schneider--Lang on the punctured curve stops at the tangent

Herblot's affine-curve Schneider--Lang theorem is tailored to maps with
essential growth at finitely many punctures.  Apply its numerical inequality
formally to

```text
Theta(z)=(exp(z),exp(q/z)) : G_m(C) -> A^2(C).
```

The two punctures `infinity` and `0` have growth orders `1` and `1`, so the
total uniformization order is `rho=2`.  The image has Zariski dimension
`r=2`.  If the germs at algebraic image points were `1`-arithmetic over
their residue fields, the theorem would give, for every finite collection,

```text
sum_j 1/d_j <= (r/(r-1))*rho = 4.                    (6.1)
```

At `z=(m/n)log 2`, the image is

```text
(2^(m/n),3^(n/m)).
```

Its residue degree `d_(m,n)` is at most `m n`.  Distinct positive reduced
fractions give distinct first coordinates, and

```text
sum_(m,n<=H, gcd(m,n)=1) 1/(m n)
```

diverges like a positive constant times `(log H)^2`.  Thus (6.1) would
contradict the hypothetical algebraic product.

The theorem does not apply, for an exact first-order reason.  At the point
with `r=m/n`,

```text
dB/dA = -(q/z^2)(B/A)
       = -(log 3/log 2) r^(-2) (B/A).                 (6.2)
```

The ratio `log 3/log 2` is transcendental.  If it were algebraic irrational,
Gelfond--Schneider applied to `2^(log 3/log 2)=3` would give a contradiction;
it cannot be rational by unique factorization.  All other factors in (6.2)
are algebraic.  Hence the tangent line of the formal image germ is not
defined over the algebraic residue field.  The germ is not even an
arithmetic formal subscheme at order one, before any higher-jet estimates
are considered.

This is useful localization: the reciprocal trajectory has enough
algebraic values and enough two-ended growth for Schneider--Lang; the only
missing datum begins with one common transcendental tangent parameter
`log 3/log 2`.  An RTAI determinant must eliminate or descend that common
parameter rather than reconstruct all complex-to-`B_dR` period relations.

## 7. Revised live target

The construction gives a route that is genuinely different from `FZTR_D`:

```text
algebraic log product
  => Q-defined reciprocal exponential trajectory
  => dense rational-time points of relation dimension one
  => counting/algebraic-independence contradiction.                 (5.1)
```

The missing theorem is now quantitative rather than cross-realizational.
Either extend the counting-relations estimate from

```text
k < sqrt(N)-1
```

to the critical pair `(N,k)=(3,1)`, or prove the following
trajectory-specific replacement.

### TARGET RTAI (reciprocal-trajectory arithmetic interpolation)

Construct auxiliary polynomials for the ideals `I_(m,n)` whose normalized
values at `s=0` are nonzero and satisfy the two-sided small-value bounds in
Philippon's dimension-one criterion, with a strict constant gain at the
square exponent.  The endpoint nonvanishing must be certified after column
ordering; a rational-curve Hermite determinant is the natural finite matrix
for that certificate.

The explicit Kummer equations (2.3), their `O(H^2)` degree/height ledger,
and the finite-invariant-boundary arithmetic `D`-property are available
inputs for `RTAI`.

The full counting conjecture alone only gives an unspecified polynomial
bound and does not automatically contradict the polynomial number of
rational times.  What is required is the sharp exponent or a nonvanishing
small-value polynomial at `s=0`.  This prevents the new reduction from being
mistaken for a proof.

## 8. Relation to the finite Fontaine audit

Mohajer's Example 10.5 shows that a complex period relation can fail after
an otherwise legitimate embedding of its finitely generated coefficient
field into a `p`-adic field.  Thus an arbitrary embedding cannot construct
`FZTR_D`.  Proposition 10.4 of that paper explicitly assumes the two
truncated local relations that are needed.

The reciprocal trajectory avoids that issue by staying entirely in the
complex realization and arithmeticizing the differential equation.  It
does not prove the missing critical counting estimate, but it replaces an
unstructured cross-realization conjecture by the concrete three-dimensional
critical case `(N,k)=(3,1)`.

## Machine check

`lean_checks/ReciprocalTrajectoryCheck.lean` verifies the algebraic
identities behind (1.2), reciprocal rational scaling, and the character
velocity in (4.1).  It does not formalize analytic exponentiation,
functional Ax--Schanuel, or the counting theorem.

## Primary sources

- G. Binyamini, N. Hirata-Kohno, M. Kawashima, Y. Salant, *Counting
  Theorems for Algebraic Relations*, arXiv:2604.15189, Theorems 4 and 23.
- M. Mohajer, *Rational Elliptic Period Relations Across Realizations*,
  arXiv:2611.25399, Proposition 10.4 and Example 10.5.

## Status

- `THEOREM`: under the algebraic-product hypothesis, (1.1) is a `Q`-defined
  polynomial trajectory with invariant `zw=q`; after eliminating that
  invariant, (3.1) is a three-dimensional polynomial trajectory over
  `Q(q)` with rational-time incidences (2.3).
- `THEOREM`: the rational-time points have transcendence degree one.
- `THEOREM`: the reduced trajectory has the arithmetic `D`-property via its
  finite invariant boundary and exponential-function independence.
- `REDUCTION`: a critical `(N,k)=(3,1)` counting/algebraic-independence
  estimate excluding the selected point proves irrationality of
  `log 2 log 3`.
- `LEDGER`: generic Hilbert--Hermite interpolation approaches but does not
  cross the required square exponent; only the common Kummer-binomial
  structure can provide a strict saving.
- `FIRST-ORDER BARRIER`: the affine-curve Schneider--Lang degree sum would
  already contradict the rational-time packet, but its arithmetic-germ
  hypothesis fails in the tangent slope `log 3/log 2`.
- `BARRIER`: the currently proved square-root range does not include this
  pair, and redundant character or multi-centre coordinates do not change
  the effective dimension.
