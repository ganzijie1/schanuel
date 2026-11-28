# T2/T4 raw weighted terminal uniform bound

Date: 2026-11-27

## 1. Result

The finite raw coefficient pullback admits a uniform all-window terminal
energy bound even though its SKI basis has nonzero constant/bulk cross terms.
Let

```text
P_raw,q S_raw,q=a1_q,
G_q=S_raw,q^T S_raw,q,
mu_q=min{x^T G_q x : a1_q x=3E_q}.                    (1.1)
```

Then for every `q>=0`,

```text
9/2 <= mu_q <= 198.                                   (1.2)
```

Thus the raw weighted quotient energy has `O(1)` reciprocal height.  No
weighted-orthogonal returned representative is needed for (1.2); the cross
terms are retained by the constrained minimum.

This is a theorem for the raw coefficient identity metric and its exact
conormal pullback.  It is not an identification with the seven-layer
falling/Birkhoff metric or the finite CommonRoy metric.

## 2. Exact upper bound

For every window, the first six production labels are the `s=0` labels

```text
(0,0,0),(0,0,1),(0,0,2),(0,1,0),(0,1,1),(0,1,2).
```

The fixed vector

```text
y=(1,2,-3,0,-2,2)                                    (2.1)
```

on those labels satisfies

```text
Phi_q y=E_q,       ||y||^2=22                         (2.2)
```

for every `q>=0`.  The support assertion is literal: with ordinary jet
order at most one, an `s=0` column has no target entry with `t>=2`, while
the eight rows with `t=0,1` are independent of the upper window cutoff.
Direct substitution in those eight row types proves (2.2).

In each six-role block, `S_raw,q` has first column `3e_0`.  Placing (2.1)
in the actual role-zero columns gives the integral returned vector `z_q`
and

```text
S_raw,q z_q=3y,
a1_q z_q=3E_q,
z_q^T G_q z_q=||3y||^2=198.                           (2.3)
```

Therefore `mu_q<=198` for all windows.

## 3. Exact lower bound

The constant row of `P_raw,q` has precisely two nonzero entries, both one,
independently of `q`.  Hence its Euclidean squared norm is two.  If
`a1_qx=3E_q` and `w=S_raw,qx`, then

```text
P_raw,q w=3E_q,
x^T G_q x=||w||^2.
```

Cauchy--Schwarz on the constant row gives

```text
9=(c_raw w)^2 <= ||c_raw||^2 ||w||^2=2||w||^2,
```

which proves `mu_q>=9/2`.  The bound is insensitive to every other row and
therefore uniform.

## 4. Cross-term interpretation

In the integral SKI basis the returned vector has norm squared 198 and a
23-entry cross row.  Orthogonally projecting it to all of `ker(u)` gives a
vector of norm `9/2`, but that vector is not in `ker(B)`.  This does not
invalidate (1.2): the actual minimization is over the affine space

```text
{x:a1_qx=3E_q}=z_q+ker(a1_q),                         (4.1)
```

not over `z_q+ker(u)`.  The correct exact energy is the Schur quotient by
`ker(a1_q)`, or equivalently the raw leverage after the isometric pullback.

At `q=2` the already computed value is

```text
mu_2=9*(32317/2337)=96951/779,                         (4.2)
```

which lies strictly between the two universal bounds.

## 5. Remaining boundary

```text
all-q raw coefficient terminal upper bound             198;
all-q raw coefficient terminal lower bound             9/2;
raw weighted reciprocal height                         O(1);
SKI cross terms explicitly retained                    PROVED;
seven-layer/falling metric same-object assembly          OPEN;
CommonRoy metric same-object assembly                    OPEN;
WeightedTerminalEstimate for the actual analytic metric OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Gate I / Schanuel                                       OPEN.
```

Run

```powershell
python computations/check_t2_t4_raw_weighted_terminal_uniform_bound.py
```

for the exact row, vector, pullback and `q=2` leverage checks.
