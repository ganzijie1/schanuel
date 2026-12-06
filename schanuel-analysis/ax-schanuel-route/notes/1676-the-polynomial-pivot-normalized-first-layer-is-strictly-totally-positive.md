# Note 1676. Polynomial-pivot normalization makes the whole first layer strictly totally positive

## 1. Statement

Let

\[
 0<x_1<\cdots <x_S,\qquad Q(X)=\prod_{n=1}^S(X-x_n),
 \qquad N=ST,
\]

where \(T\geq1\), and put

\[
 D_n(\beta)=
 [x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]X^\beta .           \tag{1.1}
\]

The powers use the positive real branch.  Define the polynomial-pivot
factor

\[
 P_N(\beta)=\prod_{p=0}^{N-1}(\beta-p).                    \tag{1.2}
\]

Then the kernel

\[
 \boxed{\qquad \widehat D_n(\beta)={D_n(\beta)\over P_N(\beta)}\qquad}
                                                                    \tag{1.3}
\]

is strictly totally positive on
\(\{1,\ldots,S\}\times(\mathbb R\setminus\{0,\ldots,N-1\})\).
Precisely, for every

\[
 n_1<\cdots<n_k,\qquad
 \beta_1<\cdots<\beta_k,\qquad
 \beta_j\notin\{0,\ldots,N-1\},                            \tag{1.4}
\]

one has

\[
 \det\bigl(\widehat D_{n_a}(\beta_j)\bigr)_{a,j=1}^k>0.    \tag{1.5}
\]

Thus the finite searches in Note 1674 were detecting a theorem, not an
accident of three knots or low multiplicity.  No induction on \(T\),
Jacobi-ratio inequality, or unproved total positivity of conditional
Dirichlet barycentres is needed.

## 2. The augmented exponential alternant

Use logarithmic coordinates \(z_n=\log x_n\).  Let \(B\) be the
\(N\)-by-\(N\) orbit--Hermite matrix with rows \((n,t)\),
\(0\leq t<T\), and polynomial-frequency columns \(p=0,\ldots,N-1\):

\[
 B_{(n,t),p}=p^t e^{p z_n}=p^t x_n^p.                      \tag{2.1}
\]

Extended strict total positivity of \(e^{zy}\) gives

\[
 \det B>0.                                                  \tag{2.2}
\]

Choose the centres and frequencies in (1.4).  Append, at the bottom, the
\(k\) Euler-jet rows \((n_a,T)\), and append, at the right, the \(k\)
frequency columns \(\beta_j\).  In this block order the augmented matrix
is

\[
 \mathcal A=
 \begin{pmatrix}B&M_\beta\\ E_P&E_\beta\end{pmatrix}.      \tag{2.3}
\]

Its Schur complement is

\[
 \mathcal S=E_\beta-E_PB^{-1}M_\beta.                      \tag{2.4}
\]

The Hermite remainder calculation of Note 1675 gives, entry by entry,

