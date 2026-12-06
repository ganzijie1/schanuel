# The constant normalized endpoint root has zero wall image, but its torsion multiples need not

Correction: the original version promoted vanishing of the constant root
to vanishing of the full endpoint module.  That was false over the finite
coefficient ring.  The actual ambiguity is
`Ann(x)e_*`, and it contains `T^(B-1)f(w)e_*`.  Only the constant `f`
subclass was killed below.  Sections 4--5 now give the exact residual wall
image and the remaining pointed Schur condition.

> **Coefficient-ring warning.**  Equations (4)--(9) prove zero wall image
> for the scalar generator `e_*`.  The normalized endpoint homology in
> Note 1126 is the cyclic coefficient module `A e_*`, and the finite-window
> residue may a priori be `T^(B-1) f(w)e_*`.  Multiplication by a nonconstant
> `f(w)` can create wall deficits `d>=2`, so the scalar calculation does not
> yet annihilate the whole cyclic leakage module.  The conclusion in
> Sections 4--5 is valid only after proving that the actual homotopy residue
> coefficient is constant (or that every positive-`w` coefficient is
> separately absorbed).  That coefficient-ring statement is presently
> open.

## 1. From the pure-`a` axis to one root

Note 1123 froze the last source fibre `u=B-1`; after quotienting only by
the `R/H` cap channels its endpoint cokernel was

\[
 T^{B-1}\operatorname {span}\{z^a:a\ge0\}.                  \tag{1}
\]

For the full adjacent-cap complex the `S` channel must now be restored.
Since `S` is multiplication by `Tz`, every target with `a>=1` has the
honest preimage

\[
 (B-2,a-1,0,0)\stackrel S\longmapsto(B-1,a,0,0).             \tag{2}
\]

The cap drops by one and `B-2` is still inside the source window.  Hence
the full endpoint cokernel has the single possible normalized root

\[
 \boxed{e_*=e_{(B-1,0,0,0)}.}                                \tag{3}
\]

This is an exact source-fan statement, not a finite-page pattern.

## 2. Actual evaluation of the root

For the constant endpoint type `(a,r,v)=(0,0,0)`, the coefficient formula
is

\[
 \boxed{[t^kw^d]g_{0,0,0}=\delta_{k,0}\delta_{d,0}.}          \tag{4}
\]

At Stirling level `m`, the actual unnormalized entry in wall row `(q,d)`
and source node `u=B-1` is therefore

\[
 A_m(q,d;e_*)
 =\sum_{0\le h\le m}b_h(B-1)
   \delta_{q-(B-1)-h,0}\delta_{d,0}.                         \tag{5}
\]

Every old or current wall row in the actual matrix has `d>=2`.  Thus

\[
 \boxed{A_m[:,e_*]=0\quad\hbox{on the complete boundary block}.} \tag{6}
\]

No support estimate or asymptotic cancellation is used: the Kronecker
factor `delta_(d,0)` kills the column entry by entry.

## 3. Source normalization cannot revive it

The source normalization matrix has

\[
 (Q_m)_{u+h,u}=b_h(u),\qquad h\ge0,                            \tag{7}
\]

so `Q_m` and `Q_m^{-1}` are lower unitriangular in increasing source node.
The last column has no index below it and hence

\[
 \boxed{Q_m^{-1}e_{B-1}=e_{B-1}.}                             \tag{8}
\]

Combining (6)--(8), the exact normalized boundary evaluation satisfies

\[
 \boxed{\widehat C_m e_*=A_mQ_m^{-1}e_*=0}                    \tag{9}
\]

for every page and every level.

## 4. The coefficient-ring correction

On the truncated Newton source ring, multiplication by
`x=tw=T w(t/T)` has the same `T`-annihilator as multiplication by `T w`.
In particular

\[
 T^{B-1}f(w)e_*\in\operatorname {Ann}(x)e_*                 \tag{10}
\]

for every retained polynomial or series `f(w)`.  Formula (4) applies only
to `f=1`.  For

\[
 f(w)=\sum_df_dw^d,
\]

there is no further formula forcing the `f_d` from the cap differential
alone.  More precisely, let `F(T,w)` be a normalized preimage produced by
the unit section before truncation.  Projection to the terminal
annihilator is

\[
 \boxed{
 \pi_{\rm top}F
 =T^{B-1}[T^{B-1}]F
 =T^{B-1}f(w).}                                               \tag{10a}
\]

Replacing `F` by `F+T^(B-1)g(w)` leaves `xF` unchanged for arbitrary
`g(w)`.  Thus the truncated cap equation determines no coefficient of
`f(w)`; in particular it does not determine that `f` is constant.  A
canonical division convention may set (10a) to zero, but that convention
does not identify the canonical lift with the representative supplied by
the actual cascade/inverse-system diagram.

the exact level-`m` normalized wall image is

\[
 \boxed{
 \widehat C_m(T^{B-1}f(w)e_*)
 =\sum_d f_d\sum_{h=1}^{m}b_h(B-1)e_{(B-1+h,d)}.}            \tag{11}
\]

