# T4 multiauxiliary phase selection versus cyclotomic norm audit

Date: 2026-11-27

## 0. Verdict

The all-phase `ArithmeticPeriodCellObservability` interface is false for the
actual Waldschmidt--Roy polynomial, as proved in
`T4-ACTUAL-ROY-SHORTSPACE-BRANCH-ESCAPE-AUDIT.md`.  A natural repair is to
select a different short auxiliary polynomial for each Fourier phase and to
impose the `A+1` required branch-cell inequalities during the affine-box
construction itself.

That repair has enough ambient coefficient volume, but the standard route
from it to a nonzero cyclotomic scalar has an exact budget contradiction.
Let

```text
A=N^(t0+o(1)),                U=N^(u+o(1)),
log H(P)<=Delta=N^(delta+o(1)),
d_eff=N^(c+o(1))
```

where `d_eff` is the effective rational rank of the root-of-unity readout in
one additive coefficient row.  Resolving `A+1` complex branch forms to
precision `exp(-U)` costs affine-fibre codimension

```text
C_branch=N^(t0+u-delta+o(1)).                        (0.1)
```

The cyclotomic coefficient readout has rational rank at most

```text
R_read=N^(t0+c+o(1)).                                (0.2)
```

Consequently dimension/box counting can force even one selected short
direction to survive the exact readout kernel only if

```text
delta+c>u.                                           (0.3)
```

On the other hand, a surviving coefficient is an algebraic integer in a
field of degree at least `d_eff`.  Its other conjugates have logarithmic
height at least the standard ledger `Delta+O(J)`, where `J` is the retained
W-width.  The ordinary field norm can isolate the chosen embedding with
`o(U)` loss only if

```text
c+max(delta,b)<u,       J=N^(b+o(1)),                (0.4)
```

which implies `delta+c<u`.  Conditions (0.3) and (0.4) are incompatible.
The same factor `N^rho` multiplies both sides for an exterior packet of rank
`N^rho`, so using many auxiliary polynomials does not change the sign.

Thus the multiauxiliary idea does repair the false quantifier at the analytic
level, but affine-fibre survival followed by an ordinary cyclotomic norm
cannot close Schanuel.  A future route needs a primitive/rational readout
whose nonzero minor has no growing-conjugate charge, or a same-object
finite-place gain that replaces the scalar norm.

```text
ALL_PHASE_SAME_P_OBSERVABILITY:                  FALSE
PHASE_SPECIFIC_AFFINE_BOX_SELECTION:             AVAILABLE
BRANCH_CONSTRAINT_CODIMENSION_EXPONENT:          t0+u-delta
CYCLOTOMIC_READOUT_RANK_EXPONENT:                t0+c
DIMENSION_FORCES_READOUT_SURVIVAL:               delta+c>u
SUBCRITICAL_ORDINARY_NORM_REQUIRES:               delta+c<u
EXTERIOR_PACKET_CHANGES_CONTRADICTION:            FALSE
MULTIAUXILIARY_CYCLOTOMIC_NORM_PROVIDER:          IMPOSSIBLE_BY_THIS_LEDGER
SCHANUEL_PROVED:                                  FALSE
```

## 1. Combined affine-box count

Let `X=floor(exp(Delta))` and let the coefficient lattice have rank `L`.
The multivector Waldschmidt lemma partitions `{0,...,X}^L` by approximate
values of complex linear forms.  For one branch phase put

```text
ell_n(P)=P(L+i(theta+2 pi n),3 exp(i theta)),
0<=n<=A.                                             (1.1)
```

The coefficient `l1` norm of each form has logarithm

```text
O(Delta+A log(A+2)+B),                               (1.2)
```

which is `o(U)` on the active tuple.  Dividing both real coordinates of
each `ell_n` into intervals of width `exp(-U)` therefore adds at most

```text
log B_branch=O(A U)                                  (1.3)
```

to the logarithm of the box count.  One occupied affine fibre consequently
contains a rational short span of codimension at most

