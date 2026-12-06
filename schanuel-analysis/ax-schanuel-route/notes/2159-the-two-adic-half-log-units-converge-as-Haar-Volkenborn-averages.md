# Note 2159. The two-adic half-log units converge as Haar--Volkenborn averages

## 1. Normalized units

For odd \(r\in\mathbf Z_2^\times\), define
\[
S_m(r)=\sum_{\substack{1\le j<2^m\\j\ {m odd}}}{r^j\over j},
\qquad U_m(r)=2^{-m}S_m(r).                            \tag{1.1}
\]
Note 2158 proves \(U_m(r)\in\mathbf Z_2\).

## 2. Quantitative Cauchy property

Pair the level-\(m+1\) residues as \(j,j+2^m\). A second-order expansion
of the inverse denominator and the congruence
\[
r^{2^m}\equiv1\pmod{2^{m+2}}                         \tag{2.1}
\]
give
\[
S_{m+1}(r)-2S_m(r)equiv
-2^m\sum_{j<2^m,\ j\ {m odd}}
{r^j\over j(j+2^m)}pmod{2^{2m+1}}.                  \tag{2.2}
\]
Repeated pairing of the last sum gives
\[
v_2\left(\sum_{j<2^m,\ j\ {m odd}}
{r^j\over j(j+2^m)}\right)\ge m-1.                  \tag{2.3}
\]
Consequently
\[
\boxed{v_2(U_{m+1}(r)-U_m(r))\ge m-2.}               \tag{2.4}
\]
Thus \(U_m(r)\) converges to a limit \(U(r)\in\mathbf Z_2\), with
\[
v_2(U(r)-U_m(r))\ge m-2.                              \tag{2.5}
\]

## 3. Measure interpretation

On the odd 2-adic units, write \(r=\epsilon\langle r\rangle\) with
\(\epsilon\in\{\pm1\}\) and \(\langle r\rangle\in1+4\mathbf Z_2\).
Since every integration variable is odd,
\(r^x=\epsilon\exp(x\log\langle r\rangle)\) is analytic. The finite sums
are half of the normalized residue averages:
\[
U_m(r)={1\over2}\left({1\over2^{m-1}}
\sum_{j\in(\mathbf Z/2^m\mathbf Z)^\times}{r^j\over j}\right). \tag{3.1}
\]
Hence \(U(r)\) is the corresponding Haar--Volkenborn average of
\(x\mapsto r^x/x\) on \(\mathbf Z_2^\times\).

## 4. Remaining analytic interpolation lemma

Convergence alone is not enough for TUNC: replacing \(U_m\) by its limit
has error of valuation only \(O(m)\). What suffices is the following.

**Dyadic average interpolation (DAI).** For every finite collection of odd
\(r\), the functions \(U_m(r)\) are restrictions at \(z=2^m\) of
convergent 2-adic analytic functions \(\mathcal U_r(z)\) near \(z=0\).

Under DAI, every homogeneous initial-form expression becomes an analytic
function of \(z=2^m\): the pure powers satisfy
\[
\lambda^{2^m}=exp(2^m\log\lambda)
\]
after fixing the residue class, and the coefficients are products of
\(\mathcal U_r(2^m)\). A nonzero analytic function has valuation
\(O(m)\) at \(2^m\), so valuation \(\kappa2^m\) forces an analytic identity
and then the toric Vandermonde conclusion of Note 2156.

Thus DAI is now the sole missing prime-two lemma in finite-place IDD.

Run `python tools/check-note2159-two-adic-half-log-limit.py`.

