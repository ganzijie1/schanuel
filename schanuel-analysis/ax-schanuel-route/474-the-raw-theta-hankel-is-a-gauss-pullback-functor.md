# The raw theta Hankel is a Gauss-pullback functor

## Status

`THEOREM` for the local universal rectangular bundle map, its special
fiber, Fitting degree, and the triangularity of complete jet
prolongation.  `BARRIER` for functorially inserting Bernoulli
antidiagonal normalization or the selected logarithmic sheet.

## 1. Universal cofactor-Hankel map

On a defect-one circuit chart, let

\[
 \mathcal C=\kappa_W^*\mathcal O_{\mathbb P^{n-1}}(-1)
 \subset\mathcal O_U^n,
 \qquad \mathcal L=\mathcal C^\vee.
\]

Choose two nonvanishing cofactor coordinates `C_a,C_b`, which are local
sections of `L`, and set `lambda=C_a/C_b`.  The integral theta polynomial
`G_tilde_k(X,Y)` is homogeneous of degree `k/2`.

For even `K`, put `d_0=K/2`, `k_r=K+6r`, and define

\[
 \mathcal E_m=\bigoplus_{j=0}^{m-1}\mathcal L^{-3j},
 \qquad
 \mathcal F_n=\bigoplus_{i=0}^{n-1}
                 \mathcal L^{d_0+3i}.
\]

There is an intrinsic local bundle map

\[
 A^{\rm raw}_{n,m}(\kappa):\mathcal E_m\longrightarrow\mathcal F_n,
\]

with entries

\[
 A_{ij}=\widetilde G_{K+6(i+j)}(C_a,C_b).
\]

Indeed,

\[
 \operatorname{Hom}(\mathcal L^{-3j},
                     \mathcal L^{d_0+3i})
 =\mathcal L^{d_0+3(i+j)},
\]

which is exactly the theta degree.  Thus the Hankel structure is the
pullback of the moving cofactor line, rather than an external fixed
carrier.

If the special circuit has cofactor value `[C_a:C_b]=[-1:2]`, the chart
`C_b=1` gives `lambda=-1/2` and the fiber is precisely the raw theta
Hankel matrix studied in Notes 402--470.

## 2. Fitting and degree control

For a selected column set `J` of size `n`, the corresponding maximal
minor is a section of degree

\[
 nd_0+\frac{3n(n-1)}2+3\sum_{j\in J}j.
\]

For `m=n+O(n)` this is `O(nK+n^2)`.  The maximal minors generate

\[
 \operatorname{Fitt}_0(\operatorname{coker}A^{\rm raw}_{n,m}),
\]

so both rectangular local-minor selection and the degeneracy divisor
have an algebraic realization on a general circuit chart.

This proves a genuine special-to-universal interface at the raw level.
It does not by itself prove that some maximal minor is nonzero at every
order: that is the remaining all-order algebraic nondegeneracy of the
theta moment family.

## 3. Antidiagonal normalization is not a bundle rescaling

The desired primitive special matrix divides the `r`-th moment by
`N_r`.  Such an antidiagonal rescaling could arise from source and target
lattice factors only if

\[
 N_{i+j}=R_iC_j.
\]

Comparing adjacent two-by-two switches gives the necessary and sufficient
condition

\[
 N_rN_{r+2}=N_{r+1}^2
\]

for every `r`; equivalently, `N_r` must be geometric.  Bernoulli
primitive contents are not geometric.  Hence the normalized Hankel is
not an integral base change of the universal raw map.

One may introduce a separate antidiagonal moment lattice, but then its
comparison with the Gauss-pullback lattice carries exactly the irregular
Fitting loss isolated in Notes 441 and 469.

## 4. Complete jets are automatically triangular

For the principal-parts prolongation of order `D`,

\[
 \operatorname{gr}_rP^D(\mathcal E)
 =\operatorname{Sym}^r\Omega_U\otimes\mathcal E,
\]

and

\[
 \operatorname{gr}_rP^D(A)=\operatorname{id}\otimes A.
\]

For a square map,

\[
 \det P^D(A)=\det(A)^{R_D},
 \qquad
 R_D={d+D\choose d}.
\]

The derivatives of the cofactor map, including its second fundamental
form, occur only in strictly off-diagonal blocks.  They do not change the
determinant or the leading Fitting divisor.  In the rectangular case,
the complete prolongation of any selected minor already contains
`Delta_J^{R_D}` as a maximal minor, so jets cannot force a new common
Smith factor beyond the raw Fitting ideal.

This generalizes the Cartier restoration in Notes 443 and 447: a complete
jet functor restores every diagonal pivot and triangularizes the desired
nonseparable coupling.

## 5. Selected-sheet obstruction

The residual functions

\[
 h_i=\log y_i-x_i
\]

exist only on a chosen analytic logarithmic sheet and change under
`2 pi i` monodromy.  The algebraic circuit chart sees their differentials
`dh_i`, the cofactor line, and the second fundamental form, but not the
actual high-order small values `h_i(p)=0`.

Putting `h_i` into a formal analytic complex loses the number-field
integral Fitting lattice.  Keeping only `dh_i` and the cofactor geometry
loses the selected-sheet collision.  This is the exact functorial form of
the specialization obstruction from Note 408.

There is also no canonical global choice of the coordinate pair
`(C_a,C_b)`: transition maps between cofactor charts are general projective
transformations, whereas the level-four theta lattice has no compatible
full `PGL` descent.  A finite chart cover controls rank and degree but not
a globally canonical integral theta lattice.

`NEW UNIVERSAL TARGET.`  The raw theta family now has a universal
Gauss-pullback Fitting realization.  What remains must be a selective,
integral filtered subquotient, not the complete jet functor, with all of
the following properties:

1. the theta heat/Gauss--Manin connection preserves its lattice;
2. the second fundamental form induces a genuine nonzero higher
   differential rather than an upper-triangular correction;
3. its special fiber carries the primitive antidiagonal moment lattice;
4. it retains enough selected-sheet collision to feed the Ax--Schanuel
   multiplicity argument.

Ordinary principal parts, Rees powers, complete Hasse jets, and a separate
carrier do not meet these four conditions.