Indeed multiplication by `w^d` replaces `delta_(d,0)` in (5) by the
coordinate `delta_(d,d')`, and the last source column is still fixed by
`Q_m^{-1}`.  Therefore the page jump is the single horizontal wall layer

\[
 \boxed{
 (\widehat C_{m+1}-\widehat C_m)
 (T^{B-1}f(w)e_*)
 =b_{m+1}(B-1)\sum_{d\ge2}f_d e_{(B+m,d)}.}                  \tag{12}
\]

The terms `d=0,1` are absent because actual wall rows start at `d=2`.
Thus the constant subclass in (9), and also a possible linear `w` term,
vanish.  The first possible nonzero residual is

\[
 \boxed{T^{B-1}w^2e_*},                                     \tag{13}
\]

whose jump is

\[
 b_{m+1}(B-1)e_{(B+m,2)}.                                  \tag{14}
\]

Here

\[
 b_{m+1}(B-1)
 ={(B-1)!S(B+m,B-1)\over(B+m)!}>0,                          \tag{15}
\]

and for the first jump `m=0` it is `(B-1)/2`.  Hence no
coefficient-ring argument forces the residual `f(w)` to be constant.

## 5. Exact shell-column condition and the space direction

The vectors `e_(B+m,d)` in (11)--(14) are boundary-coordinate columns.
They are **not** source-probe row vectors, so Note 1118's operator `rho_A`
cannot be applied to them.  In the row-quotient picture the corresponding
well-typed object would be `rho_A(E_(m+1)[(B+m,d),*])`.  The root leakage,
however, is most directly expressed in the dual relation-shell picture.

Let `Z_m` be a matrix whose rows represent `K_m/K_(m+1)` in boundary
coordinates, and let `D_m` be the actual relative page-jump source-image
matrix.  Pairing (12) with the shell gives

\[
 \boxed{
 T^{B-1}w^de_*
 \longmapsto b_{m+1}(B-1)Z_m[:,(B+m,d)].}                    \tag{16}
\]

Let `P` be the already completed `Pi_n` source columns and write
`D_P=D_m[:,P]`.  The correctly typed pointed condition is

\[
 \boxed{
 Z_m[:,(B+m,d)]\in\operatorname {col}(D_P)
 \quad(d\ge2).}                                             \tag{17}
\]

The audit must start with `d=2`; (14) shows that this is the first possible
nonzero shell column.  Note 1130 proves, conditional on all-order residual
kernel nesting, that it is actually zero:

\[
 Z_m[:,(B+m,2)]=0.                                           \tag{17a}
\]

The required nesting is currently verified only in finite charts, so this
does not yet settle the first endpoint-root shell column unconditionally.
Even its conditional vanishing does not imply the cases `d>2` without the
additional
cross-layer successor/horizontal-saturation mechanism isolated in Note
1128.

The smallest exact determinant formulation is as follows.  Choose shell
rows `R_0` such that `M=D_P[R_0,*]` is a nonsingular square pivot minor.
For `v=Z_m[:,(B+m,2)]`, membership in the preceding prefix is equivalent
to the vanishing, for every remaining shell row `r`, of the bordered
scalar

\[
 \boxed{
 \det\begin{pmatrix}
 M&v[R_0]\\
 S_P[r,*]&v[r]
 \end{pmatrix}=0.}                                          \tag{18}
\]

This is a vanishing Schur-border condition, not the terminal nonvanishing
factorial determinant.  Passing instead to
`rho_A(E_(m+1)[(B+m,2),*])` requires invoking the perfect pairing between
the row quotient and `K_m/K_(m+1)`; writing `rho_A(e_(B+m,2))` skips that
map and is dimensionally false.  Neither the normalized cap cone nor
constant-root vanishing alone proves (17)--(18); Note 1130 supplies their
`d=2` instance only conditional on all-order kernel nesting.

## 6. Correct consequence for pointed leakage

The split cap complex gives the following exhaustive alternatives:

1. `r>=1`: contract through the `R` preimage;
2. `v>=1`: contract through the `H` preimage;
3. `r=v=0,a>=1`: contract through the `S` preimage (2);
4. `(a,r,v)=(0,0,0)`: the unique type root (3), with the residual
   coefficient module `Ann(x)` described by (10)--(12).

The first three contractions lower activation by two and preserve the
`d-q` slope as proved in Note 1123.  The fourth is cyclic and its first
possible image is (14).  Note 1130 shows that the `d=2` shell pairing would
vanish identically once residual-kernel nesting is proved in all orders.
Unconditionally, the `d=2` coloop and the analogues of (17)--(18) for
`d>2` remain open; the latter also require cross-layer saturation.  The
same-activation scalar/`2 x 2` terminal borders remain a separate
nonvanishing problem.

Run

```text
python tools/check-normalized-endpoint-root.py --maximum 8
```

The checker evaluates the constant subclass and audits the nonzero
coefficient (15).  The all-page formulas are (11)--(15); no conclusion
about (18) is inferred from the finite audit.
