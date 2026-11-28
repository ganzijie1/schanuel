# SameObjectAdaptiveCoefficientHalo audit

Date: 2026-11-27

## 1. Verdict

The proved rank-two Roy polydisc halo does not give a subcritical norm bound
for all coordinates of the factorial extraction packet `J_(A,H)P`.

The two packets are different linear observations of the coefficient vector:

```text
analytic halo:
  f_P(z)=P(z,exp z),
  (D^beta P)(z_m,exp z_m);

factorial coefficient packet:
  q_h(V)=(D^hP)(V,3),
  coefficients of q_h in V.                          (1.1)
```

Cauchy's inequality on a polydisc in the trajectory variables controls the
first packet.  It does not control coefficients of the transverse polynomial
obtained by fixing the exponential variable to `3`.  The equality of the two
observations at an occasional point, such as `exp z=3`, does not identify
their coefficient bases or their derivative directions.

Any linear interpolation operator which recovers even one nonzero adaptive
factorial integer from the already `exp(-N^u)`-small analytic packet has
logarithmic norm at least `N^u-o(N^u)`.  Thus scalar adaptivity does not evade
the determinant-line interpolation barrier: the same critical loss occurs
already in rank one.

The algebraic adaptive extraction remains valid.  It supplies a nonzero
integer and an invisible kernel once `JP` is given.  What fails is the
proposed analytic estimate on that same packet.  To attach the integer to an
actual consumer one still needs a relation-dependent chain augmentation or
adelic identity; an analytic interpolation inverse cannot supply it with
subcritical height.

```text
POLYDISC CONTROLS ORBIT JETS                          PROVED
POLYDISC CONTROLS TRANSVERSE JP COEFFICIENTS          FALSE
CAUCHY ALONE IDENTIFIES THE TWO PACKETS               FALSE
RANK-ONE ADAPTIVE INTERPOLATION COST                  AT LEAST N^u-o(N^u)
ADAPTIVITY REMOVES CRITICAL INVERSE COST              FALSE
FACTORIAL EXTRACTION NONVANISHING/KERNEL              STILL PROVED
ADAPTIVE INTEGER IS ACTUAL FIXED CONSUMER             NOT TYPED
RELATION-DEPENDENT SAME-OBJECT AUGMENTATION            OPEN
SCHANUEL PROVED                                        FALSE
```

## 2. What the polydisc theorem actually controls

For the selected coefficient vector `P`, the Taylor-box theorem gives

```text
||f_P||_(inner polydisc)<=exp(-2U),
U=N^(u+o(1)),       u=27/20.                          (2.1)
```

Cauchy then gives, throughout the declared grid and for orbit multiindices
`|beta|<H_jet`,

```text
|(D^beta P)(z_m,exp z_m)|
 <= beta! exp(-2U)
 <=exp(-U)                                             (2.2)
```

because `log(beta!)=o(U)` in the active jet range.  This is a uniform bound
on the actual orbit-jet packet.  It also permits adaptive selection of a node
or one of the already declared orbit rows at no extra analytic cost.

The factorial extraction operator instead uses a moment depth `H_ext` and
the coefficient map

```text
P |-> (coeff_(V^d)(D^hP)(V,3))_(h,d)=J_(A,H_ext)P.   (2.3)
```

The symbols `H_jet` and `H_ext` must remain distinct until a based map
identifies them.  The first counts tangent orbit derivatives; the second
counts moment blocks and polynomial coefficients at fixed exponential
coordinate.  Their similar factorial estimates do not make the underlying
rows equal.

## 3. Exact finite type counterexample

Take

```text
P(X,Y)=Y-1-X,
D=partial_X+Y partial_Y.                              (3.1)
```

Along the exponential trajectory,

```text
f(z)=P(z,exp z)=exp z-1-z,
f(0)=0,
f'(0)=(DP)(0,1)=0.                                   (3.2)
```

Thus the order-zero and order-one orbit jets vanish exactly.  At the fixed
exponential coordinate `Y=3`, however,

```text
q_0(V)=P(V,3)=2-V,
q_1(V)=(DP)(V,3)=2.                                  (3.3)
```

Their coefficient packet is nonzero and contains coefficients `2,-1,2`.
No Cauchy estimate applied to the vanishing jets in (3.2) bounds these
coefficients.  The failure is not quantitative; the rows are different
functionals before any norm estimate is attempted.

The production-Hasse attachment audit finds the same distinction in the
actual endpoint: the coefficient-lowering row and the declared positive
Roy-jet row have disjoint supports, and the Roy direction is generally
non-tangent to the relation quotient.

## 4. Rank-one critical inverse theorem

Let `R_N:F_N->C^S` be any predeclared analytic packet and suppose the
selected nonzero integral vector `P_N` obeys

```text
||R_NP_N||_infinity<=exp(-U_N).                       (4.1)
```

Let `lambda_N:F_N->Z` be the adaptive factorial integer functional chosen
after `P_N`, with

```text
n_N=lambda_N(P_N)!=0.                                (4.2)
```

If a row `b_N` on the analytic packet realizes the same scalar,

```text
lambda_N=b_N R_N,                                    (4.3)
```

then

```text
1<=|n_N|
 <=||b_N||_1 ||R_NP_N||_infinity
 <=||b_N||_1 exp(-U_N).                              (4.4)
```

