# T4 shell-threshold dual-escape audit

Date: 2026-11-28

## 0. Verdict

The active shell-observability problem has an exact dual functional.  Let
`L_R` be the saturated literal kernel in one `R`-node window, let

```text
U_R(H)=span_Q{v in L_R:||v||_2<=H},
S_W(H)=sum_s tau_s U_R(H) subset K_W,
```

and assume the full translated local kernels span `K_W`.  For a nonzero
functional `ell in K_W^dual`, define its first detection radius

```text
h_R(ell)=min_{s,v}{||v||_2:
                   v in L_R, ell(tau_s v)!=0}.       (0.1)
```

Then the canonical window-observability threshold is exactly

```text
rho_obs(R,W)=max_(ell!=0) h_R(ell),                  (0.2)
S_W(H)=K_W iff H>=rho_obs(R,W).                      (0.3)
```

The maximum is projective: scaling `ell` changes nothing.  Equations
(0.1)--(0.3) are also a local-dual statement.  If an ambient representative
`y` of `ell` is restricted to window `s` and orthogonally projected to
`L_R`, call the result `z_s in L_R^dual`.  With

```text
eta_L(z)=min{||v||_2:v in L, <z,v>!=0},             (0.4)
```

one has

```text
h_R(ell)=min_s eta_(L_R)(z_s).                       (0.5)
```

This reduction does not yet yield a contradiction from covolume or theta.
For a saturated lattice, `eta_L(z)` can exceed the determinant mean scale by
an arbitrarily large factor.  The elementary inequality

```text
eta_L(z)>=1/||z||                                    (0.6)
```

has the wrong direction for an observability upper bound.  A short global
dual vector is precisely the phenomenon that determinant-only arguments do
not exclude, so using full-dual theta here would assume the missing rank-one
near-semistability theorem rather than prove it.

For the canonical literal model `(m,T,R,W)=(2,3,3,6)`, the common
annihilator at squared threshold six has

```text
eta_(L_R)(z_s)^2=8
```

in every window.  Hence `rho_obs=sqrt(8)`: the numerical model exactly
matches the shell-rank jump already found.

```text
WINDOW_OBSERVABILITY_MINMAX_THRESHOLD:              PROVED
COMMON_ANNIHILATOR_EQUALS_ALL_LOCAL_ESCAPE_GT_H:    PROVED
SLIDING_BLOCK_DUAL_SUBSHIFT_MODEL:                   PROVED
DUAL_NORM_GIVES_REQUIRED_ESCAPE_UPPER_BOUND:         FALSE
COVOLUME_MEAN_CONTROLS_ESCAPE_RADIUS:                FALSE
LITERAL_CANONICAL_OBSERVABILITY_THRESHOLD_SQUARED:  8
ACTIVE_ESCAPE_RADIUS_BELOW_EXP_oN:                   OPEN
ACTIVE_SHELL_OBSERVABILITY_MINOR:                    OPEN
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact min--max threshold

For fixed `H`, a functional `ell` annihilates `S_W(H)` if and only if

```text
ell(tau_s v)=0
```

for every window and every `v in L_R` of norm at most `H`.  By definition,
this is equivalent to `h_R(ell)>H`.  Thus

```text
S_W(H)!=K_W
 iff there exists ell!=0 with h_R(ell)>H.            (1.1)
