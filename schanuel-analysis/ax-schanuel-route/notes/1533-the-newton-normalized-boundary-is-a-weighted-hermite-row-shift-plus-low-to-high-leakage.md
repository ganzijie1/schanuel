# Note 1533. The Newton-normalized boundary is a weighted Hermite row shift plus low-to-high leakage

## 1. The composite to be audited

On the fibre \(s\), put

\[
 A_{s,m}=\mathbf Q[K]\big/\prod_{k=0}^s(K-k)^m.
\]

Let

\[
 \iota_m:A_{s,m}\longrightarrow A_{s,m+1}
\]

be the local-jet inclusion which appends a zero coefficient in degree
\(m\) at every Hermite node.  Let \(T_m\) be Note 1524's sign-twisted
boundary map and let \({\rm NF}_{G_v}\) denote the monic Newton normal
form of Note 1525.  The resulting operator in standard polynomial
coordinates is

\[
 {\cal N}={\rm NF}_{G_v}\circ T_m\circ\iota_m.          \tag{1.1}
\]

On local jets it is simply

\[
 {\cal N}:
 \sum_{j=0}^{m-1}a_jN^j\longmapsto
 \sum_{j=0}^{m-2}a_{j+1}N^j.                           \tag{1.2}
\]

It is a genuine \(D_1,D_2\)-chain map into the sign twist.  The question
is what (1.2) becomes after Newton normal form and restriction to the
high Ferrers quotient.

## 2. Exact action on periodic Hermite rows

Let \(H_{s,r}\) be Note 1530's periodic Hermite interpolant:

\[
 H_{s,r}(k+N)\equiv {N^r\over r!}\pmod {N^m}
 \qquad(0\le k\le s).
\]

For \(1\le r<m\), equation (1.2) gives the exact identity

\[
 \boxed{{\cal N}H_{s,r}={1\over r}H_{s,r-1},}
 \qquad {\cal N}H_{s,0}=0.                             \tag{2.1}
\]

Thus, on a fixed fibre and before any high/low truncation, \({\cal N}\)
is the weighted backward Jordan shift on the primitive Hermite row
index.

Let \(P_r(K,S)\) be the global Newton normal form whose restriction to
the fibre \(s\) is \(H_{s,r}\), with the convention \(H_{s,r}=0\) when
\(r\ge m_s=D-s+1\).  The convention creates one explicit boundary term.
For \(r\ge1\), let \(Z_r\) be the Newton interpolant supported only on

\[
                         s=D-r+1,\qquad m_s=r,          \tag{2.2}
\]

where its value is \(H_{s,r-1}\).  Then

\[
 \boxed{{\cal N}P_r={1\over r}(P_{r-1}-Z_r).}           \tag{2.3}
\]

There are no other correction fibres.

This identifies the full-row operator precisely.  It is not a new
Toeplitz column block: it is the weighted row-shift

\[
 J_{r,r-1}={1\over r}.                                 \tag{2.4}
\]

Because the principal-part moment, \(Q\)-Toeplitz, and Pascal matrices of
Note 1530 are column transformations independent of the row index,
equation (2.3) remains the same weighted row shift in each of those
frames, apart from \(Z_r\).

## 3. The boundary fibre is normally below the high window

The central Newton index of the fibre in (2.2) is

\[
                         v=D-2r+2.
\]

Its Ferrers length is

\[
                         \lambda_v=r(D-r+2).
\]

Hence its last possible weight is controlled by

\[
                         \lambda_v+v=rD-r^2+D+2.        \tag{3.1}
\]

The fibre contributes no high coordinate exactly when
\(\lambda_v+v\le T\).  For every \(D\ge10\) and every
\(1\le r\le R\), the elementary quadratic inequality

\[
                         rD-r^2+D+2\le T                \tag{3.2}
\]

holds.  It also holds in degree \(D=7\).  The only nonvacuous failures
below ten are

\[
 (D,r)=(5,1),(6,1),(8,2),(9,2).                        \tag{3.3}
\]

Thus \(P_HZ_r=0\) throughout the asymptotic range.  The boundary
convention is not the main obstruction to using (2.3) on the high
window.

## 4. Block identity and the exact leakage term

Write the coefficient vector of \(P_r\), in monic \(G_v\) normal form, as

\[
                         P_r=(L_r,C_r),
\]

where \(L_r\) contains weights below \(T\) and \(C_r\) is the high tail.
The rows \(C_r^t\), after the prescribed normalizations, are precisely
the primitive Bockstein matrix studied in Notes 1525 and 1530.

Write the matrix of \({\cal N}\) in the same splitting as

