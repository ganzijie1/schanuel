# Mixed `D,D_3` same-object analytic supplier audit

Date: 2026-11-28

## 0. Verdict

Put

```text
N=partial_X,       E=Y partial_Y,
D=N+E,             D_3=N+3E.
```

There is an exact two-variable holomorphic realization of every mixed row:

```text
F_(x,y)(z,w)=P(x+z+w, y exp(z+3w)),
partial_z^a partial_w^b F_(x,y)(0,0)=D^aD_3^bP(x,y). (0.1)
```

Consequently a genuine bidisc smallness theorem for the same Roy polynomial
would give the desired mixed rows by two-variable Cauchy.  The existing Roy
theorem supplies only the slice `w=0`; a bound on that slice has no
holomorphic extension to a bidisc.

The standard possible repairs do not close this gap:

1. polarization replaces one mixed row by many new directional rows, whose
   smallness is not supplied and whose independent constraint count remains;
2. commuting-derivation identities replace `D_3` by the missing transverse
   Euler derivation `E`, without creating an estimate;
3. ordinary reselection of the auxiliary polynomial pays one independent
   Waldschmidt constraint block per transverse level and permits only depth
   exponent `<1/10`, rather than the required `3/5`;
4. continuation from the one-dimensional slice using only coefficient
   height gives a transverse radius of order `exp(-N^(27/20+o(1)))`, too
   small for Cauchy through `N^(3/5)` transverse derivatives.

There remains a precise, currently unsupported radius window.  A same-object
tube theorem with transverse radius

```text
rho_N=exp(-N^(gamma+o(1))),       3/20<=gamma<3/4,    (0.2)
```

is not ruled out by the elementary nonzero-integer or Cauchy budgets.  No
current supplier constructs it.  The lower endpoint is forced by local
nonvanishing of a nonzero integer polynomial; the upper endpoint is forced
by the deepest required transverse Cauchy derivative.

```text
MIXED_ROWS_HAVE_EXACT_BIDISC_REALIZATION: TRUE
ROY_SLICE_SMALLNESS_IMPLIES_BIDISC_SMALLNESS: FALSE
POLARIZATION_REDUCES_INDEPENDENT_CONSTRAINTS: FALSE
COMMUTING_DERIVATIONS_CREATE_TRANSVERSE_SMALLNESS: FALSE
ORDINARY_RESELECTION_AVAILABLE_TRANSVERSE_EXPONENT: 1/10
REQUIRED_TRANSVERSE_EXPONENT: 3/5
HEIGHT_ONLY_CONTINUATION_RADIUS_EXPONENT: 27/20
ELEMENTARY_VIABLE_TUBE_WINDOW: [3/20,3/4)
SAME_OBJECT_MIXED_ANALYTIC_SUPPLIER: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Exact bidisc model

The flows of `D` and `D_3` are

```text
Phi_D^z(x,y)=(x+z, y exp z),
Phi_D3^w(x,y)=(x+w, y exp(3w)).                       (1.1)
```

They commute, so their composite gives (0.1).  At every point with `y!=0`,
the map

```text
(z,w) -> (x+z+w, y exp(z+3w))                        (1.2)
```

has Jacobian determinant `2y`.  It is locally biholomorphic.  Thus a
bidisc estimate is genuinely two-dimensional analytic information, not a
reparametrization of the exponential curve.

If

```text
sup_(|z|<=R,|w|<=rho)|F_(x,y)(z,w)|<=exp(-2N^u),     (1.3)
```

then Cauchy's inequality gives

```text
|D^aD_3^bP(x,y)|
 <=a!b! R^(-a)rho^(-b)exp(-2N^u).                   (1.4)
```

For the active tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),        (1.5)
```

take `a<=N^(s0+o(1))`, `b<=N^(t1+o(1))` and
`rho=exp(-N^(gamma+o(1)))`.  The logarithmic losses in (1.4) have power
exponents

