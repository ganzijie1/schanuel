# T4 periodic `D`-flow: full Roy-parameter reoptimization

Date: 2026-11-27

## 0. Verdict

Allowing all five Roy exponents to vary does not open a parameter chamber
for the periodic complex-time recovery in
`T4-COMPLEX-TIME-DFLOW-EULER-PACKET-NOGO-AUDIT.md`.  This is not a defect of
the previously chosen point

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20).
```

The complete Roy region is nonempty, and all algebraic interpolation,
height, grid and integer-nonvanishing costs of the periodic selector are
already subcritical there.  The analytic transport has exactly two
chambers, and both are empty after intersecting with Roy admissibility:

```text
direct disk:       t0 <= s1;
long continuation: t0 > s1 and t0+t1 < u.             (0.1)
```

For the direct chamber define

```text
r=s0-1,  h=u-s0,  w=1+t0+t1-2u,
a=u-s1-t1,  q=s1-t0.                                  (0.2)
```

Roy gives `r,h,w,a>0`, while direct access gives `q>=0`, but identically

```text
r+h+w+a+q=0.                                          (0.3)
```

For the continuation chamber put `c=u-t0-t1>0`.  Then

```text
r+h+w+c=0.                                            (0.4)
```

Equations (0.3) and (0.4) are exact rational Farkas certificates.  Thus
there is no hidden piecewise-linear parameter room.  A successful periodic
route needs a genuinely stronger analytic statement whose long-orbit loss
has exponent strictly below `t0+t1`, or a disk radius not constrained by the
Roy grid exponent `s1`.  This audit does not supply either statement and
does not prove Schanuel's conjecture.

## 1. Complete exponent system

All five exponents are positive.  Roy's admissible region is

```text
max(1,t0,2t1) < min(s0,2s1),
max(s0,s1+t1) < u < (1+t0+t1)/2.                     (1.1)
```

Unpacking the maxima and minima gives the strict linear system

```text
1<s0,       t0<s0,       2t1<s0,
1<2s1,      t0<2s1,      t1<s1,
s0<u,       s1+t1<u,
2u<1+t0+t1.                                           (1.2)
```

These inequalities simultaneously account for the following conditions in
the current master record.

* Waldschmidt's finite-parameter input with
  `Delta=N`, `r_node=1+O(N^s1)`, `T0=N^t0`, `T1=N^t1`,
  `U=N^u` requires
  `max(1,t0,s1+t1)<u` and `2u<1+t0+t1`.
* The Roy grid and Cauchy halo use radius `N^(s1+o(1))` and derivative depth
  `N^(s0+o(1))`; their strict costs are `s1+t1<u` and `s0<u`.
* Coefficient height, raw evaluation and the existing selector ledgers use
  exponents `1`, `t0`, and `2t1`, all below `u`.
* The periodic Lagrange weights cost
  `O(A log(A+B+2))`, of exponent `t0`; Fourier/projector and final factorial
  costs have exponent at most `max(t0,t1)`.  They too are below `u`.
* The nonzero auxiliary-polynomial capacity condition is the entropy
  inequality `2u<1+t0+t1`.  Equivalently, coefficient dimension exponent
  `t0+t1` exceeds the exceptional exponent `2u-1`.

There are no additional independent exponent restrictions in these
ledgers.  For example, from (1.2),

```text
1<u,  t0<u,  t1<u,  2t1<u,
max(s0,s1+t1,t0)<u,  max(t0,t1)<s0.                  (1.3)
```

The multiplier/evaluation cutoff can be chosen with any exponent
`e_aux<u`; it is not a sixth optimization variable.  Floors, logarithms and
fixed constants are absorbed by the strict margins.

The Roy region itself is nonempty.  For example the old tuple satisfies all
of (1.2).  Consequently the conclusion below is an incompatibility caused
specifically by periodic analytic transport, not an empty starting region.

## 2. Exact analytic cost of periodic recovery

Let

```text
A=N^(t0+o(1)),   B=N^(t1+o(1)),
r_disk=N^(s1+o(1)).                                   (2.1)
```

The exact recovery formula needs `A+1` times congruent modulo `2 pi i`.
Since distinct congruent times are separated by `2 pi`, any such set has
diameter at least `2 pi A`; after optimal centering its maximum imaginary
height is `Theta(A)`.  Thus direct use of the Waldschmidt disk requires, at
power level,

```text
t0<=s1.                                               (2.2)
```

We deliberately grant equality in (2.2), ignoring constant-radius issues;
this only strengthens the proposed route.

If `t0>s1`, the restricted orbit is a confluent exponential polynomial of
dimension

```text
R=(A+1)(B+1)=N^(t0+t1+o(1)).                          (2.3)
```

Turan--Nazarov continuation from length `Theta(r_disk)` to
`Theta(A)` has logarithmic loss

```text
(R-1) log(C A/r_disk)
  =N^(t0+t1+o(1)) log N.                              (2.4)
