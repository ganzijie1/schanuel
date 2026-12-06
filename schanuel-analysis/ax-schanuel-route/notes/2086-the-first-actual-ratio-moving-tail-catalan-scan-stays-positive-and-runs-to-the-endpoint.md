# Note 2086. The first actual-ratio moving-tail Catalan scan stays positive and runs to the endpoint

## 1. The family tested

Put \(S=e+\pi\) and

\[
 \Lambda_S(R)=S A(R)-B(R),\qquad
 A(R)=\sum_{j\geq0}(-1)^jR^{(j)}(1),\quad
 B(R)=\sum_{j\geq0}(-1)^jR^{(j)}(0).
\]

The exact mixed identity is

\[
 \Lambda_{e+\pi}(R)
 =\int_0^1R(x)e^x\,dx+
 4A(R)\int_0^1\frac{du}{1+u^2}.
\]

This note tests the unexcluded family isolated in Note 2051 at the first
literal Catalan ratio

\[
 (n,g,L,b,q,h,C)=(48,4,59,7,4,2,63).
\]

The matrix is the two-full-functional packet

\[
 C_{rk}(S)=
 \sum_{m<L}\Lambda_S(P_rx^m)V_{mk}
 +\sum_{m<L}\epsilon_{rm}\Lambda_S(D_rx^m)W_{mk}.
\]

On the reflected core \(0\leq r\leq2g\), one common one-jump mask is used.
On the forty tail rows, the jump position is either constant or affine in
the row index. Both orientations of the tail jump were tested. The
reflected-core orientation does not affect the determinant absolute value,
as expected from the exact reflection pairing.

## 2. Exact arithmetic before the final evaluation

Ordinary double precision is invalid here. Endpoint moments have size about
\(10^{195}\), while changing a jump near the beginning of the feature
interval changes only a much smaller prefix. In double precision all 512
initial masks literally produced the same matrix.

The corrected computation therefore does the following.

1. Every endpoint moment and beta weight is constructed exactly in
   \(\mathbf Q\).
2. Every signed prefix is summed in \(\mathbf Q\).
3. Only the final substitution \(S=e+\pi\) uses numerical arithmetic.
4. Determinants and logarithms are evaluated by 1024- or 1536-bit ball
   arithmetic; every displayed interval excludes zero.

The score is the proved sufficient score of Note 2051,

\[
 \mathcal E_{48}^{\rm core}
 =\frac1{48^2}\left(
 \log|\det C_{48}(e+\pi)|+
 \log\mathscr D_{48}-4^2\log2\right).
\]

Thus the experiment includes the complete column-denominator cost and the
proved \(2^{g^2}\) core-content credit. It assumes no conjectural content.

## 3. Results

The denominator contribution is

\[
 \frac{\log\mathscr D_{48}}{48^2}
 =1.9511579305093491007289007387\ldots.
\]

For the coarse positive-density grid

\[
 \mu\in\{0.10,0.15,0.20,0.25,0.30,0.35,0.40,0.45\},
\]

all 2048 choices of core cutoff, affine tail endpoints, and channel
orientations have positive core energy. The best value is

\[
 \mathcal E_{48}^{\rm core}
 =5.4748317682723845940\ldots,
\]

at the smallest tested constant cutoff.

An exact-cutoff scan over \(1\leq M_{\rm core},M_{\rm tail}\leq29\) finds

\[
 \boxed{
 M_{\rm core}=2,\qquad M_{\rm tail}=1\text{ or }2,\qquad
 \epsilon_{\rm tail}\mapsto-\epsilon_{\rm tail}}
\]

with

\[
 \boxed{
 \mathcal E_{48}^{\rm core}
 =5.2935720262320932143195715733\ldots>0.}
\]

A 1536-bit scan allowing the tail cutoff to vary affinely between every
pair \(1\leq M_0,M_1\leq8\) gives the same minimum. No nonconstant affine
tail improves it.

## 4. Interpretation

This is not an all-order no-go. It is one actual-ratio scale, and the
determinant family need not be monotone in scale. It does change the
priority inside the Catalan route.

The optimum runs to \(M/L\approx0\), whereas the moving-zero mechanism of
Note 2051 was designed for a fixed density

\[
 0<\mu(u)<\frac12.
\]

At fixed \(M\) and \(L\to\infty\), that moving-zero mechanism degenerates;
it cannot by itself be the desired positive-density saddle interface.
Consequently a wider search over the same one-jump law at \(N=1\) is not
useful.

The next informative tests are:

1. evaluate \(N=2,3\) only at fixed positive-density cutoffs, to determine
   whether the energy has a genuine downward scale trend;
2. replace \(1-2z^M+z^L\) by a two-jump or short Catalan phase polynomial
   with two movable interior zeros;
3. retain the common reflected-core mask, so the proved \(2^{g^2}\)
   divisor survives;
4. only after a negative real/core ledger appears, return to the
   \(p^2\) two-digit beta/Pascal theorem of Note 2060.

The exact \(e+\pi\) kernel and Catalan determinant machine therefore remain
a concrete route, but the literal affine one-jump realization has failed
its first nontrivial real-place gate.

## 5. Reproducibility

Run:

    python tools/explore-note2086-moving-tail-actual-ratios.py --arb-bits 1024

The program constructs all rational endpoint and beta data exactly and
uses ball arithmetic only after substituting \(e+\pi\).