\[
 \mathcal S_{a,j}=r_{n_a}D_{n_a}(\beta_j),\qquad
 r_n=T!\{x_nQ'(x_n)\}^{T}.                                 \tag{2.5}
\]

In particular,

\[
 \det\mathcal A=(\det B)\left(\prod_a r_{n_a}\right)
 \det(D_{n_a}(\beta_j)).                                   \tag{2.6}
\]

## 3. The two permutation signs cancel exactly

The row order in (2.3) is not the standard confluent order: all new
rows occur at the bottom.  Moving row \((n_a,T)\) immediately behind the
first \(T\) rows at centre \(n_a\) crosses \(T(S-n_a)\) old rows.  Hence
the row-sorting sign is

\[
 \epsilon_r=(-1)^{T\sum_a(S-n_a)}.                         \tag{3.1}
\]

On the other hand,

\[
 \operatorname {sgn}r_n
 =\operatorname {sgn}Q'(x_n)^T
 =(-1)^{T(S-n)},                                           \tag{3.2}
\]

so

\[
 \epsilon_r=\operatorname {sgn}\prod_a r_{n_a}.            \tag{3.3}
\]

Similarly, the columns in (2.3) first contain
\(0,1,\ldots,N-1\) and then the increasing \(\beta_j\)'s.  Sorting all
frequencies increasingly has sign

\[
 \epsilon_c
 =(-1)^{\#\{(p,j):p>\beta_j\}}
 =\operatorname {sgn}\prod_jP_N(\beta_j).                  \tag{3.4}
\]

Let \(\mathcal A^\uparrow\) denote the matrix after both sorts.  It is a
complete consecutive-jet minor of \(e^{zy}\), hence

\[
 \det\mathcal A^\uparrow>0.                                \tag{3.5}
\]

Combining (2.6), (3.3), and (3.4), with the absolute values retained,
gives the exact positive identity

\[
 \boxed{
 \det\bigl(\widehat D_{n_a}(\beta_j)\bigr)
 ={\det\mathcal A^\uparrow\over
   (\det B)\prod_a|r_{n_a}|\prod_j|P_N(\beta_j)|}>0.}       \tag{3.6}
\]

This proves (1.5), including frequency sets which cross one or several
polynomial pivots.  It also explains why normalizing by the falling
factorial in Note 1674 repaired every observed sign.

## 4. Relation to the three-knot conditional spline question

For \(S=3\), Note 1673 proved that the conditional barycentric kernel
\(h_{n,T}(z)\) is weakly totally positive at \(T=1\) and strictly totally
positive at \(T=2\).  Its conjectural extension to every \(T\) is a
stronger pointwise collocation assertion.  It is not required for the
first-layer residual matrix: integration, Hermite elimination, and the
polynomial pivot block combine into the single augmented alternant
\(\mathcal A\), whose sign is already fixed by (3.6).

Accordingly, this note does **not** claim that the three conditional
functions \(h_{n,T}\), or the weighted functions \(k_{n,T}\), are
strictly totally positive for every \(T\).  It proves directly the
property actually needed at the first residual layer, for every number
of centres and every multiplicity.

At an exceptional frequency \(\beta=p\in\{0,\ldots,N-1\}\), both
\(D_n(\beta)\) and \(P_N(\beta)\) vanish.  Formula (1.3) then has a
removable confluent-frequency limit, but (1.5) deliberately excludes
these pivot columns.  In the orbit application, polynomial monomials are
the pivots and are not independent nonpivot kernel columns.

## 5. What this settles, and what it does not

The theorem settles the qualitative first-layer question completely:

1. every normalized first-layer square minor is nonzero;
2. every such minor has the same positive sign in increasing row and
   frequency order;
3. on every selected square column/row subsystem, the first extra-jet
   map is injective.

It does not finish the selected-place estimate.  Identity (3.6) still
contains a large complete alternant.  Applying the uniform HCIZ lower
bound of Note 1664 pays pairwise Vandermonde and Barnes-factorial energy,
of order \(N^2\log N\), whereas the target is additive
\(B+q^2\log q\).  Moreover:

* clearing \(B^{-1}\) and passing to the integral primitive kernel
  requires the unresolved Fitting-content calculation;
* positivity alone gives no sharp smallest-singular-value bound for an
  arbitrary primitive combination;
* a kernel larger than \(S\) survives the first extra block, so the
  higher-layer iterated Schur tower remains to be controlled.

Thus Note 1676 removes the qualitative mixed-sign obstruction at the
first layer.  The remaining obstruction is quantitative and arithmetic,
not nonvanishing of these normalized minors.

`tools/check-polynomial-pivot-normalized-first-layer-tp.py` verifies the
Schur entries, both sorting signs, identity (3.6), and all minors in exact
rational examples which lie below, above, and across the polynomial
pivot block.
