# Principal-part minors have an Andreief expansion but no total positivity

## 1. Centered principal-part moments

Keep Note 1530's notation
\[
 Q(K)=\prod_{k=0}^s(K-k)^m,\qquad n=(s+1)m,
\]
and let \(H_r=H_{s,r}\), \(1\le r<m\). Put
\[
 x=K-\frac s2,\qquad x_k=k-\frac s2,\qquad
 \frac{H_r(K)}{Q(K)}=\sum_{L\ge1}\nu_{r,L}x^{-L}.
\]
If
\[
 R_k(z)=\prod_{u\ne k}(k-u+z)^m,\qquad
 \frac1{R_k(z)}=\sum_{a\ge0}\rho_{k,a}z^a,
\]
then
\[
 \boxed{\displaystyle
 \nu_{r,L}=\sum_{k=0}^s\sum_{\ell=1}^{\min(L,m-r)}
 \frac{\rho_{k,m-r-\ell}}{r!}
 {L-1\choose\ell-1}x_k^{L-\ell}.}
 \tag{1.1}
\]
Reflection is diagonal:
\[
 H_r(s-K)=(-1)^rH_r(K),\qquad Q(s-K)=(-1)^nQ(K),
\]
so
\[
 \boxed{\nu_{r,L}=0\quad\text{unless}\quad L\equiv n-r\pmod2.}
 \tag{1.2}
\]
Equivalently, this follows from
\(\rho_{s-k,a}=(-1)^{ms+a}\rho_{k,a}\). The centered matrix is the direct
sum of two reflection-parity blocks.

## 2. Discrete confluent Andreief formula

Let
\[
 \Omega=\{(k,\ell):0\le k\le s,\ 1\le\ell<m\}
\]
and define
\[
 A_{r,(k,\ell)}=
 \begin{cases}
 \rho_{k,m-r-\ell}/r!,&\ell\le m-r,\\
 0,&\ell>m-r,
 \end{cases}
\quad
 B_{(k,\ell),L}=
 \begin{cases}
 {L-1\choose\ell-1}x_k^{L-\ell},&\ell\le L,\\
 0,&\ell>L.
 \end{cases}
 \tag{2.1}
\]
Then \(N=(\nu_{r,L})=AB\). For row indices \(I\) and arbitrary columns
\(J=\{L_1<\cdots<L_t\}\), \(|I|=|J|=t\), Cauchy--Binet gives
\[
 \boxed{\displaystyle
 \det N_{I,J}=
 \sum_{\substack{S\subset\Omega\\|S|=t}}
 \det A_{I,S}\det B_{S,J}.}
 \tag{2.2}
\]
This is the finite discrete Andreief sum over confluent states. It covers
all consecutive maximal minors, and its \(B\)-columns are the explicit
finite-difference/Hankel sequences
\({L-1\choose\ell-1}x_k^{L-\ell}\).

## 3. Total positivity fails for even and odd multiplicity

At two nodes \(s=1\), the first multiplicity supporting two rows of one
reflection parity is \(m=4\). For \(r=1,3\) and \(L=1,3\), (1.1) gives
\[
 \begin{pmatrix}
 20&-1\\[1mm]1/3&1/12
 \end{pmatrix}.
 \tag{3.1}
\]
For the first odd multiplicity after it, \(m=5\), the same block is
\[
 \begin{pmatrix}
 -70&5/2\\[1mm]-5/3&-1/12
 \end{pmatrix}.
 \tag{3.2}
\]
In both cases the product of the four entries is negative. Its sign is
invariant under arbitrary row and column signatures. Thus neither parity
block can even be made entrywise positive by diagonal sign changes.
Ordinary strict total positivity therefore fails for even and odd \(m\),
also after reflection splitting.

The even example is minimal in \(m\) for this two-row same-parity test;
the odd example is the first odd \(m\) after it. This does not claim
minimality for every weaker sign-regularity notion in the special central
\(D\)-sequence.

## 4. Characteristic-zero nonvanishing at full width

For \(R<m\), \(H_1,\ldots,H_R\) are linearly independent because at every
Hermite node their residues are
\[
 \frac z{1!},\frac{z^2}{2!},\ldots,\frac{z^R}{R!}\pmod {z^m}.
\]
The coefficient map
\[
 H\longmapsto
 \left([x^{-1}]\frac H Q,\ldots,[x^{-n}]\frac H Q\right)
 \tag{4.1}
\]
is injective on polynomials of degree less than \(n\): vanishing of these
\(n\) coefficients gives \(H/Q=O(x^{-n-1})\), and monicity of the
degree-\(n\) polynomial \(Q\) forces \(H=0\). Hence
\[
 \boxed{\operatorname {rank}_{\mathbf Q}
 (\nu_{r,L})_{\substack{1\le r\le R\\1\le L\le n}}=R.}
 \tag{4.2}
\]
At least one \(R\)-minor among the first \(n\) moments is nonzero, separately
in each reflection block. This says nothing yet about the first
\(R+O(1)\) columns.

## 5. Small-prime denominators do not give units

Direct expansion gives
\[
 \rho_{k,a}=
 \frac{(-1)^{m(s-k)}}{(k!(s-k)!)^m}
 \sum_{\substack{\alpha_u\ge0\\\sum_{u\ne k}\alpha_u=a}}
 \prod_{u\ne k}
 (-1)^{\alpha_u}{m+\alpha_u-1\choose\alpha_u}
 (k-u)^{-\alpha_u}.
 \tag{5.1}
\]
If \(L_s=\operatorname {lcm}(1,\ldots,s)\), the denominator of
\(\rho_{k,a}\) divides
\[
 (k!(s-k)!)^mL_s^a.
 \tag{5.2}
\]
The other denominators in (1.1) are \(r!\) and powers of \(2\) from
\(x_k=(2k-s)/2\). In the central application \(D=s+m-1\), so every
denominator in \(A,B,N\), and every minor (2.2), has prime support at most
\(D\). Note 1530's Toeplitz factor is integral and its Pascal factor is
unimodular integral.

This controls denominators only. Numerators of (2.2) may contain primes
\(p>D\). The exact \(D=21,p=23\) resonance of Notes 1528 and 1530 is such
a numerator obstruction for the six-column prefix. Real nonvanishing, or
even a common real sign, does not imply a unit over
\(\mathbf Z[1/D!]\).

## 6. Remaining target

The Cauchy--Binet reduction succeeds, but total positivity does not. A
viable proof must combine several minors in (2.2), using parity splitting,
to construct a finite-difference Bezout identity whose right side has only
primes at most \(D\), or prove the equivalent maximal-minor gcd statement.

Characteristic-zero rank and \(D\)-smooth denominators are proved for all
parameters. Short-prefix nonvanishing and numerator-prime control remain
open; no computation through \(D\le26\) is extrapolated.

The checker tools/check-principal-part-andreief-parity.py verifies (1.1)--
(2.2), parity cancellation, exact small full-rank cases, denominator
support, and the counterexamples (3.1)--(3.2).
