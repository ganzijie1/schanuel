# Note 1849. The primitive content is small in the mesoscopic Smith data, but no single complementary minor proves it

## 1. Verdict

Keep the normalized endpoint matrix

\[
 C_{n,(i,j)}
 =D^n\left({(e^{2t}-1)^i\over i!}
           {(-\log(1-t))^j\over j!}\right)(0),
 \qquad 0\le i,j<D,\quad 0\le n<T,                  \tag{1.1}
\]

and let \(\Delta_T(C)\) be the gcd of its \(T\times T\) minors.  Note
1846 isolated the desired primitive-content estimate

\[
                  \log\Delta_T(C)=o(T^2\log D)       \tag{1.2}
\]

for \(T=D\lceil(\log D)^2\rceil\).

This note does not prove (1.2), but it separates two materially different
routes.

1. The obvious exchanged rectangle is not a low-height certificate.  Even
   with a fixed number of exponential layers, its logarithm has finite data
   on a \(T^2\log D\) scale and it contains large odd prime factors.
2. The gcd of all minors is dramatically smaller in every computed
   mesoscopic prefix.  For

   \[
             T=\lfloor D^{3/2}\rfloor,\qquad 4\le D\le14,          \tag{1.3}
   \]

   it is a pure power of \(2\), and its exponent is comparable in the
   tested range with \(T^2/D\), not \(T^2\log D\).

Thus the evidence supports (1.2), but only through a genuinely
multi-minor Smith/Fitting argument.  A raw large determinant and a single
small-looking complementary determinant are both insufficient.

## 2. Exact two-adic column factorization

The positive Stirling formula of Note 1846 is

\[
 C_{n,(i,j)}
 =\sum_{r=0}^n{n\choose r}2^rS(r,i)c(n-r,j).          \tag{2.1}
\]

Since \(S(r,i)=0\) for \(r<i\), every column in exponential layer \(i\)
is divisible by \(2^i\).  Define the integral matrix

\[
 B_{n,(i,j)}=2^{-i}C_{n,(i,j)},\qquad
 W_{(i,j),(i,j)}=2^i.                                \tag{2.2}
\]

Then \(C=BW\), and for every \(T\)-set \(S\),

\[
 v_2(\det C_S)=w(S)+v_2(\det B_S),\qquad
 w(S)=\sum_{(i,j)\in S}i.                            \tag{2.3}
\]

Consequently

\[
 \boxed{v_2(\Delta_T(C))
 =\min_{|S|=T}\bigl(w(S)+v_2(\det B_S)\bigr).}        \tag{2.4}
\]

This is an exact valuated-matroid formula, not an estimate.  If
\(T=qD+r\), \(0\le r<D\), the smallest possible column weight is

\[
 w_{\min}(D,T)=D{q(q-1)\over2}+rq.                   \tag{2.5}
\]

The residual term in (2.4) cannot be dropped.  For example, at
\((D,T)=(8,22)\), (2.5) gives \(20\), whereas
\(v_2(\Delta_T)=44\).  Indeed, after the visible factors \(2^i\) are
removed, the resulting matrix has rank only \(16<22\) modulo \(2\).
This is exactly the multilevel lifting phenomenon anticipated in Notes
1834 and 1843.

For an odd prime \(p\), there is no analogous forced column factor.
The first local gate is simply

\[
 p\nmid\Delta_T(C)
 \quad\Longleftrightarrow\quad
 \operatorname {rank}_{\mathbf F_p}(C\bmod p)=T.      \tag{2.6}
\]

Thus a proof of (1.2) may use different basis minors at different primes;
it need not construct one globally small determinant.

## 3. Exact mesoscopic Smith data

The full Smith forms give:

\[
\begin{array}{c|c|c|c|c}
D&T&v_2(\Delta_T)&w_{\min}&
 \log\Delta_T/(T^2\log D)\\ \hline
4&8&4&4&0.03125\\
5&11&7&7&0.02492\\
6&14&12&10&0.02368\\
7&18&24&15&0.02639\\
8&22&44&20&0.03030\\
9&27&61&27&0.02640\\
10&31&82&33&0.02569\\
11&36&120&42&0.02677\\
12&41&174&51&0.02887\\
13&46&216&60&0.02759\\
14&52&302&72&0.02933
\end{array}                                                        \tag{3.1}
\]

In every row,

\[
                         \Delta_T(C)=2^{v_2(\Delta_T)}.             \tag{3.2}
\]

The absence of odd content is not a universal proper-prefix theorem.
Near the square boundary one already finds

\[
\begin{aligned}
 \Delta_{15}(C_{4,15})&=2^{41}\,3,\\
 \Delta_{35}(C_{6,35})&=2^{300}\,3^3,\\
 \Delta_{48}(C_{7,48})&=2^{608}\,3.
\end{aligned}                                                       \tag{3.3}
\]

