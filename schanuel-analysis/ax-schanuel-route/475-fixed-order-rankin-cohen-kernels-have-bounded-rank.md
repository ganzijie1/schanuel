# Fixed-order Rankin--Cohen kernels have bounded matrix rank

## Status

`THEOREM` for the tensor-rank obstruction and the critical-order
factorization.  `BARRIER` for using a fixed-order two-tower bracket as the
missing nonseparable carrier.  The order-growing jet determinants remain a
well-defined target, but they are two separate one-tower problems.

## 1. The two-tower proposal

Let `D=q d/dq`, let `f_i` and `g_j` be modular (or quasimodular) forms of
weights `k_i` and `l_j`, and evaluate all forms at one fixed point `tau`.
For a fixed nonnegative integer `r`, put

\[
 B^{(r)}_{ij}=[f_i,g_j]_r(\tau),
\]

where, with an inessential choice of normalization,

\[
 [f,g]_r=
 \sum_{s=0}^r(-1)^s
 {k+r-1\choose r-s}{l+r-1\choose s}
 D^sf\,D^{r-s}g.                                      \tag{1.1}
\]

This construction is attractive arithmetically.  If integral raw forms are
`F_i=N_i f_i` and `G_j=M_j g_j`, then bilinearity gives

\[
 [F_i,G_j]_r=N_iM_j[f_i,g_j]_r.                         \tag{1.2}
\]

Thus the Bernoulli normalizations are honest row and column factors, unlike
the antidiagonal factor `N_{i+j}` in the theta Hankel matrix.

## 2. Exact rank obstruction

### THEOREM 2.1

For arbitrary towers and every specialization at which (1.1) is defined,

\[
 \boxed{\operatorname{rank}B^{(r)}\le r+1.}             \tag{2.1}
\]

Consequently every `n` by `n` Rankin--Cohen determinant vanishes identically
when `r<n-1`.

### Proof

Define

\[
 U_{is}=(-1)^s{k_i+r-1\choose r-s}D^sf_i(\tau),
 \qquad
 V_{js}={l_j+r-1\choose s}D^{r-s}g_j(\tau).
\]

Then (1.1) says exactly

\[
 B^{(r)}=UV^{\mathsf T},                                \tag{2.2}
\]

where both `U` and `V` have `r+1` columns.  This proves (2.1). `square`

The same argument applies to any bilinear differential operator of finite
tensor rank `rho`: its two-tower evaluation matrix has rank at most `rho`.
Polynomial dependence of the coefficients on the two weights does not help
unless it increases that tensor rank.

For `r=1`, (2.2) is simply the difference of two outer products.  Thus the
naive first Wronskian has rank at most two, independently of how rich either
spectral expansion is.

## 3. Critical order is exactly separable

Take `r=n-1`.  Now `U` and `V` are square, and hence

\[
 \boxed{\det B^{(n-1)}=\det U\,\det V.}                 \tag{3.1}
\]

More generally, for `r+1>=n`, Cauchy--Binet gives

\[
 \det B^{(r)}=
 \sum_{|S|=n}\det U_S\det V_S.                         \tag{3.2}
\]

Therefore the first possible full-rank bracket does not create a new mixed
determinant.  It is exactly the product of two one-tower jet Wronskians.
For higher order it is a sum of products of such minors.

Equation (3.1) also makes the local arithmetic ledger transparent.  Any two
Kummer gains must already occur separately in `det U` and `det V`; the
Rankin--Cohen contraction itself supplies no third relative Fitting factor.
Likewise, source saturation must be performed on each jet Pluecker line
before its finite divisor is counted.  This is the same accounting warning
as in Note 421, now at all derivative orders.

## 4. Jet-order cost

The rank theorem forces `r=Omega(n)`.  This has two unavoidable consequences.

First, the operator coefficients in (1.1) contain binomial coefficients of
logarithmic size `O(r log(K+r))`.  Across an `n` by `n` determinant this is an
`O(n r log(K+r))` comparison term, already `O(n^2 log n)` in the critical
regime `K,r asymp n`.

Second, ordinary analytic derivatives satisfy Cauchy estimates of the form

\[
 |D^sf(\tau)|\ \le\ C\,s!\,R^{-s}
\]

after changing to a local coordinate.  The complete critical jet flag has

\[
 \sum_{s=0}^{n-1}\log(s!)
   ={1\over2}n^2\log n+O(n^2).                         \tag{4.1}
\]

Divided-power or Hasse jets move this factorial from the archimedean estimate
to the integral comparison lattice; they do not erase it adelically.  Since
there are two factors in (3.1), the raw critical packet carries a full
`n^2 log n+O(n^2)` factorial scale before any tower-specific cancellation.

This is not by itself a no-go theorem: a special integral connection could
cancel the comparison factor.  It does show that such a cancellation must be
proved on the saturated jet lattices and cannot be inferred from row/column
factorability.

For a hypothetical constant-coefficient divided-jet packet there is a sharper
checkerboard accounting.  Write the normalized pole moments schematically as

\[
 f_i=\sum_\nu c_\nu\alpha_\nu^Kx_\nu^i.
\]

