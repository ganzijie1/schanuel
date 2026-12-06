# Note 2052. Growing Catalan phases find one negative small-order value but no asymptotic packet

## 1. Search boundary

This note tests the direction left open by Notes 2002, 2043, and 2051:
sign laws that grow with the determinant order, rather than one fixed
global sign or independently optimized finite masks.

For each order \(n\), the exact two-channel packet was tested with:

- twenty deterministic row-feature phase laws, including bilinear,
  quadratic, Beatty, staircase, radial, and sheared laws;
- the consecutive feature set and five growing sparse/Ferrers supports;
- beta weights on fixed, \(n/3\), \(n\), and double-scale ranges;
- exact columnwise denominator clearing;
- exact determinant interpolation and division by the complete polynomial
  content.

If \(f_n\in\mathbf Z[S]\) is the resulting primitive polynomial, define

\[
 E_n={1\over n^2}\log|f_n(e+\pi)|.                    \tag{1.1}
\]

This search is strictly outside the exhaustive \(n=3,4\) box of Note 2043,
because its phase laws and supports change with \(n\).  It is still a
finite reconnaissance, not an asymptotic theorem.

## 2. One certified negative primitive value

At order \(n=3\), catalog A exhausts \(2{,}000\) constructions.  Its best
packet has

\[
\begin{gathered}
 g=1,\quad h=0,\quad C=2,\quad M=\{0,1,2\},\\
 (b_P,q_P)=(1,0),\qquad(b_D,q_D)=(0,1),
\end{gathered}
\]

and uses growing phase number \(9\), the stair-bilinear law.  Exact
integerization gives content \(4\), denominator product \(43200\), and

\[
 \boxed{f_3(S)=141-71S+8S^2.}                         \tag{2.1}
\]

Rational interval bounds for \(e\) and Machin's formula for \(\pi\) prove

\[
                 \boxed{-1<f_3(e+\pi)<0}.             \tag{2.2}
\]

Thus

\[
 E_3=-0.1179058614215\ldots<0.                        \tag{2.3}
\]

This is a genuine negative primitive energy and shows that the exact mixed
kernel can produce real cancellation after complete content reduction.
It does not prove irrationality: one isolated degree-two value cannot beat
the unknown fixed denominator of a hypothetical rational \(e+\pi\).

## 3. The same growing law does not scale

Keep the same stair-bilinear phase, consecutive nodes, and beta weights,
and continue it without reoptimization.  The primitive energies are

\[
\begin{array}{c|rrrrrrrr}
n&3&4&5&6&7&8&9&10\\ \hline
E_n&
-0.11791&0.99937&1.03250&1.19554&
1.18093&1.45030&1.41664&1.58380.
\end{array}                                           \tag{3.1}
\]

The negative value is therefore a small-order event, not evidence for an
MKAS sequence.

## 4. Best structured records and the decisive ledger

The best recorded catalog-A values at orders four through nine are

\[
\begin{array}{c|rrrrrr}
n&4&5&6&7&8&9\\ \hline
E_n&
0.38546&0.53900&0.70247&0.76560&0.89294&0.91514.
\end{array}                                           \tag{4.1}
\]

For every packet, split the primitive energy exactly as

\[
\boxed{
 E_n=E_n^{\rm analytic}
   +E_n^{\rm denominator}
   -E_n^{\rm content}.}                               \tag{4.2}
\]

For the records in (4.1), the analytic contribution is already negative:

\[
\begin{array}{c|rrrrrr}
n&4&5&6&7&8&9\\ \hline
E_n^{\rm analytic}&
-0.41721&-0.31930&-0.20960&-0.27800&-0.19718&-0.28787\\
E_n^{\rm denominator}-E_n^{\rm content}&
0.80267&0.85830&0.91208&1.04360&1.09011&1.20301.
\end{array}                                           \tag{4.3}
\]

Hence the observed failure is arithmetic, not analytic:

\[
 E_n^{\rm denominator}-E_n^{\rm content}
   >-E_n^{\rm analytic}.                              \tag{4.4}
\]

The beta denominator cost grows faster than the complete content credit in
this window and pushes every best structured record back to positive
primitive energy.

## 5. Consequence for the route

The search gives a sharper decision than another finite no-go:

1. real cancellation is demonstrably available, by (2.2);
2. the tested growing phases do not preserve it asymptotically;
3. at all optimized orders \(4\le n\le9\), the net arithmetic cost is the
   dominant obstruction.

The next effort should therefore combine the core-compatible moving-tail
family of Note 2051 with the arithmetic gains of Notes 2053--2054.  In
particular, a viable packet should preserve the known \(2^{g^2}\) core
divisor, seek additional paired-minor or Toeplitz-compound content, and use
the mod-\(p^2\) fixed block for nonvanishing.  Blind enlargement of the
phase catalog is not supported by this ledger.

No irrationality claim is made.

## 6. Reproducibility

Run

    python tools/check-note2052-growing-catalan-families.py

The checker reconstructs all recorded primitive polynomials and ledgers,
exhausts the \(n=3\) catalog, certifies (2.2) by rational interval
arithmetic, and checks the failed continuation through \(n=10\).

