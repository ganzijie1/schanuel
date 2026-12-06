# Note 1934. Each Gamma component has a planar-network Chebyshev row system

## 1. Conjugating the Euler operator

Let

\[
 S_c(x)={x^c\over1+x},\qquad u={1\over1+x},
 \qquad \theta=x{d\over dx}.
\]

For \(C=L+c\), direct differentiation gives

\[
 S_c^{-1}(\theta+L)S_c
 =\mathscr R_C:=-u(1-u){d\over du}+C-1+u.            \tag{1.1}
\]

Define

\[
 R_m^{(C)}(u)=(\mathscr R_C)_m1,
 \qquad R_0^{(C)}=1.                                \tag{1.2}
\]

Then

\[
 (\theta+L)_mS_c=S_cR_m^{(C)}(u).                   \tag{1.3}
\]

## 2. The coefficient triangle is a positive path matrix

Write

\[
 R_m^{(C)}(u)=\sum_{d=0}^m r_{m,d}^{(C)}u^d.
\]

Since

\[
 R_{m+1}^{(C)}=(\mathscr R_C+m)R_m^{(C)},
\]

the coefficients obey

\[
 \boxed{r_{m+1,d}^{(C)}
 =(C-1+m-d)r_{m,d}^{(C)}+d\,r_{m,d-1}^{(C)}.}       \tag{2.1}
\]

The recurrence solves explicitly:

\[
 \boxed{r_{m,d}^{(C)}={m!\over(m-d)!}(C-1)_{m-d}.}   \tag{2.2}
\]

Indeed, substitution in (2.1) is immediate.  After positive row scaling,
this is the lower-triangular Toeplitz matrix with diagonal sequence

\[
 b_q={(C-1)_q\over q!},
 \qquad \sum_{q\ge0}b_qz^q=(1-z)^{-(C-1)}.           \tag{2.3}
\]

Here \(C-1\) is a positive integer, so (2.3) is a product of \(C-1\)
copies of \((1-z)^{-1}\).  The Schoenberg--Edrei criterion makes this
sequence PF\(_\infty\), hence the coefficient triangle is totally
nonnegative, with strict minors whenever the triangular source/sink
pattern is feasible.  Equivalently, (2.1) is its stay/rise planar
network.

Because the monomial evaluation kernel \((u_i^d)\) is strictly totally
positive on \(0<u_1<\cdots<u_r\), Cauchy--Binet shows that

\[
 (R_m^{(C)}(u_i))_{m,i}
\]

is strictly totally positive for increasing degree indices and increasing
positive nodes.

## 3. The binomial row packet preserves the property

The actual high rows are

\[
 H_k^{(C)}(u)
 =\sum_{\ell=0}^h\binom h\ell R_{k+\ell}^{(C)}(u),
 \qquad0\le k<g.                                    \tag{3.1}
\]

The Toeplitz Pascal connection in (3.1) is totally nonnegative and has a
strict consecutive minor.  Hence

\[
 \boxed{(H_k^{(C)}(u_i))_{k,i}
 \text{ is strictly totally positive}}              \tag{3.2}
\]

for increasing \(u_i\).  Since \(u=(1+x)^{-1}\) reverses order, the
corresponding determinant in increasing \(x_i\) has the fixed reversal
sign \((-1)^{\binom r2}\).

## 4. Componentwise continuous biorthogonality

For the adapted columns \(j\ge1\), put \(n=j-1\).  The two terms of
the finite geometric sum have \(c=1\) and \(c=L+1\), and

\[
 M_{k,n}^{(c)}
 =\int_0^\infty
 {e^{-x}x^{s+c}\over1+x}\,x^nH_k^{(L+c)}((1+x)^{-1})\,dx.  \tag{4.1}
\]

The continuous Cauchy--Binet/Andreief formula combines the fixed-sign
row determinant (3.2) with the positive Vandermonde determinant of
\(1,x,\ldots\).  Therefore every maximal minor of the \(g\)-by-\((g-1)\)
matrix in (4.1) is nonzero with its explicit row-deletion sign, for each
Gamma component separately.

This proves componentwise normality of all ordinary adapted columns.  It
does **not** yet prove normality of their sum or difference: mixed
Andreief terms use different values of \(C\), and ordinary sums of TP
matrices need not be TP.  The rational border column \(j=0\) is also not
covered by (4.1).  These are now the two exact remaining high-packet
gates.

Run

    python tools/check-note1934-gamma-component-chebyshev.py
