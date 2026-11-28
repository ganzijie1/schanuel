# Philippon--Masser--Wuestholz--Nesterenko audit for cross-object Wronskians

Date: 2026-11-28

## 0. Verdict

Classical multiplicity estimates do apply to a cross-object Wronskian only
after it is represented as one scalar polynomial on the exponential
trajectory in `G_a x G_m`.  At that point they charge its ordinary degree,
multidegree Hilbert function, or the equivalent trajectory-polynomial
dimension.  None gives the required effective complexity `D_eff=o(M)`.

More strongly, if the Wronskian is nonzero and has contact order `M_W`, its
actual bidegrees `(A_eff,B_eff)` satisfy the exact inequality

\[
             (A_{\rm eff}+1)(B_{\rm eff}+1)\geq M_W+1. \tag{0.1}
\]

Thus no theorem, classical or new, can assign this scalar polynomial a
faithful coefficient-space dimension `o(M_W)`.  Philippon's refined
multihomogeneous estimate charges `O((A_eff+1)(B_eff+1))`; Wuestholz's ordinary
projective form charges `O(D^2)`; Nesterenko's differential multiplicity
framework also charges the polynomial degree variables and cannot beat the
sharp confluent-Vandermonde inequality (0.1).

Keeping the `L` objects in `(G_a x G_m)^L` does not help when they have the
same exponential parameter.  Their analytic image lies in the algebraic
diagonal subgroup `H_Delta isomorphic to G_a x G_m`.  Wuestholz's density
exponent in the full product is then zero.  Restriction to `H_Delta` adds
all separate bidegrees and returns the scalar charge.

```text
PHILIPPON_MULTIHOMOGENEOUS_APPLICABLE:              YES_AFTER_SCALARIZATION
MASSER_WUESTHOLZ_PRODUCT_APPLICABLE:                 DEGENERATES_ON_DIAGONAL
NESTERENKO_DIFFERENTIAL_APPLICABLE:                  YES_AFTER_SCALARIZATION
BEST_CLASSICAL_EFFECTIVE_DIMENSION:                  O((A_eff+1)(B_eff+1))
EXACT_LOWER_BOUND_ON_EFFECTIVE_DIMENSION:            >= M_W+1
D_EFF_o_M_W:                                         IMPOSSIBLE
SCHANUEL_PROVED:                                     FALSE
```

## 1. Literal variables and differential direction

For `1<=j<=L`, let

\[
 F_j(X,Y)=\sum_{0\leq a\leq A_j\atop0\leq b\leq B_j}
                    c_{j,a,b}X^aY^b,
 \qquad f_j(z)=F_j(z,e^z).                           \tag{1.1}
\]

The group is

\[
 G=\mathbf G_a\times\mathbf G_m,
 \qquad \Phi(z)=(z,e^z),                             \tag{1.2}
\]

and the invariant tangent direction of the exponential graph is

\[
                         \delta=\partial_X+Y\partial_Y. \tag{1.3}
\]

Indeed `d/dz F(z,e^z)=(delta F)(z,e^z)`.  Define

\[
 W(z)=\det\bigl(f_j^{(i-1)}(z)\bigr)_{1\leq i,j\leq L}
      =R(z,e^z),                                     \tag{1.4}
\]

where

\[
 R(X,Y)=\det\bigl(\delta^{i-1}F_j(X,Y)\bigr)_{i,j}. \tag{1.5}
\]

Since `delta` does not increase either separate degree,

\[
 \deg_XR\leq A_\Sigma:=\sum_jA_j,
 \qquad
 \deg_YR\leq B_\Sigma:=\sum_jB_j.                  \tag{1.6}
\]

Write `(A_eff,B_eff)` for the actual degrees after determinant
cancellation.  If `ord_0 f_j>=N_j`, then

\[
 M_W:=\operatorname {ord}_0W
 \geq\sum_jN_j-\binom L2.                            \tag{1.7}
\]

If `W=0`, the objects were linearly dependent and the determinant route
has already failed.  All subsequent statements assume `W` is nonzero.

## 2. Exact trajectory dimension

The functions

\[
                         z^ae^{bz},qquad
 0\leq a\leq A,\ 0\leq b\leq B                     \tag{2.1}
\]

have a nonsingular initial Taylor matrix of size `(A+1)(B+1)`.  After row
`h` is multiplied by `h!`, this is the confluent Vandermonde matrix

\[
                         (h)_a b^{h-a}.              \tag{2.2}
\]

Consequently every nonzero polynomial `Q` of bidegree at most `(A,B)`
satisfies

\[
 \operatorname {ord}_0Q(z,e^z)
                   \leq(A+1)(B+1)-1.                \tag{2.3}
\]

Applying (2.3) to `R` proves (0.1).  This is sharp and has no unspecified
constant.  It also handles determinant cancellations automatically by
using the actual degrees.