```

The factor `t0-s1>0` changes only the positive constant multiplying
`log N`; it does not subtract from the power exponent.  Preserving an
`exp(-N^(u+o(1)))` value therefore requires

```text
t0+t1<u.                                              (2.5)
```

Equality does not suffice because (2.4) then has size `N^u log N`, not
`o(N^u)`.  Hence (2.2) and the conjunction `t0>s1`, (2.5) are the complete
piecewise-linear acceptance region for the proved periodic/Remez method.

## 3. Direct-disk chamber: exact Farkas certificate

Assume (1.2) and the favorable direct condition `t0<=s1`.  The five slacks
in (0.2) obey

```text
r>0, h>0, w>0, a>0, q>=0.
```

Direct expansion gives

```text
(s0-1)+(u-s0)+(1+t0+t1-2u)
 +(u-s1-t1)+(s1-t0)=0.                               (3.1)
```

The left side of (3.1) is strictly positive, a contradiction.  This
certificate uses only four load-bearing Roy inequalities:

```text
1<s0,  s0<u,  s1+t1<u,  2u<1+t0+t1,
```

plus the proposed disk reach.  Altering the other grid or height margins
cannot create a chamber.

An equivalent interpretation is useful.  The first three Roy slacks force

```text
t0+t1-u=(s0-1)+(u-s0)+(1+t0+t1-2u)>0,                (3.2)
```

whereas `t0<=s1` and `s1+t1<u` force `t0+t1<u`.

## 4. Continuation chamber: exact Farkas certificate

Assume the sample points are outside the disk and demand the subcritical
continuation condition (2.5).  Set

```text
c=u-t0-t1>0.
```

Then

```text
(s0-1)+(u-s0)+(1+t0+t1-2u)+(u-t0-t1)=0.              (4.1)
```

Again every summand is strictly positive.  This is independent of the
value of `s1`, so optimizing the disk radius inside the Roy region cannot
repair the Remez branch once long continuation is needed.

In particular Roy admissibility uniformly implies

```text
t0+t1-u=r+h+w>0.                                     (4.2)
```

This is the same coefficient-cell obstruction seen in the origin-Hermite
and full curve-interpolation audits, now recovered directly from the
analytic continuation cost.

## 5. Exact completion boundary

### 5.1 Approaching the boundary with `N` does not create a Roy chamber

Roy's criterion quantifies over one fixed admissible five-tuple and then
over all sufficiently large `N`.  Replacing the five exponents by
`N`-dependent values is therefore not an allowed parameter reoptimization
for the theorem.

Even as a formal relaxation it does not make the **available
Turan--Nazarov ledger** a little-oh transport estimate.  If all inequalities
are imposed pointwise, set

```text
epsilon_N=t0(N)+t1(N)-u(N)=r_N+h_N+w_N>0.             (5.1)
```

For every genuinely longer continuation interval the bound used by the
current method charges a fixed positive logarithm (and, when the radii
differ by a power, an additional `(t0-s1) log N`).  If `L_N` denotes this
charged upper-bound term, then

```text
L_N/N^u >= c N^epsilon_N.                              (5.2)
```

for a fixed `c>0` in the granted finite-dimensional estimate.  This ratio
is not `o(1)`: if `epsilon_N log N` diverges it grows, and if that product is
bounded it stays at constant scale.  Letting all Roy margins collapse can
therefore remove the visible power gap only at the price of losing both the
fixed-tuple hypothesis and the strict `o(N^u)` acceptance estimate supplied
by this theorem.  It is not a third feasible chamber.  This statement is
not a lower bound on the optimal analytic-continuation constant; improving
that constant is precisely the open theorem isolated by this audit.

The full reoptimization result is

```text
ROY_ADMISSIBLE_REGION:                         NONEMPTY
WALDSCHMIDT_GRID_HEIGHT_CONDITIONS:            INCLUDED
PERIODIC_ALGEBRAIC_WEIGHT_COST:                SUBCRITICAL
PERIODIC_DIRECT_DISK_CHAMBER:                  EMPTY
PERIODIC_TURAN_NAZAROV_CHAMBER:                EMPTY
N_DEPENDENT_BOUNDARY_ESCAPE:                   NOT ROY / NOT LITTLE-O
FARKAS_CERTIFICATES:                           (3.1), (4.1)
NEW_PARAMETER_ROOM_FROM_REOPTIMIZATION:        NONE
LONG_IMAGINARY_ORBIT_THEOREM_BELOW_AB_COST:    OPEN
SCHANUEL_PROVED:                               FALSE
```

The negative result is method-specific.  It rules out the current exact
periodic interpolation combined with the current Waldschmidt disk and the
rank-`(A+1)(B+1)` Turan--Nazarov estimate.  It does not rule out a new
same-object theorem exploiting arithmetic cancellation to obtain a loss
strictly smaller than the coefficient-cell exponent `t0+t1`.

## 6. Reproduction

Run

```powershell
python computations/check_t4_periodic_dflow_full_parameter_reoptimization.py
```

The checker uses exact `Fraction` arithmetic.  It verifies the complete
decomposition of (1.1), all stated cost implications, nonemptiness of the
base region at two rational witnesses, both Farkas identities coefficient by
coefficient, and the required report anchors.  It performs no floating-point
optimization and constructs no growing matrix.
