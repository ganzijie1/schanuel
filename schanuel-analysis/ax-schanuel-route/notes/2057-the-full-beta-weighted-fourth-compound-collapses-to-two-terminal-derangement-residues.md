# Note 2057. The full beta-weighted fourth compound collapses to two terminal derangement residues

## 1. Result

Note 2056 found a literal raw mixed-moment minor satisfying

\[
 \det\mathcal M_p(A,B)
 \equiv12p^4A^3B\pmod {p^5}.                           \tag{1.1}
\]

Its beta minor is a \(p\)-adic unit, but other Cauchy--Binet terms occur at
the same order.  This note evaluates their **complete sum**.  Exponentially
many fourth-compound terms collapse to one four-by-four determinant and
then to one terminal finite-field scalar.

Let

\[
 \nu_n(A,B)=(-1)^n(D_nA-n!B),\qquad D_n={!n},          \tag{1.2}
\]

and use the first four Pascal-filtered beta columns

\[
 h'_{j,a}=B(j+b+1,q+a+1),\qquad0\le a\le3.            \tag{1.3}
\]

At Catalan scale put

\[
 L=59p,\qquad q=4p,\qquad b=7p+\epsilon,quad
 \epsilon\in\{0,1\}.                                  \tag{1.4}
\]

Define the complete filtered matrix

\[
 G^{(\epsilon)}_{m,a}
 =\sum_{j=0}^{L-1}\nu_{mp+j}(A,B)h'_{j,a},
 \qquad1\le m\le4.                                    \tag{1.5}
\]

Thus \(\det G^{(\epsilon)}\) is exactly the full beta-weighted fourth
compound sum, by Cauchy--Binet.  Each beta column has minimal valuation
\(-1\); write

\[
 \widetilde G^{(\epsilon)}=pG^{(\epsilon)}             \tag{1.6}
\]

columnwise.

For every prime \(p>70\) outside the fixed denominators, set

\[
 X_p=D_{p-1}\pmod p,qquad K_p=C_{p,p-1}\pmod p,       \tag{1.7}
\]

where \(C_{p,0}=-D_{p-1}\) and
\(C_{p,r}=D_{r-1}+rC_{p,r-1}\).  Then

\[
\boxed{
 p^{-4}\det\widetilde G^{(\epsilon)}
 \equiv
 -2\,24^4S_{59}^3U_0\,T_\epsilon(p)\,A^3B\pmod p,}   \tag{1.8}
\]

with

\[
 U_0={1\over95040},\qquad
 S_{59}=\sum_{s=0}^{58}{1\over(s+8)(s+9)(s+10)(s+11)(s+12)}
 ={183313\over5809446720},                             \tag{1.9}
\]

and

\[
 \begin{aligned}
 T_0(p)&={6K_p+5X_p^2-5X_p\over216},\\
 T_1(p)&={12K_p+5X_p^2-3X_p-2\over6912}.
 \end{aligned}                                        \tag{1.10}
\]

This is a genuine filtered-compound evaluation, not a selected-minor
argument.  It proves the full four-by-four filtered block is nonzero whenever

\[
 p\nmid AB\,183313\quad\hbox{and}\quad T_\epsilon(p)\ne0. \tag{1.11}
\]

Under (1.11), \(v_p(\det\widetilde G)=4\), and because four columns were
multiplied by \(p\), this is equivalently

\[
 v_p(\det G^{(\epsilon)})=0.                           \tag{1.12}
\]

It does **not** yet prove nonvanishing for every large prime or build the
full growing determinant.

## 2. Why the beta kernel becomes a finite difference

Write

\[
 j=sp+r,qquad0\le s<59,quad0\le r<p.                 \tag{2.1}
\]

For \(p>70\), all factorial arguments in (1.3) are below \(p^2\).
Legendre's formula shows that \(ph'_{sp+r,a}\bmod p\) is supported only at

\[
 r=p-a-1-\epsilon,\ldots,p-1-\epsilon.                \tag{2.2}
\]

Writing \(r=p-a-1-\epsilon+k\), \(0\le k\le a\), the unit part of the
factorials gives

\[
 \boxed{
 ph'_{sp+r,a}
 \equiv24(-1)^{a-k}{a\choose k}U_s\pmod p,}
 \qquad
 U_s={1\over(s+8)_5}.                                  \tag{2.3}
\]

Thus the four Pascal columns are exactly four consecutive backward finite
differences at the terminal residues.  All \(59\) ordinary block weights
are proportional to the same \(U_s\), so their sum is the single scalar
\(S_{59}\).  The factorial exception \(\mathbf1_{\{m+s=1\}}\) occurs only
at \(m=1,s=0\), hence contributes \(U_0\) instead.

The telescoping identity

\[
 {1\over(x)_5}={1\over4}
 \left({1\over(x)_4}-{1\over(x+1)_4}\right)           \tag{2.4}
\]

gives (1.9).  Its numerator factors as