```

As `H` passes the discrete set of local lattice lengths, `S_W(H)` changes
only finitely many times before the full local kernels, and hence `K_W`, are
spanned.  Therefore the supremum over projective functionals is attained,
and (1.1) proves (0.2)--(0.3), with the displayed closed-threshold
convention.

If `y` is an ambient representative of `ell`, write `y_s` for its coordinate
block on window `s`.  For `v in L_R`,

```text
ell(tau_s v)=<y_s,v>=<Pi_(L_R)y_s,v>.                (1.2)
```

The projection `z_s=Pi_(L_R)y_s` belongs to `L_R^dual`, because its pairing
with every integral `v in L_R` is integral.  Equations (0.4), (1.2) prove
(0.5).

## 2. Sliding-block dual model

Choose integral columns spanning `U_R(H)` and place their translates into a
matrix

```text
C_W(H)=[tau_0 U_R(H) | ... | tau_(W-R) U_R(H)].     (2.1)
```

Then

```text
S_W(H)=image C_W(H),
Y_W(H)=ker C_W(H)^t=S_W(H)^perp.                    (2.2)
```

Equivalently, `y in Y_W(H)` exactly when every length-`R` block `y_s`
lies in `U_R(H)^perp`.  Thus `Y_W(H)` is a finite linear subshift or block
Toeplitz behavior.  The ordinary jet row space `K_W^perp` is always
contained in it, and

```text
dim(K_W/S_W(H))=dim Y_W(H)-T.                        (2.3)
```

This is a directly computable numerical model for active shell
observability.  Proving closure means proving that the only global sequence
whose every block lies in the local dual constraint is an ordinary jet-row
sequence.

A generic discrete Sobolev or uncertainty slogan does not prove this.  A
linear subshift can contain periodic low-complexity modes.  In the literal
example below, the surviving mode is supported on the value coordinates of
the even nodes; its norm grows only like the square root of the number of
nodes.  Literal active closure must use the arithmetic shape of
`U_R(H)^perp`, not translation and overlap alone.

## 3. Why determinant and dual norm do not close the gate

For nonzero `z in L^dual` and any `v in L` with `<z,v>!=0`, integrality and
Cauchy--Schwarz give

```text
1<=|<z,v>|<=||z|| ||v||,
```

which proves (0.6).  To show `eta_L(z)<=exp(o(N))`, one needs the opposite
kind of estimate.  It is false from covolume alone.

For an integer `M>=1`, take the saturated rank-two lattice in `Z^3`

```text
L_M=Z(1,0,0)+Z(0,1,M).                              (3.1)
```

Saturation follows because its `2 x 2` minors have gcd one.  Let `z_M` be
the projection of `(0,1,0)` to `span_R L_M`:

```text
z_M=(0,1,M)/(1+M^2).                                (3.2)
```

Then `z_M in L_M^dual`, and exact calculation gives

```text
||z_M||=(1+M^2)^(-1/2),
covol(L_M)=(1+M^2)^(1/2),
eta_(L_M)(z_M)=(1+M^2)^(1/2).                       (3.3)
```

The determinant mean scale is only

```text
covol(L_M)^(1/2)=(1+M^2)^(1/4).                    (3.4)
```

Thus the escape radius divided by the mean scale tends to infinity.  More
generally, for primitive `z`, if `M_z=ker(z:L->Z)`, the exact height formula
is

```text
covol(M_z)=||z|| covol(L).                           (3.5)
```

It controls the determinant of the silent hyperplane, not the covering
radius of its nonzero affine layers.  Bounding the shortest vector in such
a layer requires a covering/slope hypothesis; that is another form of the
missing near-semistability input.

## 4. Verified literal threshold

Use the saturated local basis and Gram matrix from the canonical
short-space audit.  Exact bounded enumeration proves

```text
dim U_R(sqrt(6))=2,
dim U_R(sqrt(8))=3.                                  (4.1)
```

In the six-node global model, let

```text
y=e_(value,0)+e_(value,2)+e_(value,4).               (4.2)
```

Its four window blocks alternate between

```text
(1,0,0,0,1,0),       (0,0,1,0,0,0).                (4.3)
```

For each pattern, exact enumeration using the inverse-Gram coordinate bound
shows

```text
min{||v||^2:v in L_R,<y_s,v>!=0}=8.                 (4.4)
```

Therefore `y` annihilates every canonical vector through squared threshold
six but is detected at squared threshold eight.  Since all translated
spaces at threshold eight span the global kernel, (4.4) proves both sides
of

```text
rho_obs(3,6)^2=8.                                   (4.5)
```

This provides a finite model for testing proposed active Sobolev,
uncertainty, or theta estimates: any valid theorem must reproduce the escape
radius rather than infer closure merely from overlap.

## 5. Active supplier

The exact remaining target can now be stated without reference to a chosen
local basis:

```text
ActiveWindowEscape:
  for some R in the redundant range and H=exp(o(N)), every nonzero
  ell in K_W^dual has a window s and v in L_R with
  ||v||<=H and ell(tau_s v)!=0.                      (5.1)
```

By Section 1, (5.1) is equivalent to canonical cross-window observability
and supplies an integral rational spanning frame of norm `exp(o(N))`.
It would imply the active rank-one lower bound.  A proof may use a genuine
jet-specific discrete Sobolev theorem, but it must bound the affine escape
radius in (0.4); determinant, local dimension and the central Gaussian
Hessian do not do so.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_shell_threshold_dual_escape.py
```

The checker verifies the sliding-block dimension identity, the exact local
escape radii, the min--max threshold in the canonical literal model, the
saturated skew-lattice obstruction, and all status markers.

