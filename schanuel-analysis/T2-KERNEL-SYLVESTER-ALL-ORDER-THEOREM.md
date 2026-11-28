# T2 kernel Sylvester all-order and rational nonexistence theorem

Date: 2026-11-25

## 1. Result and logical levels

For each of the three extension channels in the constant kernel flag, write

```text
C_4(e)X_i(e)-X_i(e-2)C_i(e)=E_i(e),   i=1,2,3.      (1)
```

The following statements are now proved, with their scopes kept separate.

1. Equation (1) has a unique solution in the appropriate formal Laurent
   space at `e=infinity`.
2. In the sheared coordinates below, that solution is a full formal power
   series to every order.
3. The homogeneous equation has no nonzero formal Laurent solution.
4. None of the three equations has a solution in `Q(e)^(2x2)`.
5. No convergence or analytic-summability assertion is made for the formal
   series.

Thus the earlier 147-class bounded ansatz exclusion is superseded by a
complete rational nonexistence theorem.  The formal solution is not a
rational moving splitting.

## 2. Exact sheared descriptor form

Put

```text
t=1/e,  phi(t)=t/(1-2t),
L(t)=diag(1,t^-1),  R(t)=diag(1,t),
P=[1 1/3; 1 0],
X(t)=L(t)P Y(t)R(t).                                (2)
```

After multiplying (1) by `t P^-1 L^-1`, it becomes

```text
Abar(t)Y(t)-t H(t)Y(phi(t))B_i(t)=G_i(t),            (3)
```

where all four matrix functions in (3) are regular at `t=0`, and

```text
Abar=A_0+tA_1+t^2A_2+...,
H=H_0+tH_1+...,

A_0=[0 1; 0 0],
A_1=[-5 -1; 0 1],
A_2=[-2 5/6; -6 -2],
H_0=I,
H_1=[-2 0; 6 0],
B_i(0)=I.                                           (4)
```

This is an index-two descriptor recurrence.  It is not legitimate to call
the original fixed-flag block regular singular merely from the pointwise
spectra of `C_4`: before (2), its leading part is nilpotent and singular.

## 3. All-order recurrence and the resonance calculation

Write `Y=sum_n Y_n t^n`.  At order `n`, multiplication by `A_0` fixes the
second row of `Y_n` and leaves its first row temporarily free.  The row-two
condition one order later has zero coefficient on that free row: this is a
genuine first-order resonance.

Two orders later, eliminate the second row supplied by the intervening
row-one equation.  If `r` is the free first row of `Y_n`, its coefficient in
the row-two compatibility equation is exactly

```text
(A_2-H_1)_(2,1) r = -12 r.                          (5)
```

The terms depending on `n`, on `B_i'(0)`, and on the still-free first row of
`Y_(n+1)` vanish in row two.  Hence (5) is the same invertible resonance
operator in all three channels and at every integer order.

At orders zero and one the only two initial compatibility rows are checked
exactly.  Their forcing data are

```text
i=1: G_0=[0 -1;0 0], G_1=[-1/2 0;0 0],
i=2: G_0=[0  6;0 0], G_1=[  -3 0;0 0],
i=3: G_0=[0 -1;0 0], G_1=[-1/2 0;0 0].             (6)
```

Equations (5)--(6) give an induction to every order: the row-one equation at
order `n+1` expresses row two of `Y_(n+1)` in terms of row one of `Y_n`, and
the row-two equation at order `n+2` then determines that row by division by
`-12`.

The same leading-order argument applied to a homogeneous Laurent series
starting at an arbitrary integer power forces its leading first row to
satisfy `-12r=0`.  It is therefore zero, a contradiction.  Thus the
homogeneous formal Laurent space is zero and the inhomogeneous formal series
is unique.

This proves formal existence and uniqueness only.  It supplies neither a
positive convergence radius nor a Gevrey or Borel summability bound.

## 4. Complete finite-pole obstruction

Column-vectorize (1) and clear the single common scalar denominator.  This
gives a polynomial first-order system

```text
M_0(e)x(e)+M_1(e)x(e-2)=f(e),                       (7)
```

with both endpoint matrices generically invertible.  Suppose a rational
solution has a finite pole orbit `alpha+2Z`.  Let `p_min` and `p_max` be the
first and last poles in that orbit.  At `e=p_min`, only the `M_0 x(e)` term
can have the extremal pole, so

```text
det M_0(p_min)=0.
```

At `e=p_max+2`, only the shifted term can have the extremal pole, so

```text
det M_1(p_max+2)=0.                                 (8)
```

Consequently a finite pole requires roots of the two squarefree endpoint
determinants separated by `2m` for some positive integer `m`.

The checker forms the exact dispersion resultant

```text
R_i(m)=Res_e(sqf(det M_0(e)),sqf(det M_1(e+2m))).    (9)
```

Its complete rational root dictionaries are

```text
i=1: {0:5, 1/2:2, -1/2:3},
i=2: {0:5, -1:1, 1/2:2, -1/2:2},
i=3: {0:6, -1:1, 1/4:1, -1/4:1,
      1/2:2, -1/2:3, -3/4:2}.                      (10)
```

Since every integer root is a rational root, (10) is a complete exact
certificate that (9) has no positive integer root.  By (8), every rational
solution of (1) would therefore be polynomial.

## 5. Infinity bound and polynomial exclusion

Every rational solution has a Laurent expansion at infinity.  By Section 3
it must equal the unique formal solution, for which `Y in Q[[t]]`.  Formula
(2) then bounds the entries of `X` by degree one (indeed it gives sharper
entrywise valuations).

Substitution of the deliberately larger ansatz

```text
X(e)=P_1 e+P_0
```

into each exact equation gives coefficient rank `8` and augmented rank `9`.
Thus no degree-at-most-one polynomial solution exists.  Combined with the
finite-pole theorem:

> None of the three difference-Sylvester equations has a rational solution.

This closes the rational-splitting alternative in the minimal lemma of
`T2-KERNEL-INVARIANT-FLAG.md`.  It does not obstruct nonrational meromorphic
or sectorial gauges, and it does not prove the independent all-`B`
cap-projection statement.

## 6. Relation to universal-denominator algorithms

The vectorized system (7) is precisely in the scope of the universal
denominator theory of Abramov and Khmelnov.  Here the endpoint dispersion is
empty, so the pole-orbit argument specializes the universal denominator to
`1`; no guessed list of denominators remains.

Relevant general references are:

- S. A. Abramov, *Rational solutions of linear differential and difference
  equations with polynomial coefficients* (1989),
  DOI `10.1016/S0041-5553(89)80002-3`;
- S. A. Abramov and D. E. Khmelnov, *Denominators of rational solutions of
  linear difference systems of an arbitrary order* (2012),
  DOI `10.1134/S0361768812020028`;
- J. Middeke and C. Schneider, *Denominator Bounds for Systems of Recurrence
  Equations using Pi-Sigma Extensions*, arXiv `1705.00280`.

These references justify the general algorithmic setting; the theorem above
uses the explicit endpoint proof and exact resultants, not a black-box CAS
claim.

## 7. Checker

Run

```text
python computations/t2_kernel_sylvester_all_order.py
```

It verifies (4)--(6), all three endpoint determinants and resultants, their
complete rational-root dictionaries, and the three exact rank `8/9`
polynomial contradictions.  It reports separately:

```text
formal_solution_to_all_orders=True,
formal_solution_unique_in_Q_Laurent_series=True,
convergence_claim=False,
universal_finite_pole_denominator=1,
rational_solution_exists=False,
all_B_projection_claim=False.
```
