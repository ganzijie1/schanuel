# Symmetric triangularization closes the untruncated minus FACE-1 core

## 1. A general flag-transversality determinant

Let `M` be an `n x n` matrix over a field, and let `Sym_n` and `Up_n`
denote symmetric and upper-triangular matrices. Consider

\[
 \Theta_M:\operatorname{Sym}_n\longrightarrow\operatorname{Up}_n,
 \qquad S\longmapsto\operatorname{up}(MS).       \tag{1.1}
\]

With compatible lexicographic orders on the `n(n+1)/2` source and target
coordinates,

\[
 \boxed{
 |\det\Theta_M|=\prod_{k=1}^n|\Delta_k(M)|,
 \qquad
 \Delta_k(M)=\det M_{[0,k),[0,k)}.}              \tag{1.2}
\]

In particular, (1.1) is an isomorphism exactly when all leading principal
minors of `M` are nonzero.

To prove (1.2), work first on the dense open set where `M=LU`, with `L`
unit lower triangular and `U` upper triangular. Left multiplication by
`L` acts unit triangularly on the ordered upper entries, so it changes the
determinant only by a fixed sign. For upper triangular `U`, order the
symmetric variables by their first index. The coefficient matrix of
`S -> up(US)` is triangular with diagonal

\[
 u_{00}^{,n}u_{11}^{,n-1}\cdots u_{n-1,n-1}.
\]

But `Delta_k(M)=u_(00)...u_(k-1,k-1)`, whose product is the same monomial.
Polynomial continuation proves the identity for every `M`.

## 2. Translation of the minus folded equations

For the minus FACE-1 block, Note 1300 says that the low coefficient matrix
`A` is symmetric. Let `F` be the matrix of successive terminal Pade
functionals on its rows, and let `J` reverse the source-coordinate order.
Put

\[
                         M=FJ.                   \tag{2.1}
\]

The old equations say that `FA` vanishes strictly above the anti-diagonal.
After reversing columns this is

\[
                         \operatorname{up}(M S)
 \text{ is diagonal},                            \tag{2.2}
\]

where `S` is obtained from `A` by the same fixed reversal and sign
congruence. The diagonal entries in (2.2) are exactly the successive first
omitted Pade coefficients.

The leading principal minors of `M` are initial-row flag minors of the
universal kernel `H` in Note 1301, with an increasing selected column set.
They are strictly positive. Therefore (1.2) proves:

> **UNTRUNCATED MINUS CORE.** If all `s` terminal coordinates in the top
> source row are allowed, the symmetric old-row equations have a unique
> solution for every prescribed vector of first remainders; equivalently,
> the full `s x s` boundary transfer is nonsingular, with sign given by
> the product of the positive Gregory flag minors and the recorded
> reversal sign.

This is a uniform theorem, not a finite-rank audit.

## 3. The exact remaining truncation

The actual critical prefix does not allow every top-row coefficient. For
the minus block

\[
 u_0=s,\qquad v_0=B-s,
\]

and only

\[
 c_{s,v_0},\ldots,c_{s,v_0+a-1}                 \tag{3.1}
\]

are candidate coordinates; all later coefficients satisfy

\[
 c_{s,v_0+a}=\cdots=c_{s,B-1}=0.                \tag{3.2}

There are exactly `s-a` equations in (3.2). Hence (3.2) cuts the
`s`-dimensional untruncated core to the required dimension `a`.

The remaining minus theorem is now a single minor statement: under the
isomorphism (1.1), the `s-a` top-coefficient functionals (3.2) and the
last `a` boundary-diagonal functionals are independent. Indeed, reversal
sends source rows `i=1,...,a` to diagonal positions
`s-1,...,s-a`. Equivalently, a specified mixed flag minor of
`Theta_M^(-1)` followed by multiplication by the reciprocal-logarithm
Toeplitz matrix is nonzero.

This is substantially smaller than the former FACE-1 determinant. It
involves one symmetric-triangularization inverse and one terminal row, not
all source rows at once. The plus/skew block requires its analogous
strict-upper triangularization and the one missing diagonal corner on the
lowest even page.