\[
 {\cal N}=
 \begin{pmatrix}
 A&U\\
 B&D
 \end{pmatrix}.                                        \tag{4.1}
\]

Here \(B\) is the low-to-high block.  Taking the high component of (2.3)
gives

\[
 B L_r+D C_r={1\over r}(C_{r-1}-Z_{r,H}).              \tag{4.2}
\]

If \(\mathsf L,\mathsf C\) are the matrices with rows
\(L_r^t,C_r^t\), and \(\mathsf E_H\) has row
\(r^{-1}Z_{r,H}^t\) in position \(r\), then equivalently

\[
 \boxed{
 \mathsf C D^t
 =J\mathsf C-\mathsf L B^t-\mathsf E_H.}              \tag{4.3}
\]

In the range (3.2), the final term is zero.  Therefore the high-high
block is a weighted shift of the primitive Bockstein rows **minus**

\[
                         \Lambda=\mathsf L B^t,         \tag{4.4}
\]

the contribution of their low coefficients through the low-to-high
block.

The Toeplitz and Pascal changes of Note 1530 only multiply the high
columns by invertible matrices.  They conjugate \(D\) and transport
\(\Lambda\); they do not make \(\Lambda\) vanish.  Thus the desired
operator is not equal to a Schur/Toeplitz block of the primitive matrix
unless one separately proves

\[
                         \mathsf L B^t=0                \tag{4.5}
\]

or subtracts it by a chain-compatible filtered correction.

## 5. The leakage is nonzero and has large filtration degree

Note 1529's example computes one column of \(B\) exactly.  On the fibre
\(s=1\), apply \({\cal N}\) to \(K^2\).  For target multiplicity \(m\),
the normal form is

\[
 g_m=K+K^m
 \sum_{\ell=0}^{m-1}
 (-1)^\ell {m+\ell-1\choose\ell}(K-1)^\ell.            \tag{5.1}
\]

For \(m\ge3\),

\[
 [K^{2m-1}]g_m=(-1)^{m-1}{2m-2\choose m-1}\ne0.        \tag{5.2}
\]

At the exceptional smallest multiplicity \(m=2\), the input \(K^2\)
is already truncated at the node zero and the exact output is

\[
                         -4K^3+6K^2,                   \tag{5.2a}
\]

so the top leakage is still nonzero.

Thus \(B\ne0\): a degree-two low monomial maps to the top degree
\(2m-1\).  The filtration jump is

\[
                         2m-3.                         \tag{5.3}
\]

It is unbounded with \(D\).  Monic \(G_v\) reduction has zero
low-to-high block when reducing polynomial border relations, as proved
in Note 1525; but \(T_m\) is a divided local-jet operator rather than
polynomial multiplication or a \(G_v\) border reduction.  Applying
\({\rm NF}_{G_v}\) after \(T_m\) cannot remove the leakage already present
in (5.1).

Consequently \({\cal N}\) does not induce an endomorphism of the high
quotient.  The block \(D=P_H{\cal N}I_H\) exists after choosing the
standard monomial splitting, but it is not the principal symbol of a
filtered quotient map.

## 6. Relation to the primitive Fitting problem

Equation (4.3) is the exact connection requested between the local
sign-twisted endpoint theorem and the global primitive matrix:

* on complete periodic-Hermite rows, \({\cal N}\) is the weighted shift
  \(J\);
* the outer-fibre correction vanishes from the high window for
  \(D\ge10\);
* on high coefficients alone, the difference from the weighted shift is
  exactly \(\Lambda=\mathsf L B^t\);
* \(\Lambda\) is generally nonzero and has no bounded Ferrers degree.

Therefore Note 1530's principal-part--Toeplitz--Pascal factorization
describes \(J\mathsf C\), but the sign-twisted boundary construction
produces

\[
                         J\mathsf C-\Lambda.            \tag{6.1}
\]

Promoting the local endpoint theorem to the global Fitting matrix now
requires one of two genuinely new statements:

1. a chain-compatible correction \(H\) with high block
   \(P_HH I_L=-B\), cancelling the leakage; or
2. a proof that adjoining the explicit leakage rows \(\Lambda\) preserves
   the primitive maximal-minor ideal over \(\mathbf Z[1/D!]\).

Neither follows from monicity of the \(G_v\), Hall capacity, or the
Toeplitz factorization.  Formula (4.3) localizes the missing theorem to a
single explicit Schur-complement term rather than an unspecified Newton
gluing problem.

tools/check-newton-boundary-weighted-row-shift.py verifies the conjugated
local-jet operator, (2.1), the block identity (4.2), the boundary-fibre
inequality, its four small exceptions, and the nonzero leading leakage
coefficient (5.2).
