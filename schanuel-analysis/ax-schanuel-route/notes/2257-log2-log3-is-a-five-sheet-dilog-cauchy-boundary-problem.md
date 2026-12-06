# Note 2257. \(\log2\,\log3\) is a five-sheet dilogarithmic Cauchy boundary problem

## 1. An exact dilogarithm identity

The reflection, Landen and inversion identities give

\[
 \boxed{
 \log2\log3=
 2\operatorname {Li}_2(1)
 +\operatorname {Li}_2(1/3)
 -\operatorname {Li}_2(2/3)
 +2\operatorname {Li}_2(-1/2)
 -2\operatorname {Li}_2(1/2).}                    \tag{1.1}
\]

Indeed, reflection at \(1/3\) and Landen at \(2\) first give

\[
 \log2\log3=operatorname {Li}_2(1/3)
 -\operatorname {Li}_2(2/3)-2\operatorname {Li}_2(-2)
 -\frac{\pi^2}{6},                                 \tag{1.2}
\]

and inversion at \(2\), together with
\(\operatorname {Li}_2(1/2)=\pi^2/12-(\log2)^2/2\), gives (1.1).

Set

\[
 \mathcal R=(1,1/3,2/3,-1/2,1/2),\qquad
 w=(2,1,-1,2,-2).                                  \tag{1.3}
\]

Then the target is \(c=\sum_{r\in\mathcal R}w_r\operatorname {Li}_2(r)\).

## 2. Five Cauchy sheets

For rational \(-1<r\le1\), define

\[
 I_r(i,j)=\int_0^1\int_0^1
 \frac{r\,t^is^j}{1-rts}\,dt\,ds
 =\sum_{k\ge0}\frac{r^{k+1}}{(k+i+1)(k+j+1)}.     \tag{2.1}
\]

For \(i=j\),

\[
 r^i I_r(i,i)=operatorname {Li}_2(r)
 -\sum_{l=1}^i\frac{r^l}{l^2}.                    \tag{2.2}
\]

For \(i\ne j\), put \(d=j-i\).  Partial fractions give

\[
 r^iI_r(i,j)=
 \frac{(1-r^{-d})\operatorname {Li}_1(r)
       -A_i(r)+r^{-d}A_j(r)}{d},                   \tag{2.3}
\]

where \(A_m(r)=\sum_{l=1}^m r^l/l\) and
\(\operatorname {Li}_1(r)=-\log(1-r)\).  At \(r=1\), the coefficient
\(1-r^{-d}\) is zero and the limiting expression is rational.

Now form the row-normalized five-sheet moment array

\[
 \mathcal M(i,j)=\sum_{r\in\mathcal R}w_r r^iI_r(i,j).             \tag{2.4}
\]

Its diagonal satisfies

\[
 \boxed{\mathcal M(i,i)=c-q_i,\qquad q_i\in\mathbf Q.}            \tag{2.5}
\]

Thus under the hypothetical rationality \(c\in\mathbf Q\), every
diagonal entry is rational.

## 3. Only two off-diagonal boundary constants remain

For the four nonsingular rational sheets,

\[
\begin{array}{c|c}
r&\operatorname {Li}_1(r)\\ \hline
1/3&\log3-\log2\\
2/3&\log3\\
-1/2&\log2-\log3\\
1/2&\log2
\end{array}                                        \tag{3.1}
\]

so every off-diagonal entry lies in

\[
 \mathcal M(i,j)\in
 \mathbf Q+\mathbf Q\log2+\mathbf Q\log3.         \tag{3.2}
\]

More importantly, after multiplication by \(d=j-i\), the coefficients
of both logarithms are exponential-polynomial sequences in \(d\), with
characteristic roots contained in

\[
 \boxed{\{1,3,3/2,-2,2\}.}                         \tag{3.3}
\]

Indeed (2.3) contains only \(1-r^{-d}\), and
\(r^{-1}\) runs through precisely the four nontrivial roots in (3.3).
Consequently both logarithmic boundary sequences are annihilated by the
same fifth-order rational recurrence

\[
 \boxed{
 \mathscr A(E)=
 (E-1)(E-3)(E-3/2)(E+2)(E-2).}                    \tag{3.4}
\]

Multiplying by \(2^5\) clears its coefficient denominators.  The factor
\(d\) means that its realization is a finite Weyl/finite-difference
operator rather than a bare Toeplitz shift, but it has fixed order and
fixed denominator.

## 4. Exact comparison with the Catalan determinant machine

The OpenAI Catalan construction has four essential ingredients:

1. a mixed-moment array with finitely many special boundary constants;
2. polynomial rows giving high Taylor contact and cancelling the
   unwanted boundary constant \(\zeta(2)\);
3. finite-prime digit reductions and integral column elimination;
4. a double Andréief representation with a Cauchy alternant and a strict
   real/finite-place numerical gap.

Equations (2.4)--(3.4) supply the exact analogue of item 1 and a fixed
recurrence input for item 2.  They also preserve the Cauchy form needed
for item 4, now on five rational sheets with kernels
\(r/(1-rts)\).

What is not yet transferred is decisive:

* construct a growing integer polynomial-row family that realizes
  \(\mathscr A(E)\) while leaving the diagonal \(c\)-channel full rank;
* prove odd-prime digit reductions for the five rational scales
  \(1/3,2/3,-1/2,1/2\);
* establish nonvanishing on a cofinal prime sequence;
* optimize the resulting five-sheet logarithmic energy and compare its
  exact constant with the finite-place loss.

This is a concrete Catalan-machine program for proving
\((\log2)(\log3)\notin\mathbf Q\).  Unlike the rank-two Cartesian kernel
of Note 2255, it contains a nonseparable Cauchy alternant and a finite
boundary recurrence.

## 5. Verification

Run `python tools/check-note2257-five-sheet-dilog.py`.

Primary source for the determinant architecture:
OpenAI, *Catalan's constant is irrational* (2026), Sections 2--7.

