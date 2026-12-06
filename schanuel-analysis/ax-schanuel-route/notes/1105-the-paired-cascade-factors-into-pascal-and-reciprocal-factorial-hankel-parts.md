# The paired cascade factors into Pascal and reciprocal-factorial Hankel parts

Status: the apparently two-dimensional all-order A_d/B_d pair-column
cascade has an exact product form in the toric variables. Its infinite
exponential part is one-variable and all of its consecutive Hankel
determinants have a closed nonzero formula. This is not yet an
identification of the actual half-wall Schur block: the triangular
directions and old-row quotient still have to be removed.

## 1. Exact product form

Put

\[
 x=tw,\qquad y=tw^2,\qquad z={w\over1+x},
 \qquad A(y)={e^y-1\over y}.
\]

For

\[
 A_d=(d,0,0),\qquad B_d=(d-2,0,1),
\]

the endpoint columns are

\[
 g_{A_d}=z^d,
 \qquad g_{B_d}=z^{d-2}(e^y-1).
\]

Since \(y=tw^2\) and \(w=z(1+x)\),

\[
 \boxed{
 t^{-1}g_{B_d}=g_{A_d}K(x,y),
 \qquad K(x,y)=(1+x)^2A(y).}                    \tag{1}
\]

Here \(x\) records a simultaneous radial/deficit shift \((1,1)\), while
\(y\) records \((1,2)\). Equation (1) is the exact migration kernel for
the paired endpoint columns after shifting \(B_d\) back by one source
degree. It is not being assumed to equal the already-quotiented rho wall
kernel.

The finite first band \(1,2,1\) and the infinite lift are separated:
the former is \((1+x)^2\); the latter is

\[
 A(y)=\sum_{m\ge0}{y^m\over(m+1)!}.             \tag{2}
\]

The polynomials \(P_q(z)\) of Note 1101 arise after pulling this product
back through \(w=z/(1-tz)\).

## 2. Reciprocal-factorial Hankel determinant

For integers \(h\ge1\) and \(r\ge0\), define

\[
 H_{h,r}=\left({1\over(r+i+j)!}\right)_{0\le i,j<h}.
\]

Then

\[
 \boxed{
 \det H_{h,r}
 =(-1)^{h(h-1)/2}
 {\displaystyle\prod_{j=0}^{h-1}j!
  \over
  \displaystyle\prod_{i=0}^{h-1}(r+h+i-1)!}\neq0.}             \tag{3}
\]

To prove (3), multiply row \(i\) by \((r+i+h-1)!\) and reverse the
columns. The resulting entry in column \(k\) is

\[
 (r+i+h-1)^{\underline{k}},
 \qquad0\le k<h,
\]

the monic falling-factorial polynomial of degree \(k\). Its determinant
is the Vandermonde on the consecutive nodes \(r+h-1+i\), namely

\[
 \prod_{0\le i<j<h}(j-i)=\prod_{j=0}^{h-1}j!.
\]

Undoing the row factors and the column reversal gives (3). Hence no
consecutive exponential-tail block can vanish in characteristic zero.

## 3. Newton filtration

After \(t=\log(1+T)\), the degree-\(m\) initial term of \(y^m\) is
\(T^m w^{2m}\). On a complete filtered initial block the change from
\(t^m\) to \(T^m\) is unitriangular with diagonal one. Hence a block
already identified with \(H_{h,r}\) retains determinant (3) in Newton
coordinates. This does not cover arbitrary non-order-ideal Ferrers
minors, where signed Stirling mixing can alter the determinant.

## 4. Remaining identification

The half-wall shell at distance \(n\) has

\[
 h_n=\left\lceil{n\over2}\right\rceil
\]

directions, exactly the size expected from a consecutive \(A(y)\)-Hankel
block. Equations (1)--(3) provide a nonzero closed candidate for the
half-wall Schur determinant of Note 1097.

What is not yet proved is the equality between that relative determinant
and \(H_{h_n,r}\). One must show that eliminating the triangular \(Z,Q\)
directions and all old rows removes the finite Pascal factor without
creating a non-order-ideal Newton correction. Once this identification is
established, (3) proves the half-wall determinant immediately.

## 5. Verification

Run

    python tools/check-reciprocal-factorial-hankel.py

The checker compares exact rational determinants with (3) over a range of
sizes and offsets. Formula (3) itself is the all-parameter
falling-factorial Vandermonde proof above.