Hence an all-\(T<D^2\) assertion that only \(2\) occurs would be false.
Any odd-prime rank theorem must use the mesoscopic distance from the
square boundary.

Table (3.1) is exact finite evidence.  It suggests the stronger estimate

\[
                  v_2(\Delta_T)=O(T^2/D)             \tag{3.4}
\]

in the mesoscopic window, which would imply (1.2) immediately.  Neither
(3.4) nor eventual odd-prime primitivity is proved here.

## 4. Why the exchanged rectangle does not close the gate

Let

\[
 R_{I,D}=\det\bigl(C_{n,(i,j)}\bigr)_{
 0\le n<ID,\ 0\le i<I,\ 0\le j<D}.                  \tag{4.1}
\]

It is a legitimate full-row minor, so

\[
                         \Delta_{ID}(C)\mid R_{I,D}.                \tag{4.2}
\]

This gives an upper bound, but not the needed scale.  Exact values show,
for fixed \(I=2,3\),

\[
\begin{array}{c|c|c|c}
I&D&\log|R_{I,D}|/(ID)^2&
 \log|R_{I,D}|/((ID)^2\log D)\\ \hline
2&8&0.2858&0.1374\\
2&12&0.3357&0.1351\\
2&15&0.3679&0.1358\\
3&8&0.4556&0.2191\\
3&12&0.5268&0.2120\\
3&15&0.5712&0.2109
\end{array}                                                        \tag{4.3}
\]

The stabilized fourth column is consistent with a genuine
\((ID)^2\log D\) term.  Moreover these determinants contain odd primes
far larger than \(D\).  For example,

\[
\begin{aligned}
 R_{2,4}
 &=2^4\cdot3\cdot13\cdot1487,\\
 R_{3,3}
 &=2^{15}\cdot5\cdot73\cdot5807.
\end{aligned}                                                       \tag{4.4}
\]

Therefore (4.2) by itself neither removes the logarithm nor proves
odd-prime primitivity.  The small content in (3.1) comes from taking the
gcd across many arithmetically different minors.

This also explains why the tangent determinant of Note 1846 is not a
primitive lower bound.  A large chosen minor and an exchanged minor may
both live on the quadratic-logarithmic scale while their many-minor gcd is
much smaller.

## 5. The remaining theorem in local form

For each prime \(p\), put

\[
 \mu_p(D,T)=\min_{|S|=T}v_p(\det C_S)
           =v_p(\Delta_T(C)).                         \tag{5.1}
\]

The primitive-content gate is exactly

\[
             \sum_p\mu_p(D,T)\log p=o(T^2\log D).      \tag{5.2}
\]

The Smith evidence points to the following sufficient pair.

1. Odd-prime gate:

   \[
   \mu_p(D,T)=0\quad(p\ {\rm odd})                    \tag{5.3}
   \]

   throughout \(T=D\lceil(\log D)^2\rceil\), for all sufficiently large
   \(D\).
2. Two-adic gate:

   \[
   \mu_2(D,T)=O(T^2/D\cdot\operatorname {polylog}D).  \tag{5.4}
   \]

Together they imply (5.2).  Formula (2.4) says exactly what a multilevel
theta or Fitting proof must construct: at each lift, a basis exchange whose
extra valuation has total cost bounded by (5.4).  For odd primes, (2.6)
reduces (5.3) to a modular full-row-rank theorem.

These are local, prime-adapted claims.  Requiring one fixed minor to be a
unit at all primes is strictly stronger and is contradicted as a useful
strategy by (4.3)--(4.4).

## 6. Consequence for the proposed refutation

Suppose the true logarithmic large rectangle from Note 1846 satisfies

\[
 \log|M_{D,J}|\ge cT^2\log D-O(T^2\log J),
 \qquad J=\lceil(\log D)^2\rceil,\quad T=DJ,           \tag{6.1}
\]

for some \(c>0\), and suppose (5.3)--(5.4) hold.  Then

\[
 \log\left|{M_{D,J}\over\Delta_T(C)}\right|
 \ge cT^2\log D-o(T^2\log D),                         \tag{6.2}
\]

which rigorously disproves a uniform \(\exp(O(T^2))\) bound for primitive
maximal minors.

At present both hypotheses in this implication remain open: Note 1846
records only finite true-versus-tangent positivity for (6.1), and this note
records finite Smith evidence for (5.3)--(5.4).  Thus Schanuel is neither
proved nor disproved, and the primitive conclusion is not inferred from a
raw determinant.

## 7. Verification

Run

    python tools/check-note1849-mesoscopic-smith-content.py

The checker verifies the exact factorization (2.2)--(2.4), the minimum
weight formula, every Smith row in (3.1), the near-square odd factors in
(3.3), the modular rank defect at \((8,22)\), and the exchanged-minor
data in (4.3)--(4.4).