```text
log B_branch/log(X+1)
 =O(A U/Delta)=N^(t0+u-delta+o(1)).                  (1.4)
```

The pre-existing disk constraints contribute
`O(U^2/Delta)=N^(2u-delta+o(1))`.  For the active values
`(t0,u,delta)=(6/5,27/20,1)`, their exponent is `17/10`, while the new
branch contribution has exponent `31/20`.  Hence the combined ambient
short space can still be large inside the full coefficient box of exponent
`t0+t1=9/5`.

This positive count is not yet arithmetic survival.  The branch forms
factor through a much smaller cyclotomic coefficient readout, and all
differences in the occupied fibre may lie in its exact kernel.

## 2. Exact readout rank

Restrict the W-degrees to `J=N^(b+o(1))` consecutive modes.  At a primitive
M-th root `zeta`, one additive coefficient row maps as

```text
(c_0,...,c_(J-1)) |-> sum_(j<J)c_j 3^j zeta^j.       (2.1)
```

Over Q its rank is

```text
d_eff=min(J,phi(M))                                  (2.2)
```

up to endpoint constants; taking prime `M>J` makes it exactly `J`.  Across
`A+1` additive rows, the complete coefficient readout therefore has rank
at most `(A+1)d_eff`, giving (0.2).

Let `S` be the rational span of the combined-box differences.  The sharp
dimension bound is

```text
dim image(S)>=max(0,R_read-codim(S)).                (2.3)
```

Generic position cannot be assumed.  To force a nonzero image using only
the affine-fibre theorem one needs `R_read>C_branch`.  Comparing (0.1) and
(0.2) yields exactly (0.3).

For the active height `delta=1`, this already requires

```text
c>u-delta=7/20.                                      (2.4)
```

The stronger pre-existing disk-survival condition for a separate W-block is
`delta+t0+b>2u`, namely `b>1/2`; it does not weaken (0.3).

## 3. The norm inequality has the opposite sign

Suppose a selected difference survives (2.1).  Some coefficient

```text
a_i=sum_(j<J)c_(i,j)3^j zeta^j                       (3.1)
```

is a nonzero algebraic integer.  Every conjugate satisfies

```text
log max(1,|sigma(a_i)|)
 <=Delta+O(J+log J).                                 (3.2)
```

The algebraic norm is a nonzero integer, so isolating the chosen embedding
from the other embeddings gives only

```text
-log|a_i|<=N^(c+max(delta,b)+o(1)).                  (3.3)
```

To contradict a branch-derived upper bound
`|a_i|<=exp(-N^(u+o(1)))`, the right side of (3.3) must be `o(N^u)`, which
is (0.4).  Since `max(delta,b)>=delta`, (0.4) implies
`delta+c<u`, contradicting the forced-survival condition (0.3).

Taking determinants of `r=N^(rho+o(1))` selected coefficient vectors gives
negative exponent `rho+u` and conjugate-height exponent at least
`rho+delta+c`.  The `rho` cancels.  Alternation therefore does not turn the
two strict inequalities into a feasible chamber.

## 4. What is and is not ruled out

This audit does not say that no specially chosen auxiliary polynomial can
have both small branches and an unusually cheap algebraic coefficient.  It
says that the current multivector affine-box guarantee plus the ordinary
cyclotomic product formula cannot prove that combination: the amount of
cyclotomic rank needed to force survival is already too expensive to isolate
at one embedding.

Nor does this rule out a primitive minor fixed in advance.  If a translated
coset or theta/Hecke construction forced a nonzero rational/unit minor while
retaining the Roy and branch bounds, the degree `d_eff` would not be paid in
the same way.  No such compatible inhomogeneous covering or finite-place
supplier is presently constructed.

## 5. Reproduction

Run

```text
python computations/check_t4_multiauxiliary_phase_cyclotomic_norm_nogo.py
```

The checker verifies the exact rank of small prime cyclotomic readouts and
the active exponent inequalities, including the incompatible survival and
norm chambers.