```text
s0=32/25,       t1+gamma.                            (1.6)
```

Therefore (1.4) retains an `exp(-N^(u+o(1)))` bound whenever

```text
gamma<u-t1=3/4.                                      (1.7)
```

This is a conditional positive result.  Its missing hypothesis is (1.3).

## 2. Why the Roy slice does not supply the bidisc

The existing Waldschmidt--Roy estimate is the slice

```text
F_(x,y)(z,0)=P(x+z,y exp z).                          (2.1)
```

The identity theorem in several variables does not bound a holomorphic
function away from a complex hypersurface.  There is also an exact
finite-degree witness at the origin.  For an integer `T>=1`, set

```text
Q_T(X,Y)=T!Y-sum_(n=0)^T (T!/n!)X^n.                 (2.2)
```

Then

```text
D^kQ_T(0,1)=0       for 0<=k<=T,
EQ_T(0,1)=T!.                                           (2.3)
```

Thus arbitrarily many exact tangential jets, with an explicit integral
coefficient-height bound `log H(Q_T)=O(T log T)`, do not control even the
first transverse jet.  Formula (2.3) does not by itself reproduce the full
Roy disk estimate, but it rules out any formal implication based only on a
finite list of tangential jets and coefficient height.

A fixed-radius bidisc estimate as strong as (1.3) is actually impossible
for a nonzero polynomial in the active degree box.  Since (1.2) is locally
biholomorphic and `D,D_3` span the tangent derivations, a nonzero polynomial
of total degree at most `A+B` has a nonzero mixed derivative at `(0,1)` of
total order at most `A+B`.  That derivative is an integer.  Cauchy's bound
on a fixed bidisc would make its absolute value less than one because

```text
log((A+B)!)=N^(t0+o(1))=o(N^u).                      (2.4)
```

This contradiction proves that a usable bidisc must shrink transversely.
If `rho=exp(-N^(gamma+o(1)))`, the same argument forces, at the power level,

```text
t0+gamma>=u,       hence gamma>=u-t0=3/20.            (2.5)
```

Combining (2.5) with (1.7) gives the unresolved window (0.2).  This is only
an elementary necessary/compatible window, not an existence theorem.

## 3. Height-only continuation is much too narrow

Let the Roy disk radius be `r=N^(s1+o(1))`.  On
`|z|<=r+1, |w|<=1`, the coefficient height `H(P)<=exp(N)` and the degree
box give the elementary majorant

```text
log |F(z,w)|
 <=N+O(A log(r+2)+B(r+3)+log((A+1)(B+1)))
 =N^(kappa+o(1)),                                    (3.1)
kappa=max(1,t0,t1+s1)=63/50<u.                       (3.2)
```

The mean-value estimate in `w` therefore yields only

```text
|F(z,w)-F(z,0)|<=|w| exp(N^(kappa+o(1))).             (3.3)
```

Starting with slice smallness `exp(-2N^u)`, the direct triangle-inequality
continuation which keeps `exp(-N^u)` requires

```text
|w|<=exp(-N^(u+o(1))).                               (3.4)
```

Thus this route has `gamma=u=27/20`, outside (1.7).  At the deepest level
`b=N^(t1+o(1))`, the Cauchy loss `b log(1/rho)` has exponent

```text
u+t1=39/20>u.                                        (3.5)
```

Even though (3.1) is subcritical, it cannot turn one-dimensional smallness
into a transverse packet.  A better tube would have to exploit new
same-object cancellation, not just coefficient height and continuity.

## 4. Polarization does not reduce the supplier

For commuting operators `A,B`, a mixed monomial `A^aB^b`, `q=a+b`, can be
recovered from `q+1` directional powers `(A+t_iB)^q` at distinct slopes by
Vandermonde inversion.  Applied to `D,D_3`,

```text
D+tD_3=(1+t)N+(1+3t)E,                               (4.1)
```