After dividing the `a`-th derivative by its rising factorial, its principal
symbol inserts a second node coordinate `y_nu^a`.  Cauchy--Binet then contains
the product

\[
 \det(x_\nu^i)\det(y_\nu^a).
\]

For the checkerboard density used in Notes 402--470, one divided-jet tower has

\[
 \log|\det \widehat U|
 \le-\left({3\over2}+{\kappa_f\over2}\right)n^2\log n
      +O(n^2),                                          \tag{4.2}
\]

and the two factors in (3.1) therefore give

\[
 \log|\det B^{(n-1)}|
 \le-\left(3+{\kappa_f+\kappa_g\over2}\right)n^2\log n
      +O(n^2).                                          \tag{4.3}
\]

Thus a divided packet whose derivative channels do not contain additional
polynomials in the row weight would reach the desired complex coefficient.
This qualification is essential: the standard Rankin--Cohen matrix contains
binomial polynomials in `k_i` and `l_j`.  They create confluent columns and
allow one spectral point to be reused.  Note 477 proves that the standard
single-order packet does **not** satisfy (4.2)--(4.3); at order `n-1` one
spectral point can already support all `n` polynomial channels.  Equations
(4.2)--(4.3) are therefore a target for a covariant constant-coefficient
packet, not an estimate for the ordinary Rankin--Cohen bracket.

Ordinary
derivatives multiply the `a`-th jet column by a rising factorial of principal
scale `n^a`.  Since

\[
 \sum_{a=0}^{n-1}a={n(n-1)\over2},
\]

the two towers return exactly

\[
 +n^2\log n+O(n^2).                                    \tag{4.4}
\]

Even for the hypothetical constant-coefficient packet, dividing the jets
restores the missing coefficient one at infinity but introduces the same
`n^2 log n+O(n^2)` finite comparison denominator.  On the factorized
determinant line this is product-formula neutral unless a new torsion
differential survives source saturation.  For the standard bracket the
weight-polynomial confluence is a prior and stronger loss.

## 5. External carrier versus collision jet

There are two different degree ledgers and they must not be mixed.

If (3.1) is attached as an independent reservoir, its degree can be excluded
from the ordered-word Ax count as in Note 459.  But then it is an external
product of two determinant lines, so the divided-jet recovery in (4.3) is
adelically neutral and does not see the selected logarithmic collision.

If instead `D^a` acts on the same selected collision packet, differentiation
lowers its vanishing order by `a`.  Maintaining the collision depth through
`r` derivatives raises the weighted degree from `D` to at least `D+gamma r`.
With

\[
 N_D={D^3\over6}+O(D^2),\qquad
 E_D={D^4\over48}+O(D^3),
\]

the original difference is

\[
 {DN_D\over4}-2E_D={D^3\over12}+O(D^2),
\]

whereas the collision-coupled bracket changes it to

\[
 {(D+\gamma r)N_D\over4}-2E_D
 ={D^3\over12}+{\gamma rD^3\over24}+O(D^3).             \tag{5.1}
\]

Full rank has `r>=n-1` and `n asymp D`, so (5.1) has a positive quartic skew
term.  A cubic-logarithmic Smith secondary cannot pay it.  This gives an
exact dichotomy: external jets are Ax-neutral but determinant-line neutral;
collision-coupled jets are potentially relative but have fatal degree growth.

## 6. Infinite-rank kernels do not yet evade the dichotomy

Heat kernels and translations have analytic infinite-rank expansions, but a
finite arithmetic truncation restores factorial denominators or growing
polarization degree.  Cauchy and prime-form kernels restore a quadratic
diagonal pole divisor.  On a proper product, a section of a fixed external
algebraic line bundle lies in a finite-dimensional tensor product of section
spaces and therefore has bounded separation rank.

An infinite-rank kernel must consequently use unbounded degree, an unbounded
diagonal pole, or analytic completion.  These respectively restore the Ax
degree cost, the denominator cost, or destroy the number-field Fitting
lattice.  Moreover none selects the branch `log y-x=0` unless its translation
or diagonal parameter is set equal to that multivalued analytic residual.

## 7. Consequence for the main route

### BARRIER 7.1

A fixed-order Rankin--Cohen or Wronskian kernel cannot replace the normalized
theta Hankel carrier: its determinant vanishes in growing size.  The minimal
order-growing replacement factorizes into two one-tower jet determinants and
therefore has no genuinely new mixed higher differential.

The useful residue of the proposal is narrower:

1. row/column Bernoulli normalization is legal;
2. a successful construction must have differential tensor rank at least
   `n`, or an intrinsically infinite-rank kernel;
3. for an order-`n` jet construction one must prove, separately on each
   tower, a primitive Wronskian estimate whose double finite gain exceeds the
   two archimedean and integral jet costs;
4. a heat, translation, or prime-form kernel is relevant only if its
   infinite-rank coupling survives the integral Gauss--Manin lattice and does
   not triangularize as in Note 474.

Thus the next quantitative test is not the first Rankin--Cohen bracket.  It is
the saturated determinant of the complete `0,...,n-1` theta/Eisenstein jet
packet at the special endpoint, with its exact finite Kummer volume and exact
archimedean factorial constant computed on the same determinant line.
