# Note 2148. The complete generalized eigenspace does not reach the Weyl relation wall

## 1. Exact dimension comparison

At one fixed center, logarithmic jets of thickness at most \(r\) give
functions
\[
q(h)e^{sh\cdot L},\qquad \deg q\le r.                  \tag{1.1}
\]
The polynomial factors form a space of dimension
\[
R_r={n+r\choose n}.                                    \tag{1.2}
\]

By Note 2147 this space is annihilated by
\(\mathscr P_s^{r+1}\).  If \(P\) has degree \(d\ge1\), the leading
monomial of the characteristic ideal has degree
\[
D_r=(r+1)d\ge r+1.                                    \tag{1.3}
\]
Hence every monomial of total degree at most \(r\) is standard modulo
\((P^{r+1})\).

## 2. No generic collision gain

Let \(W_{\rm amb}(M)\) be the minimum sum of degrees of \(M\) distinct
monomials in \(n\) variables, and let \(W_{P,r}(M)\) be the corresponding
minimum restricted to standard monomials modulo \((P^{r+1})\).

**Theorem 2.1.** For every \(M\le R_r\),
\[
\boxed{W_{P,r}(M)=W_{\rm amb}(M).}                    \tag{2.1}
\]

Indeed, the first \(R_r\) ambient monomials are exactly those of degree at
most \(r\), and (1.3) shows that all of them remain standard.  Thus the
relation wall begins strictly after the complete degree-\(r\) generalized
eigenspace has already been accommodated.

This is stronger than saying that growing thickness spoils an asymptotic
constant: for the natural complete jet packet, the Weyl relation gives
**no improvement at all** to the first generic Taylor collision weight.

## 3. Consequence for WPR

The nonlinear Weyl identity must not be used to replace the labelled
center-variable collision lemma of arXiv:2611.39117.  That lemma remains the
global analytic smallness engine, with its proved constant
\(c_0=\log2/8\) and groups \((\mu,a)\).

The surviving use of the polynomial relation is more local:

1. select the structured multiplier columns \(X^\beta P\);
2. use commutators to obtain the Ferrers tangent determinant of
   Notes 2133--2134;
3. force that finite structured factor into the global algebraic minor by
   the kernel-adapted completion of Notes 2136--2137;
4. retain the reference paper's ordinary labelled collision estimate on
   the complementary determinant.

The hoped-for gain is therefore a repeated **Ferrers factor density**, not
a new quotient-Hilbert collision exponent.  The next quantitative question
is how many disjoint Ferrers blocks can be prescribed without losing
surjectivity, and whether their tangent savings exceed the one-time
Pluecker completion costs.

This note closes the naive thin-slice replacement route but leaves the
factor-density route open.

Run `python tools/check-note2148-relation-wall.py`.

