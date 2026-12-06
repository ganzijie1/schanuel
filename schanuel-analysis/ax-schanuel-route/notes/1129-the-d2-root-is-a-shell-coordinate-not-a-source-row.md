# The deficit-two root is a shell coordinate, not a source row

## 1. Correct space direction

Put `r_m=(B+m,2)`.  The endpoint calculation gives a boundary-coordinate
column

\[
 \Delta\operatorname {Eval}
 (T^{B-1}w^2e_*)=b_{m+1}(B-1)e_{r_m}.             \tag{1}
\]

Here `e_(r_m)` belongs to the coordinate space indexed by wall rows.  It
is not a row in the inverse-system probe space.  Therefore the expression
`rho_A(e_(r_m))` is ill typed.

Let `Z_m` have rows representing `K_m/K_(m+1)` in boundary coordinates.
Pairing (1) with the relation shell gives the actual leakage column

\[
 \boxed{v_m=b_{m+1}(B-1)Z_m[:,r_m].}              \tag{2}
\]

Note 1118 formerly proposed the source-space row
`rho_A(E_(m+1)[r_m,*])`.  Although that expression is well typed, Note
1131 shows that the untransposed row quotient is not the quotient dual to
kernel nesting.  Thus it cannot currently be equated with (2).  Applying
`rho_A` directly to the boundary vector `e_(r_m)` is additionally ill
typed.

## 2. The observed exact finite pattern

Actual modular computations first exposed the stronger identity

\[
 \lambda_{r_m}=0\quad\text{for every }\lambda\in K_m,        \tag{3}
\]

and likewise for `K_(m+1)`, in every audited shell.  Consequently

\[
 Z_m[:,r_m]=0                                                \tag{4}
\]

there, so the first torsion-root leakage is literally zero before any
preceding-`Pi_n` elimination.

This is stronger than the required prefix membership.  Note 1130 proves
the following useful conditional implication: if the finite nesting
`K_(m+1) subset K_m` has an all-order proof, then the single
endpoint-logarithm vector, whose normalized image is

\[
 \widehat C_my_0=\sum_{h=0}^{m}b_h(B-1)e_{(B+h,2)},
\]

lets that nesting kill the earlier coordinates inductively, leaving
`b_m(B-1)\lambda_(B+m,2)=0` with `b_m(B-1)>0`.  At present the nesting
itself is verified only in finite charts, so (3)--(4) remain finite
evidence rather than an unconditional all-page theorem.

## 3. Why the low-deficit commutator theorem does not prove it

Note 1116 proves

\[
 \Gamma_j(q,d)=0\quad(d<B-j).                                \tag{5}
\]

Since `2<B-j`, (5) kills the window-commutator contribution in the actual
normalized evaluation at `r_m`.  But (5) is a statement about a row of the
source-evaluation operator.  Equation (3) is a statement about the
coordinate projection of its left relation kernel.  A zero commutator row
does not force every kernel relation to have zero coefficient on that row.
Thus (4) is not a formal consequence of Note 1116.

What (5) does provide is a simplification: any proof of (3) may use the
endpoint-only normalized row at deficit two; no window-crossing correction
can enter.

## 4. Exact inverse-system target

Let `P` be the normalized lower rectangle, let `X` span `ker P`, and put

\[
 V_m=\widehat C_mX.                                          \tag{6}
\]

Then `K_m=ker(V_m^T)`.  The desired all-order statement is the
deficit-two coloop identity

\[
 \boxed{
 \ker(V_m^T)\subseteq\{\lambda:\lambda_{r_m}=0\}.}          \tag{7}
\]

Equivalently, the row `V_m[r_m,*]` is not in the span of all other actual
boundary rows of `V_m`.  By the inverse-system formula of Note 1094 its
entries are explicit coefficients

\[
 [t^{B+m}]e_2^TG(t)X_{i,k}(t).                               \tag{8}
\]

Thus (7) is equivalent to the existence of one inverse-system probe
combination `y_m` satisfying

\[
 V_m[r_m,*]y_m=1,\qquad
 V_m[r,*]y_m=0\quad(r\ne r_m).                               \tag{9}

Equation (9), or any nonzero maximal cofactor selecting `r_m`, is an
equivalent unit-pivot/coloop formulation.  Note 1130 obtains it conditional
on all-order kernel nesting; finite-dimensional duality then converts the
conditional kernel-coordinate vanishing (7) into (9).

If (7) is too strong, the exact weaker pointed condition is obtained from
(2).  For the preceding `Pi_n` source-image columns `D_P`, choose a square
pivot minor `M=D_P[R_0,*]`.  Then prefix absorption is equivalent to

\[
 \det\begin{pmatrix}
 M&Z_m[R_0,r_m]\\
 D_P[r,*]&Z_m[r,r_m]
 \end{pmatrix}=0                                             \tag{10}
\]

for every remaining shell row `r`.  If (7) is proved, its zero last column
makes all borders (10) vanish automatically.

## 5. Verification

Run

```text
python tools/check-d2-shell-coordinate.py
```

The checker uses the actual residual kernels and verifies (3)--(4) at two
independent primes in the displayed shells.  It does not extrapolate (7)
or kernel nesting to arbitrary pages.
