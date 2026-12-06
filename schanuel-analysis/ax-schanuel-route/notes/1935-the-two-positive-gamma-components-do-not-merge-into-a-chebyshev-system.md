# Note 1935. The two positive Gamma components do not merge into a Chebyshev system

## 1. The exact odd-scale merger

When \(L=59N\) is odd,

\[
 S_L(x)={x(1+x^L)\over1+x}>0.
\]

With

\[
 u={1\over1+x},\qquad y={x^L\over1+x^L},
\]

the row functions obtained by conjugating the Euler operator are exactly

\[
 F_k(x)=(1-y)H_k^{(L+1)}(u)+yH_k^{(2L+1)}(u),       \tag{1.1}
\]

where the two component families are those of Note 1934.  Their
coefficient triangles are compatible: after row scaling they are the
Toeplitz matrices with symbols \((1-z)^{-L}\) and \((1-z)^{-2L}\), so
the latter is the convolution square of the former.

## 2. Nevertheless, the merged family changes orientation

Compatibility of the two coefficient triangles does not make (1.1) a
Chebyshev system.  At \(N=1\), exact rational evaluation gives

\[
 \det(F_k(x_i))_{0\le k<4}>0
 \quad\text{for}\quad
 (x_i)=\left({1\over10},{1\over2},2,10\right),       \tag{2.1}
\]

but

\[
 \det(F_k(x_i))_{0\le k<4}<0
 \quad\text{for}\quad
 (x_i)=\left({1\over10000},{1\over1000},{1\over10},{6\over5}\right).
                                                               \tag{2.2}
\]

The leading order-two and order-four Wronskians also change sign on the
positive half-line.  Thus even at odd scales, positivity of the combined
measure does not let Andreief assign one sign to every node configuration.

At the coefficient level the same obstruction appears as both-sign
maximal minors in the connection to the globally ordered low/high degree
clusters.

## 3. Corrected target: quantitative component domination

Each component separately remains strictly normal by Note 1934.  The
failure of their merger shows that the missing theorem must be
quantitative, not qualitative:

1. obtain a lower bound for the smallest biorthogonal pivot of the
   high-exponent \(c=L+1\) component;
2. bound the low-exponent component and all mixed Andreief assignments
   relative to that pivot;
3. include the rational border column through its positive \(t\)-integral;
4. exploit the exponent gap \(L=59N\), as in Note 1933, to make the total
   perturbation norm less than one.

The two separate Gamma systems and the large exponent gap survive; only
the unjustified global-Chebyshev shortcut is removed.

Run

    python tools/check-note1935-merged-gamma-counterexample.py

