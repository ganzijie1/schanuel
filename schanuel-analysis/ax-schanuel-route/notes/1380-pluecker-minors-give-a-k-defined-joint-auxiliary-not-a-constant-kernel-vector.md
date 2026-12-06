# Pluecker minors give a K-defined joint auxiliary, not a constant kernel vector

## 1. Clearing denominators gives a genuine polynomial syzygy

Let `R=O_V(U)` be the coordinate ring of a nonempty affine open subset of
the minimal locus `V`, and clear the common denominators of the chosen
presentation-dependent jet matrix of Note 1379:

\[
                         M\in\operatorname {Mat}_{m\times N}(R). \tag{1}
\]

Assume first that `M` has generic rank `m` and `N=m+1`.  The signed maximal
minors

\[
 a_j=(-1)^j\det M^{\widehat j}                           \tag{2}
\]

satisfy the polynomial identity

\[
                         Ma=0\quad\hbox{in }R^m.          \tag{3}
\]

At least one entry is nonzero.  If `N>m+1`, choose any `m+1` columns
containing a nonzero maximal minor and extend the same circuit vector by
zero.  If the generic rank is `r<m`, use `r` independent rows and `r+1`
columns; the resulting fraction-field dependence annihilates every row,
and clearing denominators again gives (3).

Thus the Pluecker construction has a rigorous positive consequence.  With
the columns indexed by `beta`, it produces

\[
 H(q,x)=\sum_\beta a_\beta(q)f(x)^\beta
       \in K[V\times G]                                  \tag{4}
\]

after one further common denominator clearing.  This is a **single
K-defined two-block-variable auxiliary function**.  Holding `q` fixed,
(3) proves the required order-`T` vanishing along the translated
exponential leaf through `q`.  The construction is not merely a collection
of unrelated fibrewise vectors.

## 2. Why this is not a vector in K^N

A constant coefficient vector exists precisely when the `K`-dimension of

\[
 K^N\cap\ker\bigl(M:K(V)^N\longrightarrow K(V)^m\bigr)  \tag{5}
\]

is positive.  This is much stronger than `N>m`.  It can be checked exactly:
take a `K`-basis of the finite-dimensional span of all entries of `M`,
expand the matrix in that basis, stack the coefficient matrices, and compute
their common kernel over `K`.

The smallest counterexample is

\[
                         M(t)=\begin{pmatrix}1&t\end{pmatrix}. \tag{6}
\]

Its Pluecker kernel is

\[
                         a(t)=(-t,1),                    \tag{7}
\]

and (4), with column functions `(1,x)`, is

\[
                         H(t,x)=x-t.                     \tag{8}
\]

Equation (8) is defined over `Q` and vanishes on the diagonal.  However a
constant vector `(u,v)` lies in the kernel of (6) only if
`u+tv=0` in `Q(t)`, which forces `u=v=0`.  Hence polynomial Pluecker
coefficients and a ground-field joint auxiliary do not imply constant fibre
coefficients.

Geometrically, the kernel defines a `K`-morphism

\[
 \kappa:V\dashrightarrow\operatorname {Gr}(N-m,N).       \tag{9}
\]

Condition (5) says that every subspace in the image of `kappa` contains one
fixed `K`-direction.  For a kernel line it says exactly that the projective
Pluecker map is constant.  Dimension count supplies no such constancy.

## 3. What all maximal minors naturally encode

For kernel rank `k=N-r>1`, all rank-`r` minors naturally give

\[
 [P(q)]\in\mathbf P(\bigwedge^kK^N),                    \tag{10}
\]

the determinant of the kernel subspace.  They do not give a vector in the
kernel.  Contracting (10) to a vector requires a chosen `(k-1)`-covector,
and that contraction may vanish on a divisor.  Choosing a nonzero Pluecker
chart is exactly the minor selection used in Section 1.

Moreover, changing the row presentation by `G(q)` multiplies an affine
Pluecker representative by `det G(q)`.  The projective map (9) is intrinsic,
but its polynomial representative and the height of (4) have the same
determinant-line scaling ambiguity found in Note 1373.

## 4. Chow norm does not return to K^N

Taking a norm over a closed zero-cycle sends the determinant vector (10) to
a tensor/norm line built from all conjugate kernel determinants.  It does
not canonically land back in `K^N`.  Applying trace or norm separately to
the coordinates is not compatible with the linear kernel equation, because
trace does not commute with products of varying matrix entries and norm is
not additive.

For example, over `z^2=d`, the kernel of `(1,z)` is `(-z,1)`.  Coordinate
trace gives `(0,2)`, whose residual is `2z`; coordinate norm gives
`(-d,1)`, whose residual is `z-d`.  Neither is a kernel vector.  The norm of
the associated joint function is valid:

\[
 \operatorname {N}_{\mathbf Q(\sqrt d)/\mathbf Q}(x-z)=x^2-d. \tag{11}
\]

But (11) vanishes at the selected closed conjugate points, not at a generic
transcendental `t=p`.

## 5. Exact feasibility conditions

There are two distinct viable outcomes.

1. **Joint auxiliary:** polynomial minors always give (4), on a nonempty
   open set, once a nonzero rank chart is chosen.  This is already available
   for the matrix of Note 1379.
2. **Constant vector:** a vector in `K^N` exists only under the additional
   common-kernel condition (5).  For a one-dimensional kernel this is
   equivalent to constancy of (9); for higher rank it is equivalent to the
   image of (9) lying in a fixed Schubert variety of subspaces containing
   `[v]`.

The first outcome does not finish the arithmetic bridge.  Since `p` is the
`K`-generic point of its minimal irreducible locus, a nonzero `K`-defined
minor and its cleared denominator do not vanish at `p`; thus (4) really can
be frozen there.  But doing so restores the generally transcendental
coefficients `a_beta(p)`.  If one
instead keeps `q` as a variable, the first nonzero leaf derivative on the
diagonal is a regular function evaluated at `p`, again generally
transcendental.  Norming over a closed cycle moves the vanishing away from
`p`.

Accordingly, the next useful test on the actual chosen jet matrix is not
another dimension count.  It is the exact common-kernel test (5), or a proof
that the Pluecker map (9) has a fixed Schubert direction compatible through
the growing `(D,T)` windows.  Absent that extra structure, determinant lines
and Chow norms preserve the moving kernel determinant but do not descend it
to a primitive `K`-coefficient auxiliary polynomial in `x` alone.

## 6. Verification

Run

```text
python tools/check-pluecker-kernel-descent.py
```

The checker verifies (6)--(8), proves the constant common kernel is zero,
checks the determinant scaling of the affine Pluecker vector, and shows
explicitly that coordinate trace/norm fail while the closed-cycle norm
(11) succeeds only at the specialized cycle.  It also expands powers of
`x-t` to confirm that the joint auxiliary has rational coefficients even
though every frozen generic fibre has nonconstant coefficients.
