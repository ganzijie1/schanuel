# Note 1962. The base row is a principal-angle threshold, not yet an oscillation theorem

## 1. The exact compression

Let (L=59N), (M=L-1), (s=7N), (y_k=M-k), and

\[
 {\rho_{k+1}\over\rho_k}
 ={2L-k\over(L+s-k)(2L-k-1)},\qquad 0\leq k<M.              \tag{1.1}
\]

For polynomials of degree below (m), let (V_m=(y_k^j)), and split
the positive absolute Gram matrix according to the parity of (k):

\[
 E_m=V_m^T\operatorname{diag}(\rho_k:k\ {m even})V_m,
 \qquad
 O_m=V_m^T\operatorname{diag}(\rho_k:k\ {m odd})V_m.       \tag{1.2}
\]

Then the signed base-row matrix is (H_m=E_m-O_m), while
(G_m=E_m+O_m>0).  If

\[
 C_m=G_m^{-1/2}O_mG_m^{-1/2},                               \tag{1.3}
\]

Sylvester inertia gives

\[
 G_m^{-1/2}H_mG_m^{-1/2}=I-2C_m.                            \tag{1.4}
\]

Therefore the desired base-row orientation is exactly

\[
 \boxed{\#\{\lambda(C_m)>1/2\}=\lfloor m/2\rfloor.}         \tag{1.5}
\]

This is equivalent to the determinant signs, not a proof of them.

There is a geometric form which is more informative.  Put
(A=\operatorname{diag}(\sqrt{\rho_k})V_m), let (Q) have orthonormal
columns spanning ({\cal S}_m=\operatorname{ran}A), and let (P_o)
be the coordinate projection onto odd (k).  Then (C_m) is unitarily
similar to

\[
 Q^TP_oQ.                                                     \tag{1.6}
\]

Its eigenvalues are the squared cosines of the principal angles between
the weighted polynomial subspace ({\cal S}_m) and the odd coordinate
subspace.  Since ({\cal S}_m\subset{cal S}_{m+1}), the Ritz values
obey ordinary Cauchy interlacing.  This proves reality, location in
([0,1]), and an at-most-one change in the threshold count when (m)
increases.  It does not determine on which side of (1/2) the new Ritz
value lies.

## 2. The Lagrange graph has an exact Cauchy kernel

Use the first (m) lattice coordinates as interpolation coordinates.
For (k\geq m), the absolute value of the coefficient taking the value
at (j\in\{0,\ldots,m-1\}) to the extrapolated value at (k) is

\[
 P_{k,j}=\binom{k}{j}\binom{k-j-1}{m-1-j}
 ={m\binom{k}{m}\binom{m-1}{j}\over k-j}.                   \tag{2.1}
\]

Its sign is ((-1)^{m-1-j}).  After inserting the square-root weights,
the weighted polynomial subspace is the graph of a matrix

\[
 B=R\,C\,S\,J_0,
 \qquad C_{k,j}={1\over k-j},                                \tag{2.2}
\]

where (R,S) are positive diagonal matrices and
((J_0)_{jj}=(-1)^{m-1-j}).  This is the sharpest available route to a
Krein-space theorem: the Cauchy kernel is strictly sign regular (and
becomes strictly totally positive after reversing one index order).

Let (J_h=\operatorname{diag}((-1)^j)_{j<m}) and let (J_t) be the
corresponding tail signature.  Restriction of the alternating form to
the graph is congruent to

\[
 J_h+B^TJ_tB.                                                 \tag{2.3}
\]

Thus the desired count says that (2.3) has the same inertia as (J_h).
Classical Cauchy sign-regularity and the Gantmacher--Krein oscillation
theorem do not directly imply this.  They control minors and sign
changes of (C), whereas (2.3) is an alternating quadratic graph
update whose inertia also depends on the row magnitudes in (R).
Multiplying one odd tail row by a large positive scalar preserves the
Cauchy sign pattern and every strict minor sign, but can flip an
eigenvalue of (2.3).

Adding tail rows successively makes the missing quantitative condition
especially explicit.  If

\[
 K_{r}=J_h+\sum_{k=m}^{r}(-1)^k b_kb_k^T,
\]

then the matrix determinant lemma gives the next Krein pivot

\[
 {\det K_r\over\det K_{r-1}}
 =1+(-1)^r b_r^TK_{r-1}^{-1}b_r.                             \tag{2.4}
\]

Proving all these pivots positive for the actual diagonal factor
(R_{kk}\propto\sqrt{\rho_k}), up to the hard wall, would preserve the
inertia and prove the base row.  Complete scans for (N\leq4) find every
one of these stronger truncated-wall pivots positive.  Their positivity
is a sufficient strengthening, not an equivalent reformulation of only
the final hard-wall determinant, and it does not follow from Cauchy sign
regularity alone.  Formula (1.1) is needed to control their magnitudes,
not merely their signs.

## 3. What strict total positivity does prove

Every ordered minor of the Vandermonde evaluation matrix has its strict
Chebyshev sign.  Each of (E_m) and (O_m) is consequently a strictly
totally positive Stieltjes moment matrix (within its available order),
and the generalized pencil

\[
 E_m v=t O_m v                                               \tag{3.1}
\]

has positive real eigenvalues.  Equivalently,

\[
 \det(E_m-tO_m)=\det(G_m)\prod_{j=1}^m(1-(1+t)\lambda_j(C_m))
                                                                    \tag{3.2}
\]

has positive roots (t_j=(1-lambda_j)/lambda_j).  The target
(lambda_j>1/2) is (t_j<1).

These facts are directly available from positive definiteness and
Rayleigh--Ritz; no Gantmacher--Krein theorem is needed for them.
Gantmacher--Krein would become useful if one had a single oscillatory
matrix representing the pencil.  The obvious candidate does not have
that property.  Already at (N=1,m=2), the exact matrix (E_m^{-1}O_m)
has a negative diagonal entry; at (m=3) it also has a negative
(2\times2) minor (rows (0,2), columns (0,1)).  Thus it is not entrywise nonnegative or
oscillatory in the monomial basis.  Checkerboard conjugation does not
repair all signs.  Separate strict total positivity of (E_m) and
(O_m) is not a theorem that their quotient is oscillatory.

## 4. Why the exact weights and the hard wall are indispensable

Positive row scaling preserves every strict Vandermonde minor but
changes the principal angles.  In the one-dimensional case,

\[
 \lambda(C_1)={\sum_{k\ {m odd}}w_k\over\sum_k w_k}.       \tag{3.1}
\]

Multiplying all odd rows by a sufficiently large positive factor makes
(lambda(C_1)>1/2), contradicting (1.5) for (m=1), while leaving the
evaluation matrix strictly totally positive.  Hence no theorem using
only the oriented matroid, Chebyshev property, or strict total
positivity of the Vandermonde can prove the threshold count.

For the actual packet, (1.1) gives the uniform adjacent bound

\[
 {\rho_{k+1}\over\rho_k}\leq
 Q_N={L+2\over(s+2)(L+1)}<1.                                 \tag{3.2}
\]

It also terminates at the hard wall (k=M).  Pairing an odd node with
the preceding even node rewrites

\[
 O_m=\sum_j\rho_{2j},q_{2j},
 v(y_{2j}-1)v(y_{2j}-1)^T,
 \qquad q_k={\rho_{k+1}\over\rho_k}.                         \tag{3.3}
\]

This is the precise point at which the Pearson ratio enters.  However,
(q_k<1) does not imply (O_m<E_m): polynomials can be small at the
even nodes and large one lattice step away.  Indeed the actual
(C_m) has eigenvalues extremely close to one.  A successful proof
must combine (3.2), the endpoint wall, and a sharp discrete
shift/Remez inequality on the degree-((m-1)) polynomial subspace.
A scalar weight comparison or Loewner domination is false.

## 5. Numerical anatomy and the exact missing theorem

High-precision scans of the complete base row for (N\leq4) give the
count (1.5) at every (1\leq m\leq4N).  The smallest observed distance
of any Ritz value from (1/2) is

\[
\begin{array}{c|cccc}
N&1&2&3&4\\ \hline
\min|\lambda-1/2|&
0.3004686&0.1835039&0.1155938&0.0752690.
\end{array}                                                   \tag{4.1}
\]

The margin decreases with scale, so a proof cannot rely on a fixed
spectral gap.  The spectra instead form alternating clusters near zero
and one, with one central Ritz value inserted at each degree.

The exact remaining statement can be isolated as follows.

> **Weighted alternating-angle theorem needed.**  For the hard-wall
> nodes (M,M-1,\ldots,0) and the Pearson weights (1.1), the compression
> of the odd-coordinate projection to weighted polynomials of degree
> below (m\leq4N) has precisely (lfloor m/2\rfloor) Ritz values
> above (1/2).

Ordinary principal-angle interlacing supplies only the nesting part of
this statement.  Strict total positivity supplies sign variation of
evaluation vectors, but is invariant under the row scalings which can
reverse the conclusion.  Gantmacher--Krein cannot be invoked until an
actual nonnegative oscillatory representative, or an equivalent
variation-diminishing transfer operator incorporating (1.1), is
constructed.  Thus the spectral reformulation is sharp and promising,
but at present it is an exact restatement plus a narrowed quantitative
gap, not an all-scale proof.

Run

    python tools/check-note1962-base-row-principal-angles.py
