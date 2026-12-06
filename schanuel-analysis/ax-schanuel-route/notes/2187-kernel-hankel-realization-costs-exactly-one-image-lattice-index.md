# Note 2187. Kernel Hankel realization costs exactly one image-lattice index

## 1. The image lattice

Retain the nested setup of Note 2186 over (mathbf Z).  Let

\[
 \Lambda_1=\ker(A_\theta:\mathbf Z^M\to\mathbf Z^k),
 \qquad
 \phi=A_H|_{\Lambda_1}:\Lambda_1\to\mathbf Z^m,       \tag{1.1}
\]

and assume (phi) has rank (m).  Its image is a full lattice

\[
 L=\phi(\Lambda_1)\subset\mathbf Z^m,                 \tag{1.2}
\]

of index

\[
 J=[\mathbf Z^m:L].                                   \tag{1.3}
\]

Choose any oriented basis of (L), and put its vectors into an integer
matrix (S\in M_m(\mathbf Z)).  Then

\[
 |\det S|=J.                                          \tag{1.4}
\]

## 2. Every integral Hankel block is realizable after one left multiplier

Let (H\in M_m(\mathbf Z)) be the desired cleared product-moment Hankel
matrix.  Every column of (SH) is an integer combination of the basis
columns of (S), hence belongs to (L).  Therefore there are
(h_1,\ldots,h_m\in\Lambda_1) with

\[
 (\phi(h_1),\ldots,\phi(h_m))=SH.                    \tag{2.1}
\]

The second prescribed block in Note 2186 can thus be chosen as (SH), and

\[
 \boxed{\det(SH)=\pm J\det H.}                       \tag{2.2}
\]

The image-lattice obstruction is paid once.  Multiplying every Hankel
column by the scalar (J) would give the much worse and unnecessary cost
(J^m).

Because the full selected minor is block lower triangular, the off-block
coordinates of the chosen preimages (h_j) do not enter its determinant.
They affect neither the Ferrers factor nor the Hankel Andreief bound.

## 3. Exact determinantal-divisor formula

Let

\[
 B=\begin{pmatrix}A_\theta\\A_H\end{pmatrix}.         \tag{3.1}
\]

Note 2163's cokernel sequence gives

\[
 \boxed{
 \Delta_{k+m}(B)=\Delta_k(A_\theta)\,J.}             \tag{3.2}
\]

Equivalently,

\[
 \boxed{J={\Delta_{k+m}(A_\theta,A_H)
                 \over\Delta_k(A_\theta)}.}          \tag{3.3}
\]

Thus KHR does not require construction of a specially shaped Smith basis.
Its entire finite-place cost is the already intrinsic second determinantal
divisor.

## 4. Sharp quantitative gate

Let the primitive product-Hankel block satisfy Note 2168's bound

\[
 \log|\det H(L)|\le-\ell\mu(\lambda)m^2+o(m^2).       \tag{4.1}
\]

Replacing it by the realizable block (SH) changes this to

\[
 \log|\det(SH)(L)|
 \le-\ell\mu(\lambda)m^2+\log J+o(m^2).              \tag{4.2}
\]

Therefore the exact KHR threshold is

\[
 \boxed{
 \limsup_{m\to\infty}{\log J\over m^2}
 <\ell\mu(\lambda).}                                 \tag{4.3}
\]

In particular, (J=\exp(o(m^2))) is sufficient, but not necessary.  At
(lambda=0,ell=1), the available budget is

\[
 \mu_0=0.262747174\ldots.                             \tag{4.4}
\]

This is the first exact numerical gate for FKHRP.

## 5. Remaining arithmetic computation

The next object to compute is not a growing family of kernel vectors but
the single quotient (3.3) for the actual combined theta--Hankel row map.
Prime by prime,

\[
 v_p(J)=v_p\Delta_{k+m}(A_\theta,A_H)
        -v_p\Delta_k(A_\theta).                      \tag{5.1}
\]

At primes belonging only to the Cayley odd lcm, Note 2172 gives the
relevant Cauchy maximal minors explicitly.  At primes dividing the tangent
denominator (Q_\tau), Notes 2174 and 2176 show that a separable theta
block contributes no hidden divisor.  Hence the prime sum naturally splits
into the already explicit Cayley/Cauchy part and a cross-prime term.

The remaining theorem is a bound for that cross-prime term below (4.3).
No further geometry-of-numbers loss is present.

Run

    python tools/check-note2187-image-lattice-hankel.py

