# Note 1950. The zero-shift Andreief flag has one exact crossing wall

## 1. The unshifted derivative flag has a closed alternant

Let

\[
 h_M(x)=(e^x-1)^M,
 \qquad z=e^x,
 \qquad \theta=z{d\over dz},
\]

and take ordered positive nodes (z_1<\cdots<z_m).  Then

\[
 \boxed{
 \det\bigl[\theta^i(z_j-1)^M\bigr]_{0\leq i<m,1\leq j\leq m}
 =(-1)^{\binom m2}
 \left(\prod_{i=0}^{m-1}(M)_i^{\rm fall}\right)
 \Delta(z)\prod_{j=1}^m(z_j-1)^{M-m+1}.}          \tag{1.1}
\]

To prove this, divide column (j) by
((z_j-1)^{M-m+1}).  The remaining polynomial in that column has
degree at most (m-1).  In the basis
(1,(z-1),\ldots,(z-1)^{m-1}), row (i) begins in degree
(m-1-i) with coefficient ((M)_i^{\rm fall}).  The coefficient
matrix is anti-triangular, with determinant
((-1)^{\binom m2}\prod_i(M)_i^{\rm fall}).  Multiplication by the
Vandermonde evaluation matrix gives (1.1).

Thus the unshifted flag has exactly one geometric crossing wall,
(z=1), and no hidden symmetric-polynomial factor.

## 2. Exact Andreief formula at moment shift zero

Use the logarithmic endpoint representation of Note 1944,

\[
 \mu_d=\int_{\mathbb R}h_M^{(d)}(x)g(x)\,dx,
\]

where (g) is the logarithmic PF-infinity density.  Integrating the
column index (j) by parts gives

\[
 \mu_{i+j}=(-1)^j\int h_M^{(i)}(x)g^{(j)}(x)\,dx.
\]

Andreief's identity and the confluent PF sign of (g) therefore yield

\[
 E_m(0)=C_{M,m}
 \int_{x_1<\cdots<x_m}
 K_m(x)\,\Delta(e^x)
 \prod_{j=1}^m(e^{x_j}-1)^{M-m+1},dx,            \tag{2.1}
\]

where (C_{M,m}>0) and

\[
 K_m(x)=\det[(-1)^jg^{(j)}(x_i)]_{i,j=0}^{m-1}
 \geq0.                                           \tag{2.2}
\]

All signs outside the crossing-wall power have canceled in (2.1).

## 3. Half of the zero-shift layers are automatic

Since (M=L-1), the exponent in (2.1) is

\[
 M-m+1=L-m.
\]

If (m\equiv L\pmod2), it is even.  The integrand in (2.1) is then
nonnegative and is positive on a set of positive measure.  Hence

\[
 \boxed{E_m(0)>0\qquad
 (1\leq m\leq4N,\quad m\equiv N\pmod2).}          \tag{3.1}
\]

This proves half of all maximal-shift-zero determinants at every scale,
including orders far beyond the (O(\sqrt N)) reach of adjacent-gap
pairing.

For the opposite parity, (2.1) is a genuine mixed-sector problem: its
sign is determined by how many nodes lie below (z=1).

## 4. Why a common positive moment shift is not free

For (E_m(r)) with (r>0), one might try to integrate all (r)
additional derivatives from (h_M) onto (g).  That would replace
(2.2) by

\[
 \det[g^{(r+j)}(x_i)].                             \tag{4.1}
\]

PF infinity does not give (4.1) a fixed sign.  Already for (m=1),
it is (g^{(r)}(x)), which must change sign for standard PF densities
such as a Gaussian.  Conversely, leaving the shift on (h_M) produces
the flag (h_M^{(r)},\ldots,h_M^{(r+m-1)}), whose extra polynomial
factor has internal zeros below (z=1).

Therefore (2.1) rigorously validates the one-wall compound picture only
at (r=0).  Any proposed formula with the exponent
(L+1-r-2m) for general (r) still requires an additional exact
factorization; it is not a direct consequence of PF infinity or of
(1.1).

The next target is to obtain such a factorization by retaining the
positive discrete Christoffel factor ((M-k)^r) before passing to the
continuous endpoint law.  That is the correct place to connect the
sharp finite window to the compound tail estimates.

Run

    python tools/check-note1950-zero-shift-andreief-flag.py
