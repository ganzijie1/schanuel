# The consecutive log-product Toeplitz machine hits a prime-block/energy barrier

Put
\[
 c=\log 2\log 3,
 \qquad T_n=(m_{i-j})_{0\leq i,j<n}
\]
as in Note 2276.  Thus `m_0=c`, and all the other moments are rational.
This note gives a rigorous asymptotic obstruction to using the *unchanged*
consecutive block `T_n` as an irrationality proof.  It is not an obstruction
to multilevel kernels or to a genuinely mixed `e+pi` kernel.

## 1. Frobenius reduction produces fixed residue blocks

Let `q>3` be prime.  If `k` is nonzero and `q` does not divide `k`, Fermat's
congruence in the explicit moment formula gives
\[
 q^2m_{qk}\equiv m_k\pmod q.                                      \tag{1}
\]
Assume temporarily that `c` is rational.  For all sufficiently large `q`,
it is `q`-integral, and the matrix `q^2T_n` is `q`-integral.  Modulo `q`, its
entries vanish unless their two indices are congruent modulo `q`; on one
residue class of size `s` the remaining block is
\[
 R_s=(r_{i-j})_{0\leq i,j<s},\qquad r_0=0,\quad r_k=m_k\;(k\ne0).  \tag{2}
\]

Exact rational calculation gives
\[
\begin{array}{c|rrrrrrrr}
s&2&3&4&5&6&7&8&9\\ \hline
\det R_s&-2/3&4/3&-15560/6561&2988991/708588&
-1190972327716253/167365651248000&
517009769499366576461/56485907296200000000&
4212754116194218533044689673521/878834858949781776000000000000&
-35278546412758822187884673667958918447/
281344332845123472556800000000000000
\end{array}
\]
and in particular every one is nonzero.  There are only finitely many bad
prime divisors in this table.

If
\[
 n/9<q\leq n/2,
\]
every nonempty residue class has size between `2` and `9`.  Consequently,
for all sufficiently large `n` and every prime in this interval, apart from
the fixed finite exceptional set, (2) is invertible.  Therefore
\[
 v_q(\det T_n)=-2n.                                                \tag{3}
\]
The prime number theorem now shows that the denominator of the nonzero
rational number `det T_n` has logarithm at least
\[
 2n\bigl(\vartheta(n/2)-\vartheta(n/9)\bigr)
 =\left(\frac79+o(1)\right)n^2.                                  \tag{4}
\]
Unlike a coefficient-height estimate, (3) is an exact valuation of the
evaluated determinant and cannot be removed by a special rational value of
`c`.

## 2. The exact archimedean equilibrium constant

The Andreief integral in Note 2276 has weighted logarithmic energy
\[
 \mathcal J(\nu)=\iint\log|x-y|\,d\nu(x)d\nu(y)
                  -\int\log x\,d\nu(x),\qquad x\in[1/6,1].        \tag{5}
\]
Write `a=1/6` and `r=sqrt(a)`.  Solving the scalar Euler--Lagrange equation
gives the probability measure
\[
 d\nu_*(x)=\frac{x+r}{2\pi x\sqrt{(x-a)(1-x)}}\,dx.               \tag{6}
\]
Indeed its Cauchy transform has the required principal value `1/(2x)`.
The elementary arcsine Fourier integrals give
\[
 \int\log x\,d\nu_*(x)=\log r,
 \qquad
 \int\log(1-x)\,d\nu_*(x)=\log\frac{1-r}{2}.                    \tag{7}
\]
The Euler--Lagrange constant evaluated at `x=1` therefore yields
\[
 \mathcal J(\nu_*)
 =\log\frac{1-r}{2}-\frac12\log r
 =\log\frac{\sqrt6-1}{2\,6^{1/4}}
 =-0.769875454895\ldots.                                         \tag{8}
\]

The usual weighted-Fekete lower-bound argument applies to the positive
Andreief integral: choose quantiles of (6), move the two endpoint points a
subexponential distance into the interval, and integrate over disjoint
small neighbourhoods.  The pushforward of `dt du/(tu)` has positive density
in the interior and only linear endpoint loss, so the neighbourhood masses
contribute `o(n^2)`.  Hence
\[
 \log|\det T_n|\geq
 \bigl(\mathcal J(\nu_*)-o(1)\bigr)n^2.                           \tag{9}
\]

There is a strict certified gap
\[
 \mathcal J(\nu_*)>-5/6>-7/9.                                   \tag{10}
\]
For example, (10)'s first inequality follows without floating point from
`sqrt(6)>2449/1000`, `6^(1/4)<1566/1000`, and the first four positive terms
of the Taylor series of `exp(5/6)`.

## 3. Consequence for the route

Under the rationality assumption, clearing the forced prime denominators in
(4) and combining with (9) produces an integer whose absolute value is at
least
\[
 \exp\left(\left(\frac79+\mathcal J(\nu_*)-o(1)\right)n^2\right),
\]
and the exponent is positive (about `0.0079023`).  Thus this determinant is
on the wrong side of the irrationality inequality by a small but rigorous
margin.  Its all-order sign/nonvanishing is useful, but further optimization
inside the same consecutive scalar kernel cannot turn the standard
denominator-clearing argument into a contradiction.

The useful design instruction is sharp: a successor only needs to recover
slightly more than `0.00791 n^2`, but it must change the arithmetic block
structure or the weighted capacity.  The live candidates are a labelled
multilevel/Ferrers construction and an exact mixed `e+pi` kernel; scalar
rescaling and mere reordering do not address (3).

Checker: `tools/check-note2298-toeplitz-prime-block-energy-barrier.py`.
