# T4 complex-time D-flow versus the Euler packet

Date: 2026-11-27

## 0. Verdict

Complex time does not turn the Roy `D`-orbit into the missing transverse
Euler orbit.  Put

```text
N=partial_Z,       E=W partial_W,       D=N+E,
P(Z,W)=sum_(i<=A,j<=B)c_(i,j)Z^iW^j.                 (0.1)
```

The two flows are

```text
exp(i theta D)(Z,W)=(Z+i theta,exp(i theta)W),
exp(i theta E)(Z,W)=(Z,        exp(i theta)W).        (0.2)
```

They lie on different `D`-leaves: `I=W exp(-Z)` is fixed by `D`, whereas
`exp(i theta E)` multiplies `I` by `exp(i theta)`.  Thus Cauchy estimates,
three-lines, Bargmann--Fock norms, heat kernels, and theta transformations
applied only to the restricted function

```text
f(t)=P(Z_0+t,exp(t)W_0)                              (0.3)
```

never acquire transverse data by themselves.

There is nevertheless an exact conversion.  Periodicity of the integral
Euler spectrum makes all complex times

```text
t_l=i(theta+2 pi l)
```

have the same rotated `W`.  Polynomial interpolation in `Z` using `A+1`
such times cancels the `Z` displacement exactly.  This costs `A+1` samples,
has coefficient/denominator logarithm `O(A log(A+B+2))`, and reaches imaginary distance
`Theta(A)`.  The first two costs have exponent `6/5<27/20`.

The fatal cost is reaching those samples.  On the imaginary axis, (0.3) is
the confluent exponential polynomial

```text
f(iy)=sum_(j=0)^B p_j(Z_0+iy) exp(ijy),
total order R=(A+1)(B+1).                            (0.4)
```

Even granting the stronger Waldschmidt bound on the complete initial disk
`|t|<=r`, with `r=N^(33/50+o(1))`, the Turan--Nazarov/Remez continuation
from an interval of length `Theta(r)` to one of length `Theta(A)` loses

```text
(R-1) log(C A/r)=N^(9/5+o(1)).                       (0.5)
```

This exceeds the available negative exponent `u=27/20`.  The multiplicity
in (0.4) is essential: the order is not merely `B+1`.  Each frequency `j`
has multiplicity `A+1`, and the frequency-independent Nazarov inequality
passes to this confluent limit.

Equivalently, if one refuses long complex times and represents a pure Euler
functional by consecutive `D` jets, Hermite flatness on all `B+1` Jordan
blocks forces `D`-degree at least `A(B+1)+1`, again exponent `9/5`.
Periodicity trades this product differential order for a distance-`A`
analytic-continuation problem; Remez pays the product back.

```text
D_FLOW_PRESERVES_W_EXP_MINUS_Z:                  TRUE
PURE_E_FLOW_IS_ON_THE_SAME_D_LEAF:               FALSE
EXACT_PERIODIC_Z_CANCELLATION:                   TRUE
PERIODIC_SAMPLE_COUNT:                           A+1
PERIODIC_SAMPLE_RADIUS:                          Theta(A)
ALGEBRAIC_CANCELLATION_LOG_COST_EXPONENT:        6/5
CONFLUENT_EXPONENTIAL_POLYNOMIAL_ORDER:           (A+1)(B+1)
REMEZ_CONTINUATION_LOSS_EXPONENT:                 9/5
AVAILABLE_NEGATIVE_EXPONENT:                     27/20
COMPLEX_TIME_DFLOW_SUPPLIES_EULER_PACKET:         FALSE
SCHANUEL_PROVED:                                  FALSE
```

## 1. The two flows and the leaf obstruction

Since `N` and `E` commute,

```text
exp(tD)P(Z,W)=P(Z+t,exp(t)W),
exp(tE)P(Z,W)=P(Z,  exp(t)W).                      (1.1)
```