so every new polarized direction is another tilted exponential flow.  Roy
smallness for `D` supplies none of these additional slopes.

The `q+1` directional symbols span the `q+1` dimensional homogeneous
operator space, so this count is sharp.  With integer slopes `0,...,q`, the
Vandermonde determinant is

```text
prod_(m=1)^q m!,                                     (4.2)
log |det|=Theta(q^2 log q).                           (4.3)
```

For `q=N^(t0+o(1))`, the full integral saturation cost has power `2t0=12/5`,
well above `u`.  Extracting only one coefficient can have a smaller
`O(q log q)` rational height, but it still needs smallness in `q+1` genuinely
independent directions.  Since `t0=6/5>1/10`, ordinary repeated Roy
constraints cannot supply those directions either.

Using roots of unity improves the complex condition number but changes the
coefficient field and finite-place ledger; it does not change the number of
independent directional values.

## 5. Commuting derivations expose the same missing packet

The exact identities are

```text
E=(D_3-D)/2,
D^kE^b=2^(-b)sum_(c=0)^b(-1)^(b-c)binom(b,c)
                         D^(k+b-c)D_3^c.             (5.1)
```

Hence a mixed supplier with

```text
0<=a<=K+H,       0<=c<=H                              (5.2)
```

would supply the full packet `D^kE^b`, `k<=K,b<=H`.  The latter has exact
row rank

```text
(K+1)(H+1)                                       (K<=A,H<=B) (5.3)
```

on the bidegree coefficient box.  Formula (5.1) is therefore a rational
change of rows, not a compression of transverse information.  Clearing it
also costs a factor `2^b`, whose logarithm is subcritical at `b<=B` but must
remain in the finite-place ledger.

## 6. Reselecting the auxiliary polynomial

The ordinary Waldschmidt convex-body construction leaves an exceptional
codimension of exponent `2u-1` for one level.  Requiring
`H=N^(h+o(1))` independent transverse levels multiplies the constraint count
by `H`.  Comparing it with the coefficient dimension exponent `t0+t1`
gives

```text
h+2u-1<t0+t1,
h<1+t0+t1-2u=1/10.                                  (6.1)
```

The exact rank (5.3) proves that this multiplier is not an artifact of using
`E` instead of `D_3`, ordinary instead of divided derivatives, or a poor
basis.  The required transverse depth is

```text
H=B=N^(t1+o(1)),       t1=3/5>1/10.                  (6.2)
```

Thus ordinary reselection cannot retain the current degree box, height
`exp(N)`, and smallness exponent `u=27/20` while imposing the full mixed
packet.  A direct simultaneous Hermite--Pade construction has the analogous
product scale `AB=N^(9/5+o(1))`, again above `u`.

This is a barrier for ordinary independent constraints.  It does not rule
out a new theorem that shares one arithmetic/analytic gain across levels;
such a theorem is exactly the missing multilevel same-object supplier.

## 7. Precise open target

A successful replacement must prove, for the actually selected Roy
polynomial or a bounded same-object image, a tube estimate of the form

```text
sup_(|z|<=R_N, |w|<=exp(-N^(gamma+o(1))))
 |P_N(x+z+w,y exp(z+3w))|
 <=exp(-2N^(u+o(1)))                                 (7.1)
```

with

```text
3/20<=gamma<3/4,                                     (7.2)
```

uniformly on the required orbit nodes, together with coefficient height,
finite-place denominators and relation descent all below `N^u`.  Neither
one-variable Cauchy, polarization, the commuting identity, nor ordinary
auxiliary-polynomial reselection proves (7.1).

## 8. Reproduction

Run

```text
python computations/check_t2_t4_mixed_d_d3_same_object.py
```

The checker verifies the flow identity, the truncated-exponential
counterexample, the exact `D,E` packet rank, the mixed-row transform,
Vandermonde determinants, and every displayed exponent comparison.

