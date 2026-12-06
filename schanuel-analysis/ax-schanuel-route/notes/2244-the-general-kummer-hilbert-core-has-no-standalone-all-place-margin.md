# Note 2244. The general Kummer--Hilbert core has no standalone all-place margin

## 1. Exact archimedean square-order constant

Put \(n=\lambda r+O(1)\). From (3.2) of Note 2243 and Stirling summation,

\[
 \frac1{r^2}\log H_{r,n}(\rho)
 \longrightarrow
 (\lambda+1)\log\rho-\frac32-I(\lambda),           \tag{1.1}
\]

where

\[
 I(\lambda)=\int_0^1\int_0^1
 \log(\lambda+x+y)\,dx\,dy.                        \tag{1.2}
\]

If

\[
 F(t)=\frac{t^2}{2}\log t-\frac{3t^2}{4},
 \qquad F(0)=0,
\]

then

\[
 I(\lambda)=F(\lambda+2)-2F(\lambda+1)+F(\lambda). \tag{1.3}
\]

The term \((\lambda+1)\log\rho\) is the interval-capacity contribution;
the remaining constant is the exact Cauchy/Hilbert energy.

## 2. Raw rational clearing repays the gain

Take \(\rho=1/q\), \(q\ge2\). The entries are

\[
 a_{n+i+j}(1/q)=\frac1{q^{n+i+j+1}(n+i+j+1)}.      \tag{2.1}
\]

For column \(j\), multiply by

\[
 q^{n+r+j}L_{n+2r},
 \qquad L_N=\operatorname {lcm}(1,\ldots,N).        \tag{2.2}
\]

Every resulting entry is an integer. Therefore every nonzero cleared
minor is an integer of absolute value at least one. In particular no
correct asymptotic calculation can give a negative all-place exponent
for this standalone algebraic block.

Using \(\log L_N=N+o(N)\), the raw column-clearing contribution itself
has square-order constant

\[
 (\lambda+\tfrac32)(\log q+1),                     \tag{2.3}
\]

up to the harmless choice of a common rather than columnwise lcm. Adding
(2.3) to (1.1) is nonnegative in the representative cases and is forced
to be nonnegative after exact content is included, by the preceding
integer argument.

This is not a defect in Note 2243. It is the product formula operating on
an algebraic determinant.

## 3. Why the special log2 margin does not transfer verbatim

The \(0.1401078\ldots\) margin of Note 2212 belongs to a saturated
exterior line evaluated at the nonalgebraic period parameter \(S=\log2\),
together with its special symmetric Legendre kernel and determinantal
content. Note 2223 correctly forbids inserting that line as an isolated
block of a number-field matrix.

For the Pluecker--Kummer input, the entries are algebraic. Its Hilbert
core provides:

1. exact nonvanishing and sign;
2. an explicit quadratic analytic factor;
3. a module on which the relation border and reference collision can act.

It does **not** provide a standalone negative norm.

## 4. Correct role inside PKHA

Let \(C_{\rm Hilb}(\lambda,\rho)\) denote the cleared square-order cost of
the local Kummer block, including exact content. PKHA must prove a coupled
inequality of the form

\[
 G_{\rm label}+G_{P}
 >C_{\rm Hilb}+C_{\rm center}+C_{\rm completion},  \tag{4.1}
\]

where:

* \(G_{\rm label}\) is the reference every-selection collision margin;
* \(G_P\) is the additional cancellation forced by the shifted-Ferrers
  border of the alleged relation;
* the Hilbert pivot reservoir is shared, as in Note 2238, rather than
  adjoined as an independent determinant.

Thus the next calculation is not another standalone Hankel estimate. It
is the exact relation-aware bordered determinant comparing its leading
term with the base pivot reservoir.

## 5. Verification

Run `python tools/check-note2244-hilbert-constant.py`.