\[
 183313=13\cdot59\cdot239.                            \tag{2.5}
\]

Therefore \(p=239\) is a genuine shared exception for these first four
beta columns: both leading determinants vanish through \(S_{59}\).

## 3. Associated-graded factorization

The mod-\(p^3\) mixed-moment expansion of Note 2056 has four relevant
profiles, at valuations \(0,1,1,2\):

\[
 1,\qquad m,\qquad-\mathbf1_{\{m=1\}},\qquad m^2.     \tag{3.1}
\]

Their determinant on \(m=1,2,3,4\) is \(-2\).  After summing over \(s\),
the corresponding residue features are

\[
 D_r,qquad C_{p,r},\qquad r!,\qquad E_{p,r}.          \tag{3.2}
\]

The first, second, and fourth acquire \(S_{59}\); the exceptional factorial
feature acquires \(U_0\).  The Pascal finite-difference matrix has unit
determinant up to the already displayed factor \(24^4\).  Consequently

\[
 p^{-4}\det\widetilde G^{(\epsilon)}
 \equiv-2\,24^4S_{59}^3U_0A^3B
 \det(D_r,C_{p,r},r!,E_{p,r})_{r\in R_\epsilon},       \tag{3.3}
\]

where

\[
 R_0=\{p-4,p-3,p-2,p-1\},\qquad
 R_1=\{p-5,p-4,p-3,p-2\}.                             \tag{3.4}
\]

Terms involving \(mJ_{p,r}\), Wilson/harmonic corrections, or the
second-block factorial exception repeat an already used profile or feature,
so they vanish in the leading exterior product.

The regular beta residues, for which \(h'_{j,a}\) is integral, also do not
alter (3.3).  After the column multiplication in (1.6), they start one
valuation later.  At raw orders zero and one they supply only the already
used profiles \(1,m,\mathbf1_{\{m=1\}}\); the new profile \(m^2\) first
appears at raw order two and is then pushed from filtered order two to
order three.  Hence no regular-residue exterior product reaches the unique
minimal total order \(0+1+1+2=4\).  Formula (3.3) is therefore the leading
term of the complete matrix (1.5), not merely of its pole-residue truncation.

## 4. Terminal feature determinants

Starting from \(D_{p-1}=X_p\), \(C_{p,p-1}=K_p\), and an arbitrary value
of \(E_{p,p-1}\), solve the three recurrences backwards.  Direct elimination
gives

\[
 \det(D_r,C_{p,r},r!,E_{p,r})_{r\in R_0}
 ={6K_p+5X_p^2-5X_p\over216},                         \tag{4.1}
\]

and

\[
 \det(D_r,C_{p,r},r!,E_{p,r})_{r\in R_1}
 ={12K_p+5X_p^2-3X_p-2\over6912}.                     \tag{4.2}
\]

The unknown terminal value of \(E\) cancels identically.  Equations
(3.3)--(4.2) prove (1.8).

The two terminal obstructions cannot vanish simultaneously except at two
explicit pairs.  Indeed, eliminating \(K_p\) gives

\[
 (5X_p-2)(X_p-1)=0.                                   \tag{4.3}
\]

Hence simultaneous vanishing requires

\[
 (X_p,K_p)=(1,0)
 \quad\hbox{or}\quad
 (X_p,K_p)=(2/5,1/5)                                  \tag{4.4}
\]

in \(\mathbf F_p^2\).  Excluding (4.4) uniformly is a new, sharply stated
derangement congruence problem.  It is not proved here.

## 5. What this does and does not solve

The finite-place chain is now

\[
 \text{raw }4\times4\text{ pivot}
 \Longrightarrow
 \text{full beta compound formula (1.8)}
 \Longrightarrow
 \text{two terminal scalars }T_0,T_1.                 \tag{5.1}
\]

This removes the possible cancellation among the exponentially many beta
minors: their total is known exactly.  Two obstacles remain.

1. **Uniform terminal nonvanishing.**  One must exclude the two pairs
   (4.4), deal with the fixed prime \(239\), or choose additional shifted
   beta windows whose terminal polynomials have no common zero.
2. **Growth rank.**  The \(59\) block weights collapsed to the single mode
   \(U_s\).  At digit depth three the associated-graded block has only the
   four profiles (3.1), so it gives one filtered pivot, not \(\Theta(p)\)
   independent pivots.  A full growing determinant needs increasing
   \(p\)-adic digit depth, independent \(s\)-weight modes, or a new
   Frobenius transition factorization.

The actual Chebyshev \(P/D\) row transformation, moving-tail negative
energy, and paired-tail content remain separate gates.

For orientation only, an exact scan over primes below \(20000\) finds
\(T_0=0\) at \(p=599,3491\), \(T_1=0\) at \(p=1559\), and no prime in that
range where both terminal scalars vanish.  This is evidence, not a proof of
uniform nonvanishing.

Run

    python tools/check-note2057-full-beta-compound.py