For `I(Z,W)=W exp(-Z)`, one has

```text
D I=(partial_Z+W partial_W)I=0,
E I=I.                                             (1.2)
```

Consequently complexifying the time parameter does not add a second
tangent direction.  In particular

```text
exp(i theta D):(Z,W)->(Z+i theta,e^(i theta)W)
```

keeps `I` fixed, while the desired rotation

```text
exp(i theta E):(Z,W)->(Z,e^(i theta)W)
```

changes it.  This is the geometric form of the already observed fact that
every Roy translation is a function of the single operator `D`.

The identity

```text
exp(i theta E)=exp(-i theta N) exp(i theta D)         (1.3)
```

does not solve the problem: the factor `exp(-i theta N)` asks for all
normal derivatives through order `A`, which the scalar orbit estimate does
not control.

## 2. Exact periodic cancellation of the Z displacement

Write `alpha=theta/(2 pi)`.  Choose any `A+1` consecutive integers
`l_0,...,l_A` and let `w_l` be the Lagrange weights that evaluate a
polynomial of degree at most `A` at zero from the nodes `alpha+l`:

```text
w_l=product_(m!=l) (-(alpha+m))/(l-m).                (2.1)
```

Then

```text
sum_l w_l(alpha+l)^r = 1  if r=0,
                       0  if 1<=r<=A.                (2.2)
```

Because `exp(2 pi i l E)=1` on `W^0,...,W^B`, (2.2) gives the exact operator
identity on the bidegree box

```text
sum_l w_l exp(i(theta+2 pi l)D)=exp(i theta E).       (2.3)
```

Thus complex time contains a valid transverse recovery formula.  It is
important not to discard it merely from the leaf argument.

The formula also gives the exact price of removing the `Z` shift.

* At least `A+1` generic time samples are required, since the moments of
  orders `0,...,A` in (2.2) are independent.
* Centering the consecutive integers around zero keeps the target inside
  their convex hull.  For the Fourier angles used to recover `B+1` modes,
  `alpha=a/M` with `M>B`; the product formula (2.1), including denominator
  clearing, gives the sufficient crude bound
  `log height(w_l)=O(A log(A+M))`.  Thus clearing/combining the weights costs
  `N^(6/5+o(1))<N^u` in logarithmic scale.
* The largest required imaginary time is `Theta(A)`.  This is much larger
  than the current small disk radius `r=N^(33/50+o(1))`.

Therefore the algebraic interpolation is subcritical; the missing step is
an analytic smallness theorem at its distant sample points.

## 3. Why the continuation order is AB, not B

On a real `y` interval, put

```text
g(y)=f(iy)=sum_(j=0)^B q_j(y) exp(ijy),
deg q_j<=A.                                          (3.1)
```

The functions

```text
y^a exp(ijy),       0<=a<=A, 0<=j<=B                 (3.2)
```

are linearly independent and form a confluent exponential-polynomial
space of total dimension

```text
R=(A+1)(B+1).                                        (3.3)
```

One can also obtain (3.1) as a confluent limit of an exponential sum with
`R` distinct, purely imaginary frequencies: replace each repeated
frequency `j` by `j+epsilon nu_a`, take divided differences, and let
`epsilon->0`.  Nazarov's local estimate is uniform in the frequencies, so
its exponent `number of terms - 1` becomes `R-1`, not `B`.

For intervals `E subset I`, the resulting inequality has the form

```text
sup_I |g| <= (C |I|/|E|)^(R-1) sup_E |g|,            (3.4)
```

because all limiting frequencies are purely imaginary.  Taking
`|E|=Theta(r)` and `|I|=Theta(A)` gives

```text
log amplification
 <= (R-1) log(C A/r)
 =N^(9/5+o(1)).                                      (3.5)
```

