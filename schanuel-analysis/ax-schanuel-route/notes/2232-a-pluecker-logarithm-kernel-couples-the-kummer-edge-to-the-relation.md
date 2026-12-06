# Note 2232. A Pluecker logarithm kernel couples the Kummer edge to the relation

## 1. Normalize the signs once

Replace any \(a_i<1\) by \(a_i^{-1}\), and make the corresponding sign
change in the alleged polynomial relation. Thus assume \(a_i>1\). For
the fixed-step edge of Note 2231, orient its two endpoints \(c_0,c_1\)
so that at the embedding under consideration

\[
 \frac{\sigma(b_{c_1,i})}{\sigma(b_{c_0,i})}
 =x_i:=a_i^{-|A|}\in(0,1).                         \tag{1.1}
\]

Write \(E_{c,h}=\sigma(b_c)^h\) for the pure center factor of the column
with frequency \(h\in\mathbf Z_{\ge0}^n\). Fix a base frequency \(h\)
and let \(e_i\) now denote the \(i\)-th coordinate frequency vector (not
the tuple-relation vector of Note 2231). Define

\[
 V_i=E_{c_0,h+e_i}E_{c_1,h},\qquad
 U_i=E_{c_0,h}E_{c_1,h+e_i},\qquad D_i=U_i-V_i.    \tag{1.2}
\]

Then \(D_i\) is a signed \(2\times2\) Pluecker coordinate of the two
center rows and adjacent frequency columns, while \(U_i,V_i\) are its
two diagonal monomials. Direct cancellation gives the exact identity

\[
 \boxed{\frac{D_i}{V_i}=x_i-1=a_i^{-|A|}-1.}       \tag{1.3}
\]

This identity uses entries of the existing algebraic matrix; no logarithm
is inserted as a coefficient.

## 2. Homogeneous truncated logarithm

For \(N\ge1\), put

\[
 \Lambda_N(D,V)=
 \sum_{l=1}^N\frac{(-1)^{l+1}}{l}D^lV^{N-l}.       \tag{2.1}
\]

It is homogeneous of degree \(N\), and (1.3) gives

\[
 \frac{\Lambda_N(D_i,V_i)}{V_i^N}
 =G_N(x_i-1)\longrightarrow\log x_i=-|A|L_i.       \tag{2.2}
\]

The error is explicit:

\[
 \left|G_N(x_i-1)+|A|L_i\right|
 \le\frac{(1-x_i)^{N+1}}{(N+1)x_i}.                \tag{2.3}
\]

Only the lcm of \(1,\ldots,N\) is needed to clear the new rational
coefficients. Since \(N\) will be fixed before the outer interpolation
parameter \(H\), this is a fixed packet cost.

## 3. Insert an arbitrary alleged relation without division

Let \(P\in\overline{\mathbf Q}[X_1,\ldots,X_n]\) have degree at most
\(d\), and suppose \(P(L)=0\). Choose an independent truncation order
\(N_i\) for each coordinate and set

\[
 W_i=V_i^{N_i},\qquad Z_i=-\Lambda_{N_i}(D_i,V_i),\qquad
 \Omega=\prod_iW_i,qquad
 T_i=Z_i\prod_{j\ne i}W_j.                          \tag{3.1}
\]

If

\[
 P^{\rm h}(S,T)=
 \sum_{\beta}p_\beta S^{d-|\beta|}T^\beta          \tag{3.2}
\]

is the degree-\(d\) homogenization, define the Pluecker--Veronese
relation coordinate

\[
 \boxed{\mathcal R_{\mathbf N}=P^{\rm h}(|A|\Omega,T_1,\ldots,T_n).} \tag{3.3}
\]

Everything in (3.3) is a polynomial in algebraic entries of the reference
matrix. Moreover

\[
 \frac{\mathcal R_{\mathbf N}}{(|A|\Omega)^d}
 =P\left(-\frac{G_{N_1}(x_1-1)}{|A|},\ldots,
         -\frac{G_{N_n}(x_n-1)}{|A|}\right),        \tag{3.4}
\]

so \(P(L)=0\) and (2.3) imply

\[
 \left|\frac{\mathcal R_{\mathbf N}}{(|A|\Omega)^d}\right|
 \le C_P\max_i\frac{(1-x_i)^{N_i+1}}{(N_i+1)x_i}. \tag{3.5}
\]

This is the required exact mixed kernel: its small normalized value is
caused by the alleged relation, while its unnormalized value is an
algebraic Pluecker polynomial in the original center matrix.

The independent orders also guarantee nonvanishing. Each sequence
\(-G_N(x_i-1)/|A|\) is infinite and injective. The Cartesian avoidance
lemma of Note 2229 therefore lets us choose every \(N_i\) beyond an
arbitrary prescribed cutoff while keeping the value in (3.4) nonzero.
Thus \(\mathcal R_{\mathbf N}\ne0\) and its normalized absolute value can
simultaneously be made arbitrarily small.

## 4. Why this evades the isolated-block no-go

The beta block ruled out in Note 2223 was an independent determinant
whose entries contained \(\log2\). Here the logarithmic approximation is
formed from cross minors of the same center rows and adjacent frequency
columns that carry the reference collision estimate. Equation (3.3) is
therefore a coordinate in a fixed exterior--symmetric (Pluecker--
Veronese) representation of the original algebraic matrix, not a
transcendental direct summand.

For fixed \(P\), first choose \(\mathbf N\) so that (3.5) has the desired strict
constant, then choose the tuple/interpolation parameters, and finally let
\(H\to\infty\). The representation degree may be enormous but is
fixed with respect to \(H\).

## 5. The remaining determinant theorem

What remains is a representation-theoretic occupancy statement (PVOC):
in a complete Pluecker--Veronese packet of the reference matrix, every
nonzero selected top coordinate must contain either

1. the ordinary labelled-collision gain of Lemma 12.2, or
2. a positive density of relation coordinates \(\mathcal R_N\).

The packet must be completed over the algebraic integers with determinant
cost \(o(M_HH)\) after its fixed degree is declared. Full exterior and
symmetric powers preserve rank, so nonvanishing is available abstractly;
PVOC is the missing quantitative statement forcing the small coordinate
into every relevant top minor.

## 6. Verification

Run `python tools/check-note2232-pluecker-log-kernel.py`.
