# T2 weighted assembly: adjacent-window theorem and energy recurrence

Date: 2026-11-26

## 1. Scope and verdict

This note constructs the first typed weighted assembly object for a minimal
pair of adjacent T2 windows.  It also gives the exact recurrence for an
arbitrary finite chain.  The construction is deliberately separated from a
claim about the final stabilized T2 source: the coefficient-to-state maps at
the caps and at the central defect have not yet been identified with the
source decomposition used below.

The closed statement is a same-object linear-algebra theorem.  It provides:

```text
an explicit assembly A_n from cap/residual/kernel coordinates;
an exact description of ker A_n;
a positive kernel complement, supported only on ker A_n;
an exact positive Gram A_n^T G_W A_n+K;
the cap-to-bottom metric-defect telescope;
the actual changing-mode T2 operator that must be inserted in the recurrence.
```

It does **not** add unrelated local Gram matrices and call the result a Gram
on a global source.  Every local term is pulled back by a displayed row of
one assembly matrix.

## 2. Two adjacent windows

Let `V_0,V_1` be two copies of the 45-dimensional seven-layer rational
space, with positive Grams `G_0,G_1`.  Let

```text
T_0:V_0 -> V_1
```

be the complete changing-mode exterior transfer.  Introduce coordinates

```text
F_1 = V_0 direct-sum V_1 direct-sum H,
(c,r,h) = (top-cap state, new window residual, invisible stabilization),
W_1 = V_0 direct-sum V_1.
```

Define

```text
z_0=c,                         z_1=T_0 c+r,
A_1(c,r,h)=(z_0,z_1),

        [ I  0  0 ]
A_1  = [ T_0 I  0 ].                                  (2.1)
```

Thus

```text
ker A_1 = 0 direct-sum 0 direct-sum H.                (2.2)
```

For any positive Gram `H_+` on `H`, put

```text
G_W=diag(G_0,G_1),
K=diag(0,0,H_+),
G_F=A_1^T G_W A_1+K

   [ G_0+T_0^T G_1 T_0   T_0^T G_1  0 ]
 = [ G_1 T_0             G_1          0 ].            (2.3)
   [ 0                   0            H_+]
```

Equation (2.3) is a matrix identity on the one object `F_1`.  Moreover

```text
x^T G_F x
 = ||c||_(G_0)^2+||T_0c+r||_(G_1)^2+||h||_(H_+)^2.   (2.4)
```

Hence `G_F` is positive definite.  Notice that `K` need not be positive on
all of `F_1`; it is positive exactly where the pullback is blind.  Replacing
`K` by a separately chosen positive full-source form would double-charge the
visible coordinates.

The same formulas cover the smallest odd/even packet: use the odd local
chart for `V_0`, the even recovered chart for `V_1` (or conversely), and put
their based comparison into `T_0`.  This labels the two parity charts
without pretending that parity changes the regular raw transfer formula.

## 3. Actual changing-mode operator

In the ten-dimensional weight coordinates of the existing graph-gauge
theorem, let

```text
w=(0,1,2,3,-1,0,1,2,3,2),
D_j=diag(((j+1)/j)^w).
```

For a regular triple `(e-2,e-1,e)`, the calibrated mode operator is

```text
M_e=S_(e-2)^(-1) Delta_(e-2)^(-1) Delta_(e-1) S_e.   (3.1)
```

Thus, up to the already documented incoming-index convention, the vector
step and its seven-layer step are

```text
R_(j,e)=D_j M_e,
T_(j,e)=wedge^2 R_(j,e).                              (3.2)
```

This is the changing-mode map to insert in (2.1), not the shared-mode color
map `wedge^2 D_j` alone.  The checker calibrates `M_e` against the raw
`20 x 20` solve through the existing source-of-truth routine, specializes
the first legal adjacent instance `(j,e)=(3,8)`, and builds (3.2) by its
`2 x 2` minors.  In the local orthonormal weight Grams the defect

```text
E_(j,e)=I-T_(j,e)^T T_(j,e)                           (3.3)
```

