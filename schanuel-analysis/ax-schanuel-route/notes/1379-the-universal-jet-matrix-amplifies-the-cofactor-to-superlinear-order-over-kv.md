# A presentation-dependent jet matrix has a superlinear kernel over K(V)

## 1. Freeze the base point before differentiating

Let `K` be a number field of definition of the smooth minimal locus `V`.
On an ambient `K`-open set `U`, choose a regular sequence of local equations

\[
                         f_0,\ldots,f_n                \tag{1.1}
\]

whose differentials are independent along the clean part of `V intersect
U`.  Use two copies of the variables: `q` is a parameter in `V`, while `x`
is the ambient variable.  Coefficients depending on `q` must be held fixed
while the logarithmic derivations `D_1,...,D_n` act only in `x`.

For integers `D,T>=1`, index columns by multi-indices
`beta in N^(n+1)` with `|beta|<=D`, and rows by
`alpha in N^n` with `|alpha|<T`.  For this chosen presentation define the
jet matrix

\[
 M_{D,T}=\left.
 \bigl(D^\alpha f^\beta\bigr)_{\alpha,\beta}
 \right|_V.                                             \tag{1.2}
\]

Its entries are regular on a nonempty `K`-open subset of `V`, hence belong
to `K(V)`.  Equivalently, pull a coefficient vector back from the `q` factor
of `V times U`, and apply the differential operators only on the `x`
factor.  This defines the stated `K(V)`-linear matrix and avoids the
erroneous operation of differentiating coefficient functions along the
leaf.

The adjective "universal" would be too strong here.  If the equations are
changed by `f'=B(x)f`, higher derivatives also hit the variable matrix
`B(x)`.  Constant-coefficient polynomials in the old `f_i` are then not
canonically the same finite-dimensional space as constant-coefficient
polynomials in the new `f'_i`.  Constant changes of equations give the
expected symmetric-power column transformation, and the first-order
cofactor line is intrinsic, but no presentation-independent identification
of the higher matrices has been constructed.

## 2. Exact dimension amplification

The column and row counts are

\[
 N_D={D+n+1\choose n+1},\qquad
 R_T={T+n-1\choose n}.                                  \tag{2.1}
\]

Therefore

\[
 N_D>R_T
 \quad\Longrightarrow\quad
 \dim_{K(V)}\ker M_{D,T}\ge N_D-R_T>0.                 \tag{2.2}
\]

For a nonzero kernel vector `a=(a_beta)`, choose a nonempty open subset on
which its entries are regular and not all zero, and define the two-variable
rational family

\[
 H(q,x)=\sum_{|\beta|\le D}a_\beta(q)f(x)^\beta.        \tag{2.3}
\]

For `q` in that open subset, holding `q` fixed, (1.2) gives

\[
 \operatorname {ord}_{x=q,;x\in\Gamma_q}H(q,x)\ge T. \tag{2.4}
\]

The functions `f_0,...,f_n`, viewed as rational functions on the ambient
group, are algebraically independent because their differentials are
independent at a point.  Consequently, at a parameter `q` where the
specialized coefficient vector is defined and nonzero, it gives a nonzero
ambient rational function.  Zariski density of the translated exponential
graph then ensures that its restriction is not identically zero, so the
order in (2.4) is finite.

For the minimal-counterexample application, `V` is the irreducible
`K`-Zariski closure of the selected point `p`.  Hence `p` is `K`-generic in
`V`: every nonzero element of `K[V]` is nonzero at `p`, and every nonempty
`K`-open subset contains `p`.  After clearing denominators over `K`, the
kernel vector is therefore defined and nonzero at this particular `p`.
The specialization problem below is not a pole problem; it is that the
values of its nonconstant coefficient functions at `p` are generally
transcendental.

## 3. The cofactor is the first member

For `D=1,T=2`,

\[
 N_1=n+2,qquad R_2=n+1.                                \tag{3.1}
\]

The row `alpha=0` is `[1,0,...,0]`, so it forces the constant coefficient to
vanish.  The remaining block is the `n by (n+1)` logarithmic Jacobian
`(D_j f_i)`.  On the clean rank-`n` locus its one-dimensional **right**
kernel is the kernel of the dual normal map
`N_q^vee -> D_q^vee`, hence is exactly the cofactor line `Q_q^vee`.  Thus
the presentation-level construction recovers
the intrinsic cofactor in its first case.  This does not make the higher
kernel spaces canonical extensions of that line.

## 4. Superlinear order

As `D,T` tend to infinity,

\[
 N_D\sim{D^{n+1}\over(n+1)!},\qquad
 R_T\sim{T^n\over n!}.                                 \tag{4.1}
\]

Taking the largest `T=T_D` with `R_T<N_D` gives

\[
 T_D\sim {D^{1+1/n}\over(n+1)^{1/n}}.                 \tag{4.2}
\]

This is a superlinear dimension surplus which powers of a single excess
generator could not provide in Note 1378.  It is valid for the chosen local
presentation over the generic coefficient field `K(V)` in every degree,
without relying on the transient special-amplitude kernels of Notes
1369--1374.  Calling it an intrinsic Hermite surplus requires the missing
change-of-presentation theorem described above.

## 5. The remaining arithmetic descent problem

Equation (2.2) does **not** give a vector in `K^N`.  It gives a kernel
subspace over `K(V)`; after choosing pivots, Gaussian elimination gives a
rational basis, and its Grassmannian point has Pluecker coordinates in
`K(V)`.  At an arbitrary closed or prescribed point a chosen basis could
have a pole or specialize to zero.  At the selected `K`-generic point `p`
of the minimal locus, clearing `K`-denominators removes that issue, but the
coefficients `a_beta(p)` are still generally transcendental.  Thus (2.3)
is a `K`-rational family on `V times U`, but its fibre at the selected
exponential point is not thereby a number-field auxiliary polynomial.

This identifies the arithmetic bridge precisely:

> construct a primitive, height-controlled vector over `K` (or an
> arithmetic section of a suitable kernel lattice) whose auxiliary
> polynomial retains the required exact or quantitatively controlled
> vanishing at `p`, and compare it archimedeanly with the generic kernel.

This is not literal scalar descent of one Pluecker coordinate: a Pluecker
coordinate is already a rational function, whereas the desired object is a
constant arithmetic vector or lattice section.  In general a nonzero
constant vector need not lie in the generic kernel at all.

Notes 1371 and 1373 show why ordinary trace, norm, resultants, or closed
specialization do not automatically solve this replacement problem.
Nevertheless, after fixing a local presentation, (1.2) supplies an exact
interpolation matrix to which a new regulator, determinant method, or
arithmetic slope argument could be applied.

## 6. Verification

`tools/check-universal-jet-dimension-amplification.py` verifies the exact
binomial counts, the `D=1,T=2` cofactor surplus, and the growth of the
largest admissible `T_D`.  It reports the normalized ratio in (4.2) for
several arities and degrees.  The rank conclusion (2.2) is pure linear
algebra and does not assume generic maximal rank.  The checker does not
verify algebraic independence, leaf density, presentation independence,
specialization at `p`, or arithmetic descent.