Here

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)), r=N^(33/50+o(1)),
u=27/20,
9/5 > 27/20.                                        (3.6)
```

The bound available on the initial disk is `exp(-N^(u+o(1)))`; subtracting
the loss (3.5) gives no small value at the points needed in (2.3).  Data on
the original real grid are weaker than the whole-disk hypothesis granted
here, so they cannot improve this conclusion without an additional
two-variable theorem.

Primary analytic reference: F. L. Nazarov, *Local estimates for exponential
polynomials and their applications to inequalities of the uncertainty
principle type*, Algebra i Analiz 5:4 (1993), 3--66; English translation,
St. Petersburg Math. J. 5:4 (1994), 663--717.  The frequency-independent
form of its local inequality is exactly what permits the confluent passage.

## 4. The local D-jet formulation has the same product barrier

At `(Z,W)=(0,1)`, let a polynomial `q` in `D` represent pure Euler
rotation evaluation.  On the monomial `Z^iW^j`,

```text
(q(D)Z^iW^j)(0,1)=q^(i)(j).                          (4.1)
```

To equal `P(0,e^(i theta))` for every `P`, it must satisfy

```text
q(j)=e^(ij theta),
q^(i)(j)=0,       1<=i<=A, 0<=j<=B.                 (4.2)
```

If the values in the first line are not all equal, `q` is nonconstant and

```text
product_(j=0)^B (X-j)^A divides q'(X).                (4.3)
```

Hence

```text
deg q >= A(B+1)+1=N^(9/5+o(1)).                      (4.4)
```

The same lower bound follows already for the first Euler functional by
replacing `q(j)` in (4.2) with `j`.  Thus consecutive local `D` jets cannot
produce even `E P(0,1)` below product order.  Formula (2.3) avoids this
local degree only by using times at distance `Theta(A)`; equation (3.5)
then restores the same exponent analytically.

## 5. Why the named analytic packages do not change the result

**Cauchy and three-lines.**  Cauchy controls more `D` derivatives or more
points on the same leaf.  A long rectangle joining the initial disk to
height `Theta(A)` has a propagation/observability constant governed by the
same finite-dimensional restriction problem (3.1).  Three-lines cannot
turn a one-leaf estimate into a transverse derivative estimate.

**Paley--Wiener and Bargmann--Fock.**  The restriction (3.1) has frequencies
`0,...,B` with multiplicity `A+1`.  Fourier or Fock language makes the
frequency blocks orthogonal only after a global norm is known.  Inferring
that norm from a short interval has a smallest restriction singular value
with the Remez loss (3.5).  Orthogonality removes conditioning after
observation; it does not supply the missing observations.

**Heat kernels.**  Forward heat flow damps Euler modes but does not remove
the polynomial `Z` amplitudes.  Backward heat flow amplifies the discarded
high modes.  More importantly, a heat norm of the orbit function remains a
norm on (3.1), so recovering point values outside the observed interval is
still subject to its rank-`R` observability constant.

**Theta periodization.**  Periodizing complex time is precisely the useful
identity (2.3).  Exact cancellation of a nilpotent block of length `A+1`
requires `A+1` independent moments.  Gaussian theta weights can smooth the
sum, but without a new automorphic identity they neither make those distant
samples Roy-small nor make the residual nilpotent moments vanish exactly.

Consequently these methods identify a clean alternate interface but do not
close it.  A successful replacement theorem would have to give, for the
same integral Roy polynomial, a long-imaginary-orbit estimate through
`|Im t|=Theta(A)` with loss `o(N^u)`, or genuine transverse control.  Such a
theorem is strictly stronger than the present scalar disk/grid estimate and
is not supplied by the standard analytic transforms above.

## 6. Reproduction

Run

```text
python computations/check_t4_complex_time_dflow_euler_packet_nogo.py
```

The checker verifies the exponent ledger, the `D`-leaf invariant, exact
periodic Lagrange cancellation, the `A+1` moment rank, and the Hermite
product-degree lower bound on finite exact examples.
