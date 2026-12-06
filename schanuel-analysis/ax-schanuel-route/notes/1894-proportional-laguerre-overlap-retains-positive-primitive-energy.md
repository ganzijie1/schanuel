# Note 1894. Proportional Laguerre overlap retains positive primitive energy

## 1. The normalization that must be tested

Keep the genuine Laguerre cross-block of Note 1892,

\[
 I=\{0,\ldots,n-1\},\qquad J=\{q,\ldots,q+n-1\},
 \qquad r=n-q,
\]

and put (D_{n,q}(s)=\det(sA_{I,J}-B_{I,J})).  The overlap
block has rank (r), so (s^q\mid D_{n,q}(s)).  The relevant integer
polynomial is

\[
 P_{n,r}(s)=s^{-q}D_{n,q}(s)\in\mathbf Z[s],\qquad \deg P_{n,r}=r. \tag{1.1}
\]

Its coefficient content and primitive part are

\[
 c_{n,r}=\gcd_k [s^k]P_{n,r}(s),\qquad
 \widehat P_{n,r}=P_{n,r}/c_{n,r}.                       \tag{1.2}
\]

Raw growth of (D_{n,q}(e+\pi)) is not a no-go.  The correct energy is

\[
 E_{n,r}=n^{-2}\log|\widehat P_{n,r}(e+\pi)|.            \tag{1.3}
\]

## 2. Exact construction and content

Let (t_m=L_m^{(-1)}(-1)), (C_{ia}=(i!/a!)t_{i-a}), and
(D=\operatorname{diag}((a!)^2)).  Then (C) is integral lower
unitriangular and

\[
 A=CDC^t,\qquad B=D.                                    \tag{2.1}
\]

Thus all coefficients of (1.1) are obtained by exact integer determinant
arithmetic.  Equivalently,

\[
 P_{n,r}(s)=\det(A_{I,J})\det(sI_r-K_{n,r}),             \tag{2.2}
\]

but the rational factors in (2.2) must be recombined before taking content.
In particular the content is not generally
(F_n=\prod_{j<n}(j!)^2).

Two boundary patterns hold in every computed order:

\[
 c_{n,1}=F_n,
 \qquad
 c_{n,n}=\prod_{j=0}^{n-1}(\lfloor j/2\rfloor!)^2.      \tag{2.3}
\]

The first follows from Note 1891.  The second is checked exactly through
(n=30), but an all-order Smith-form proof is still missing.  At intermediate
overlap the script computes the coefficient gcd directly, without numerical
recognition.

## 3. Exact content and primitive values

The table uses exact gcds and 220-digit evaluation at (s=e+\pi), with
(\rho=r/n).

| (n) | (\rho) | (q,r) | (\log c/n^2) | (E_{n,r}) |
|---:|---:|---:|---:|---:|
| 12 | .25 | 9,3 | 1.095433 | 0.555318 |
| 12 | .50 | 6,6 | 0.933141 | 0.841856 |
| 12 | .75 | 3,9 | 0.662832 | 0.908453 |
| 12 | 1.00 | 0,12 | 0.290290 | 0.947770 |
| 20 | .25 | 15,5 | 1.530216 | 0.663664 |
| 20 | .50 | 10,10 | 1.322777 | 1.022155 |
| 20 | .75 | 5,15 | 0.969641 | 1.137125 |
| 20 | 1.00 | 0,20 | 0.489613 | 1.157725 |
| 28 | .25 | 21,7 | 1.830110 | 0.735734 |
| 28 | .50 | 14,14 | 1.592152 | 1.143540 |
| 28 | .75 | 7,21 | 1.185341 | 1.289287 |
| 28 | 1.00 | 0,28 | 0.633201 | 1.307133 |

There is no negative primitive window.  More strongly, the data fit

\[
 E_{n,\lfloor\rho n\rfloor}
 =\left(\rho-{\rho^2\over2}\right)\log n+b(\rho)+o(1). \tag{3.1}
\]

The slopes from (n=12) to (28) are (0.213,0.356,0.450,0.424) for
(\rho=.25,.5,.75,1), compared with the predicted
(0.21875,0.375,0.46875,0.5).  At (n=28), subtracting the predicted
logarithmic term gives residuals (0.007,-0.106,-0.273,-0.359).
The last sequence has the largest finite-size correction.

This is numerical evidence, not a proof of (3.1).  Its robust implication is
that every fixed (\rho>0) appears to retain positive (n^2\log n)
primitive growth.

## 4. Exact p-adic audit

At (n=28), the exact valuations of the gcd of all coefficients are

| (\rho) | (q,r) | (v_2(c)) | (v_3(c)) | (v_5(c)) | (v_7(c)) |
|---:|---:|---:|---:|---:|---:|
| .25 | 21,7 | 607 | 286 | 128 | 84 |
| .50 | 14,14 | 542 | 252 | 114 | 70 |
| .75 | 7,21 | 423 | 197 | 89 | 56 |
| 1.00 | 0,28 | 264 | 124 | 52 | 28 |

The script prints the full integer content, its ratio to (F_n), and these
valuations.  Thus the finite-place removal is audited coefficientwise, not
estimated from the leading or constant coefficient.

## 5. Verdict

Proportional overlap creates a genuinely high-dimensional spectral factor,
but exact content removal through (n=30) does not create a small primitive
value.  Every audited proportional family has positive primitive energy,
apparently diverging as the positive logarithmic term in (3.1).

The consecutive Laguerre cross-block is therefore a strong numerical no-go
for every fixed positive overlap density.  A theorem still requires an
all-order Smith/content formula and a matching spectral asymptotic.

Run

    python tools/explore-proportional-laguerre-overlap.py \
        --exact-nmax 30 --exact-n-values 12,16,20,24,28,30 \
        --numeric-nmax 40 --precision 220

