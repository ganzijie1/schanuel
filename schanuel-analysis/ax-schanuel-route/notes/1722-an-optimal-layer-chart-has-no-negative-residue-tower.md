# Note 1722. An optimal layer chart has no negative residue tower

## 1. The apparent \(qL\) problem is absent in the optimal chart

Let \({\cal O}=K[\Theta]_{(\Theta)}\), and let

\[
 A=(B\;G)\in K[\Theta]^{N\times(N+L)}
\]

have full row rank.  Write

\[
 D=\det B,\qquad \Delta=\Delta_N(A),\qquad Q=B^{-1}G.
\]

Assume that the chart is valuation-optimal:

\[
 \nu_\Theta(D)=\nu_\Theta(\Delta)=\kappa.                  \tag{1.1}
\]

Every entry of \(\operatorname {adj}(B)G\) is, up to sign, an
\(N\)-minor of \(A\).  Its valuation is therefore at least \(\kappa\).
Since \(D\) has valuation exactly \(\kappa\), Cramer's rule gives

\[
 \boxed{Q\in{\cal O}^{N\times L}.}                         \tag{1.2}
\]

Consequently the congruence lattice of Note 1719 is already

\[
 \Lambda=\{x\in{\cal O}^L:Qx\in{\cal O}^N\}
         ={\cal O}^L.                                     \tag{1.3}
\]

There are no negative Laurent coefficient matrices, no residue kernels
\(R_s\), and no \(qL\) local Smith-allocation steps.  The locally saturated
basis is simply

\[
 \binom{-Q}{I_L}.                                         \tag{1.4}
\]

This is consistent with
\(\det C_E\sim D/\Delta\): the quotient is a unit in \({\cal O}\).

## 2. Application to the separated \(S=2\) full-box chart

Under the availability hypothesis of Note 1716, choose the \(T\) globally
lowest-layer columns \(L_T\) and \(T\) columns \(H_T\) strictly above their
last layer.  The unique-lowest-Laplace-term argument proves

\[
 \nu_\Theta(\det A_{H_T\cup L_T})
 =\sum_{\ell=1}^T\left\lfloor{\ell-1\over r}\right\rfloor
 =\nu_\Theta(\Delta_{2T}(A)).                              \tag{2.1}
\]

Thus this exact high--low chart satisfies (1.1).  In particular, the
residue-kernel lifting proposed after Note 1719 is vacuous for the chart
which actually proves the full-box Smith profile.

The Pascal rank-one displacement of Note 1715 remains useful for generating
the CRT powers and bounding their input height.  It cannot compress a
negative residue tower here, because that tower is zero.

## 3. What the actual polynomial basis looks like

Factor

\[
 D=\Theta^\kappa u(\Theta),\qquad u(0)\ne0.
\]

Dividing the polynomial fundamental circuits by their common
\(\Theta^\kappa\) gives

\[
 \widehat C=
 \begin{pmatrix}
  -\Theta^{-\kappa}\operatorname {adj}(B)G\\
  u(\Theta)I_L
 \end{pmatrix}\in K[\Theta]^{(N+L)\times L}.               \tag{3.1}
\]

The divisibility in (3.1) follows from the same minor argument as (1.2).
Its free determinant is \(u(\Theta)^L\), a unit only in the
\(\Theta\)-local ring.  Hence \(\widehat C\) is exactly the polynomial
representative of the local saturated basis, but it need not be globally
saturated at the nonzero roots of \(u\).

This identifies the remaining height problem more accurately:

1. bound the coefficients of the normalized minors
   \(\Theta^{-\kappa}\operatorname {adj}(B)G\) without paying the input
   height once per row or column;
2. patch the nonzero roots of \(u\) using other charts or normalized
   Pluecker residuals;
3. retain the additive-height residual Bezout certificate.

Nested kernels of negative residues cannot solve these tasks.

## 4. General truncated-Toeplitz interpretation

For a nonoptimal chart, suppose \(Q\) has poles of order at most \(q\):

\[
 Q=\sum_{a=-q}^{\infty}Q_a\Theta^a.
\]

Write \(x=\sum_{t=0}^{q-1}x_t\Theta^t\) modulo
\(\Theta^q{\cal O}^L\).  The negative coefficients of \(Qx\) are

\[
 [\Theta^a](Qx)=\sum_{t=0}^{q-1}Q_{a-t}x_t,
 \qquad -q\le a<0,                                        \tag{4.1}
\]

where \(Q_c=0\) outside \(-q\le c<0\).  Therefore

\[
 \Lambda/\Theta^q{\cal O}^L
 =\ker {\mathcal T}(Q_{-q},\ldots,Q_{-1}),                 \tag{4.2}
\]

for the finite block-Toeplitz matrix defined by (4.1).  Note 1719's
residue lifting is a structured elimination of this finite kernel problem.

Low displacement rank of the original binomial table does not by itself
give nested kernels for this Toeplitz matrix: chart inversion and the
choice of complements intervene.  For the optimal separated chart,
\({\mathcal T}=0\), so (4.2) reduces to (1.3).

## 5. Exact finite data and scope

The checker verifies the Toeplitz identity for a genuine coupled Laurent
matrix.  It also computes the real \(S=2\), \(T=4\), \(r=3\) full box with
\(\alpha=7/3\), \(b=2\).  In that packet

\[
 \kappa=1,\qquad \nu_\Theta(D)=\nu_\Theta(\Delta_8(A))=1,
\]

all entries of \(B^{-1}G\) have nonnegative valuation, and the residue
rank list is empty.  The zero-width packets
\((T,r)=(2,3),(3,3),(3,4),(4,4)\) show the same empty list with
\(\kappa=0\).

No conclusion about collective coefficient height is drawn from the empty
residue list.  In particular, a rational function regular at zero may
still have a large polynomial numerator and a nonconstant unit denominator.
This note is local and does not claim global patching or a Schanuel
consequence.