Thus a proposed determinant-native zero estimate can have
`D_eff=o(M_W)` only by assigning a complexity that is not the faithful
dimension of the scalarized Wronskian.  Classical multiplicity theorems do
not make that reassignment.

## 3. Philippon's multihomogeneous charge

Compactify `G` in `P^1 x P^1`.  For bidegree `(A,B)`, the leading
multihomogeneous Hilbert--Samuel forms are

\[
 \begin{array}{c|c}
 V&H(V;A,B)\\ \hline
 G&2AB\\
 \mathbf G_a\times\{1\}&A\\
 \{0\}\times\mathbf G_m&B\\
 \{e\}&1.
 \end{array}                                         \tag{3.1}
\]

Philippon's Theorem 2.1 uses an analytic subgroup `mathcal A`, a finite
sumset `Sigma(n)`, exact order at least `nT+1`, and an obstruction subgroup
`G'`.  Its multiplicity factor is

\[
 \binom{T+s}{s},\qquad
 s=\operatorname {codim}_{\mathcal A}
                     (\mathcal A\cap G').            \tag{3.2}
\]

Here `dim G=2`, `dim mathcal A=1`, and for every proper connected subgroup
meeting the exponential graph locally only at the identity, `s=1`.
Hence the factor is `T+1`, not a determinant-rank quantity.

The connected algebraic subgroups of `G_a x G_m` are

\[
 G,\quad \mathbf G_a\times\{1\},\quad
 \{0\}\times\mathbf G_m,\quad\{e\}.                \tag{3.3}
\]

There are no nontrivial cross homomorphisms between `G_a` and `G_m` in
characteristic zero.  The trivial subgroup is always an allowed
obstruction at a zero.  Combining it with (3.1)--(3.2) gives the weakest,
and therefore unavoidable, alternative.  With
`bar A=max(1,A)` and `bar B=max(1,B)`, it is

\[
                         T+1\ll \bar A\bar B.         \tag{3.4}
\]

The positive-dimensional alternatives can give `T<<A` or `T<<B`, but the
theorem does not force them in place of the point alternative.  With `K`
distinct cosets, the left side acquires their number and gives
`K(T+1)<<bar A bar B`; total multiplicity is still charged against the same Hilbert
volume.

For the Wronskian, Philippon therefore sees

\[
                  D_{\rm eff}^{\rm Phi}
                  \asymp \max(1,A_{\rm eff})\max(1,B_{\rm eff})
                  \geq \frac{M_W+1}{4}.              \tag{3.5}
\]

Indeed, `(A_eff+1)(B_eff+1)>=M_W+1` by (0.1), while each factor
`A_eff+1` is at most `2 max(1,A_eff)`, and similarly for `B_eff`.

It supplies no `o(M_W)` dimension.

## 4. Masser--Wuestholz and the product embedding

To retain separate objects, one may introduce

\[
 G_L=(\mathbf G_a\times\mathbf G_m)^L,
\]

with block coordinates `(X_j,Y_j)` and analytic subgroup

\[
 \Phi_L(z)=((z,e^z),\ldots,(z,e^z)).                 \tag{4.1}
\]

The determinant before diagonal restriction is separately of bidegree at
most `(A_j,B_j)` in block `j`.  However, the Zariski closure of (4.1) is

\[
 H_\Delta=\{X_1=\cdots=X_L,\ Y_1=\cdots=Y_L\}
                  \simeq\mathbf G_a\times\mathbf G_m. \tag{4.2}
\]

Wuestholz's exponent `sigma(A;G)` is positive exactly when the analytic
subgroup is Zariski dense.  In `G_L`, (4.2) makes it zero, so the full
product theorem gives no useful dense-trajectory multiplicity bound.

Restricting first to the correct closure `H_Delta` pulls the multidegrees
back to

\[
                         (A_\Sigma,B_\Sigma).         \tag{4.3}
\]

The Hilbert charge is then `2 A_Sigma B_Sigma`, exactly the scalarized
charge.  In an ordinary projective embedding, Wuestholz's Main Theorem has
ambient dimension `n=2` and yields the corresponding `O(D^2)` cost.  This
is no smaller than the refined bidegree cost in the balanced regime and is
worse for anisotropic rectangles.

Thus the product embedding offers only two choices:

1. remain in `G_L`, where the diagonal algebraic subgroup is an exception
   and the density exponent vanishes;
2. restrict to `H_Delta`, where all bidegrees add and the ordinary scalar
   Hilbert charge returns.

Neither choice preserves an `O(L^2)` exterior-only complexity.

## 5. Nesterenko's differential multiplicity charge

For the trajectory `(z,e^z)`, the differential system is

\[
                         X'=1,\qquad Y'=Y.            \tag{5.1}
\]

Nesterenko's 1977 multiplicity machinery treats a polynomial in the
independent variable and solutions of a linear differential system, with
separate degree parameters.  It is applicable to `R(z,e^z)` after
scalarization.  It does not take the Wronskian rank as the polynomial
degree, and it does not preserve the original `L` coefficient spaces as an
exterior object.

In this special system the exact confluent-Vandermonde estimate (2.3) is
stronger than what is needed for the audit.  Any general Nesterenko bound
must be compatible with this sharp family, whose multiplicity grows as
the product of the two degree variables.  It therefore cannot yield
`D_eff=o(M_W)` for a nonzero `R` having order `M_W`.

Nesterenko's algebraic-independence criteria downstream are not zero-cost
multiplicity estimates: they consume auxiliary polynomials after their
degree, height, and nonvanishing properties have already been established.
They cannot replace (2.3) by a rank-only Wronskian charge.

## 6. Parameter exponents

Write, for a scale `t` tending to infinity,

\[
 L=t^\ell,\quad A_j\asymp t^a,\quad B_j\asymp t^b,
 \quad Q_j\asymp t^{a+b},\quad
 N_j\asymp t^{a+b-c},\quad c>0.                     \tag{6.1}
\]

Then, provided the Wronskian derivative tax is lower order,

\[
 M_W\asymp t^{\ell+a+b-c},\qquad
 \binom L2=t^{2\ell+o(1)},
 \quad \ell<a+b-c.                                  \tag{6.2}
\]

The declared diagonal Hilbert charge is

\[
 A_\Sigma B_\Sigma\asymp t^{2\ell+a+b},qquad
 {A_\Sigma B_\Sigma\over M_W}\asymp t^{\ell+c}.   \tag{6.3}
\]

It is supermacroscopic.  Determinant cancellation may reduce the actual
degrees, but (0.1) still forces

\[
 (A_{\rm eff}+1)(B_{\rm eff}+1)
                  \geq t^{\ell+a+b-c+o(1)}\asymp M_W. \tag{6.4}
\]

Thus even perfect degree cancellation can reduce the charge only down to
order `M_W`, never to `o(M_W)`.

For the explicit window in the cross-object report,

\[
 L=t,\quad A_j=B_j=t^2,\quad Q_j=t^4,\quad N_j=t^3,
\]

so

\[
 M_W=t^4-O(t^2),\qquad
 A_\Sigma B_\Sigma=t^6.                              \tag{6.5}
\]

The classical declared charge misses by `t^2`; the exact effective charge
still cannot fall below `t^4-O(t^2)`.

## 7. Consequence for the missing theorem

The requested estimate

\[
 \operatorname {ord}_0W
 \leq A D_{\rm eff}+B h(W)+o(M_W),qquad
                         D_{\rm eff}=o(M_W),          \tag{7.1}
\]

cannot be obtained from Philippon, Masser--Wuestholz, Wuestholz, or
Nesterenko by embedding the Wronskian into a commutative algebraic group.
Once `D_eff` faithfully measures the restricted scalar section, (0.1)
contradicts the required asymptotic.

A future route would have to avoid treating `W` as one scalar section and
derive an arithmetic contradiction directly in an exterior determinant
line.  Such a theorem cannot be a conventional complex multiplicity bound:
the scalar Wronskian itself genuinely has order `M_W`.

## 8. Primary sources

1. P. Philippon, *Lemmes de zeros dans les groupes algebriques
   commutatifs*, Theorem 2.1:
   <https://www.numdam.org/item/10.24033/bsmf.2060.pdf>.
2. G. Wuestholz, *Multiplicity Estimates on Group Varieties*, Main Theorem
   and Main Theorem*:
   <https://archive.mpim-bonn.mpg.de/id/eprint/1364/1/preprint_1984_13.pdf>;
   published version, Annals of Mathematics 129 (1989), 471--500:
   <https://annals.math.princeton.edu/1989/129-3/p02>.
3. Yu. V. Nesterenko, *Estimates for the orders of zeros of functions of a
   certain class and applications in the theory of transcendental numbers*:
   <https://www.mathnet.ru/eng/im1801>.

Philippon explicitly formulates the multidegree Hilbert--Samuel term and
the obstruction subgroup.  Wuestholz explicitly records that positivity
of the analytic-subgroup exponent is equivalent to Zariski density.
Nesterenko explicitly uses the degree in the independent variable and the
degree in the differential-system functions.

## 9. Reproduction

Run

```powershell
python computations/check_t4_h3_pmw_nesterenko_wronskian.py
```

The checker verifies exact confluent-Vandermonde nonsingularity, the
Wronskian degree bookkeeping, the subgroup Hilbert charges, and the
parameter exponents.  It uses only small exact matrices and integer
arithmetic.
