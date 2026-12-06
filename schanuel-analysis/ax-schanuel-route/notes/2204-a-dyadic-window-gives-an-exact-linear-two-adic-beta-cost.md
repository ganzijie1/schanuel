# Note 2204. A dyadic window gives an exact linear two-adic beta cost

## 1. The selected window

Let \(m\ge2\), let

\[
 q=2^{\lceil\log_2m\rceil},qquad j_0=q-m,            \tag{1.1}
\]

and take the \(m\) consecutive columns

\[
 j=j_0,j_0+1,\ldots,j_0+m-1                           \tag{1.2}
\]

from the width-\(2m\) symmetric-beta matrix at \(n_0=1\).  Their lcm
endpoints are

\[
 M_j=m+j=q+c,qquad0\le c<m,                          \tag{1.3}
\]

so \(q\le M_j<2q\) and \(v_2(D_{M_j})=\log_2q\).

## 2. Modulo-two reduction

Recall

\[
 B_n=-2\sum_{r=1}^n\frac{A_{r-1}A_{n-r}}r.           \tag{2.1}

\]

In \(D_{M_j}B_n/2\pmod2\), a summand survives only if
\(v_2(r)=v_2(D_{M_j})\).  Since \(r\le n\le M_j<2q\), the sole possible
index is \(r=q\).  Hence

\[
 \frac{D_{M_j}B_n}{2}
 \equiv\frac{D_{M_j}}qA_{q-1}A_{n-q}\pmod2           \tag{2.2}

\]

when \(n\ge q\), and it is zero otherwise.

Every central Delannoy number \(A_r=P_r(3)\) is odd: its Lucas reduction
at \(2\) is a product of \(A_0=A_1=1\).  Also \(D_{M_j}/q\) is odd.
For row \(i\) and the \(c\)-th selected column,

\[
 n=1+i+j_0+c=1+i+q-m+c,
\]

so (2.2) becomes

\[
 \boxed{
 \frac{D_{M_j}B_n}{2}\equiv
 \mathbf1_{i+c\ge m-1}\pmod2.}                      \tag{2.3}

\]

The matrix on the right is anti-triangular with anti-diagonal entries one.

## 3. Exact determinant valuation

Let \(M_m\) be this selected \(m\times m\) numerical minor at \(S=0\).
Every entry is even, while (2.3) has odd determinant.  Therefore

\[
 \boxed{v_2(\det M_m)=m.}                            \tag{3.1}

\]

The common coefficient content of every polynomial maximal minor divides
every integer specialization, and in particular divides \(\det M_m\).
Thus

\[
 \boxed{v_2(g_m)\le m.}                              \tag{3.2}

\]

Consequently

\[
 \frac{v_2(g_m)\log2}{m^2}\le\frac{\log2}{m}\to0.  \tag{3.3}

\]

This closes the two-primary part of RBS with a subquadratic bound, far
below Note 2168's strict margin.  Only ODBS at odd primes remains.

## 4. Verification

Run

```text
python tools/scan-note2204-beta-two-adic-smith-upper.py
```

The checker verifies the explicit anti-triangular reduction and exact
valuation (3.1) through \(m=18\), in addition to independent Smith-form
upper bounds.