Therefore

```text
log ||b_N||_1>=U_N.                                  (4.5)
```

This uses only the selected vector and one scalar.  It does not require an
inverse on the whole coefficient space, a nonzero determinant, or six
columns.  Allowing `b_N` to depend on the nonzero coordinate selected after
`P_N` does not change (4.4).

If the halo bound contains polynomially many samples and one uses Euclidean
norms, the corresponding statement is

```text
log ||b_N||_2>=U_N-(1/2)log S.                        (4.6)
```

Since `log S=o(U_N)`, this is still critical.  Equations (4.5)--(4.6) are the
rank-one form of the determinant-line interpolation no-go.

## 5. Why Cauchy does not avoid the theorem

For a holomorphic function on a disk, Cauchy's formula does recover its own
Taylor coefficients with norm `R^(-k)`.  Applied to (2.1), it therefore
controls Taylor coefficients and derivatives of `f_P` in the trajectory
variables.  It can also control any fixed linear combination already known
to be such an orbit derivative.

The adaptive factorial scalar is not currently identified with one of those
Taylor coefficients.  It is a coefficient of `(D^hP)(V,3)` in the ambient
polynomial variable `V`.  To use Cauchy one would need a same-object theorem
stating that this coefficient equals a bounded functional of `f_P` on the
controlled polydisc.  If such a theorem were linear, independent of the
hypothetical relation, and had `o(U)` norm, it would contradict (4.5) on the
already constructed nonzero short `P_N`.  Hence no such purely analytic
comparison exists.

Discrete Hermite or Vandermonde interpolation has the same problem.  The
full analytic sampling map is injective at the current parameter tuple, but
on a halo-small selected vector every scalar inverse returning a nonzero
integer has critical norm.  Better node placement can prove injectivity; it
cannot lower the bound (4.5).

## 6. Adaptivity and the consumer

The coordinatewise factorial theorem gives a finite family of integral rows

```text
y_(j,i)J=c_(H,j)e_(j,i)^T.                            (6.1)
```

If a uniform estimate on the **same** coefficient packet `JP` were already
available, choosing `(j,i)` after seeing `P` would be harmless.  Equation
(6.1) would give a nonzero integer and the row-height cost would remain
`O(H_ext log H_ext)=o(U)`.

But the current uniform estimate is on `R_NP`, not on `JP`.  Choosing a
nonzero coefficient after `P` chooses exactly the scalar for which any
intertwining row must obey (4.5).  Adaptivity moves the nonvanishing problem;
it does not create a cheap same-object evaluation.

There is also a categorical ownership issue.  The actual CommonRoy endpoint
has a fixed primitive owner line and, in the finite SKI packet, owner `3`.
The adaptive integer

```text
n_N=c_(H,j)p_(j,i)                                   (6.2)
```

depends on `P_N` and the selected coordinate.  It can serve as a direct
integer consumer only after one declares the corresponding quotient line
and proves that its Archimedean realization is the same scalar.  A
post-selection equality obtained by interpolation is ruled out by (4.5).

The remaining logically possible route is relation-dependent.  A chain
augmentation under the hypothetical algebraic relation may identify (6.2)
with an orbit-jet scalar directly, without analytically inverting the small
sampling map.  Such an identity would produce the desired contradiction and
therefore is not ruled out by the existence of the short polynomial.  It
must be constructed on the actual relation totalization, retain all finite
valuations once, and have a pre-interpolation based meaning.

## 7. Exact minimal models

The critical loss already appears in dimension two.  Let

```text
R_epsilon=epsilon I_2,
P=e_2,
lambda=e_2^T.                                        (7.1)
```

Then `||R_epsilon P||_infinity=epsilon` and
`lambda(P)=1`.  The unique row on the image realizing `lambda` is

```text
b=(0,epsilon^(-1)),                                  (7.2)
```

with `||b||_1=epsilon^(-1)`.  Selecting the second coordinate adaptively
does not improve the inverse.

There is a complementary support counterexample.  For

```text
J=diag(1,c),       P=e_2,
```

an analytic packet reading only the first coordinate is identically zero,
while the adaptive factorial read on the second coordinate equals `c`.
Thus smallness of a different declared row cannot be reassigned to the
winning extraction coordinate.

## 8. Status

Closed here:

```text
the actual polydisc packet controls orbit jets, not JP coefficients;
pure Cauchy transfer to JP is untyped;
every rank-one analytic interpolation return of a nonzero integer has
critical logarithmic norm;
adaptive coordinate choice does not reduce this lower bound.
```

Still open:

```text
a relation-dependent same-object augmentation attaching one adaptive
factorial integer to an actual Roy-small orbit row;
the corresponding actual consumer line, finite valuation ledger and
arbitrary-relation compatibility.
```

The global seven-layer Gram is not the missing object in this scalar route.
The missing object is an exact arithmetic evaluation identity which avoids
post-hoc analytic interpolation.

## 9. Exact checker

Run

```powershell
python computations/check_t4_same_object_adaptive_coefficient_halo.py
```

The checker verifies the orbit-versus-transverse polynomial counterexample,
the exact rank-one inverse lower bound, adaptive-coordinate persistence of
that bound, and the support counterexample.  It also checks the existing
polydisc and production-Hasse reports for their strict type declarations.