is nonzero.  Therefore the shared-mode pullback identity cannot simply be
reused across a changing-mode step.

## 4. Finite-chain assembly

For transfers `T_k:V_k->V_(k+1)`, define source coordinates

```text
F_n=V_0 direct-sum V_1 direct-sum ... direct-sum V_n direct-sum H,
x=(c,r_1,...,r_n,h),
z_0=c,
z_(k+1)=T_k z_k+r_(k+1).                              (4.1)
```

Let `P_(a,b)=T_(b-1)...T_a`, with `P_(a,a)=I`.  The visible block of the
assembly is the unit lower-triangular matrix

```text
(A_n)_(k,0)=P_(0,k),
(A_n)_(k,l)=P_(l,k)  for 1<=l<=k,
(A_n)_(k,l)=0        for l>k,                         (4.2)
```

and the `H` column is zero.  Consequently

```text
ker A_n=H,                                            (4.3)
```

without a rank assumption on any `T_k`.  With

```text
G_W=diag(G_0,...,G_n),   K=diag(0,...,0,H_+),
G_F=A_n^T G_W A_n+K,                                  (4.4)
```

one has the exact energy identity

```text
x^T G_F x=sum_(k=0)^n ||z_k||_(G_k)^2+||h||_(H_+)^2. (4.5)
```

This proves positivity on the assembled source and makes the charge owner
explicit.  Formula (4.2) is also the requested reusable recurrence: append
one window by left-multiplying every old state row by `T_n` and adjoining
one identity residual block.  It can be evaluated in streaming memory; no
growing dense symbolic Gram is required.

## 5. Cap-to-bottom telescope

Set all residuals and `h` to zero.  Write

```text
P_0=I,      P_(k+1)=T_k P_k,
E_k=G_k-T_k^T G_(k+1)T_k.                            (5.1)
```

Then on the same cap vector `c`, direct substitution gives

```text
P_n^T G_n P_n
 =G_0-sum_(k=0)^(n-1) P_k^T E_k P_k.                 (5.2)
```

This is the exact cap-to-bottom identity.  It converts a noncommuting
product estimate into an additive metric-defect problem.  In particular:

```text
E_k=0 for every k  =>  bottom energy=cap energy;
sum P_k^T E_k P_k <= theta G_0, theta<1
                    => bottom energy >= (1-theta) cap energy.          (5.3)
```

The full cap-only assembly energy also satisfies

```text
sum_(q=0)^n P_q^T G_q P_q
 =(n+1)G_0-sum_(k=0)^(n-1)(n-k)P_k^T E_k P_k.        (5.4)
```

Equations (5.2)--(5.4), rather than multiplication of local inverse norms,
are the correct next target.  They show exactly what must be proved about
the changing-mode family: a signed or relatively bounded accumulated defect
on the cap-generated orbit.  Positivity of (4.4) alone does not provide the
lower bound in (5.3).

## 6. Strict remaining boundary

Closed here:

```text
minimal adjacent-window weighted assembly;
exact ker A and positive kernel complement;
same-object positive Gram identity;
actual calibrated changing-mode operator in the assembly;
arbitrary-window block recurrence;
exact cap-to-bottom defect telescope.
```

Still open:

```text
identify the real stabilized coefficient source F_T2,N with (4.1);
insert the top cap, rank-28 central defect and bottom cap into that identity;
prove an all-window bound for the accumulated defects in (5.2);
compare the resulting Gram with the actual T4 endpoint Gram.
```

The first new analytic target is therefore not another local condition
number.  It is an orbitwise estimate for

```text
sum P_k^T E_k P_k
```

with the parity-chart comparisons and the unique central defect included.

## 7. Checker

Run

```text
python computations/t2_weighted_assembly_adjacent_window.py
```

It checks the two-window and finite-chain identities exactly on independent
rational test data, verifies the kernel complement and positivity by an
exact `LDL` test, calibrates the true changing-mode operator, constructs its
45-dimensional compound at `(j,e)=(3,8)`, and certifies that its local metric
defect is nonzero.  It never constructs a growing global T2 matrix.
