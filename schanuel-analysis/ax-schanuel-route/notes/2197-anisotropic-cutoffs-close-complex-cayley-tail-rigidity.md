# Note 2197. Anisotropic cutoffs close complex Cayley-tail rigidity

## 1. Complex scalar tail

For every complex \(x\) with \(0<|x|<1\), on the chosen branch

\[
 L=2\operatorname{artanh}x,qquad
 T_N(x)=L-2\sum_{k=0}^{N-1}\frac{x^{2k+1}}{2k+1},
\]

the same first-term argument as in Note 2184 gives

\[
 \boxed{
 T_N(x)=\frac{2x^{2N+1}}{(2N+1)(1-x^2)}
        \left(1+O_x(N^{-1})\right).}                 \tag{1.1}
\]

No reality assumption is used.  The phase rotates, but the modulus has
the fixed exponential rate \(-2\log|x|\).

## 2. Independent coordinate cutoffs

Let \(x_1,\ldots,x_s\) satisfy \(0<|x_i|<1\), choose positive real
numbers \(\lambda_i\), and put

\[
 N_i(N)=\lfloor\lambda_iN\rfloor,qquad
 T_i(N)=T_{N_i(N)}(x_i).                              \tag{2.1}
\]

For a multi-index \(\alpha\ne0\), define

\[
 W_\lambda(\alpha)
 =2\sum_i\alpha_i\lambda_i\log|x_i|^{-1}.            \tag{2.2}
\]

Equation (1.1) implies

\[
 \left|\prod_iT_i(N)^{\alpha_i}\right|
 =N^{-|\alpha|}e^{-NW_\lambda(\alpha)}
   \exp(O_{\alpha,x,\lambda}(1)).                    \tag{2.3}
\]

The bounded factor caused by the floors and complex phases cannot cancel
a strict gap between two exponential weights.

## 3. Unique-initial-form theorem

Let \(P\in\mathbf C[X_1,\ldots,X_s]\), let \(P(L)=0\), and let

\[
 \mathcal S(P,L)={\alpha\ne0:(\partial^\alpha P)(L)\ne0\}.
\]

This is finite.  If \(W_\lambda\) has a unique minimum at
\(\alpha_*\in\mathcal S(P,L)\), Taylor expansion and (2.3) give

\[
 \boxed{
 P(L_1-T_1(N),\ldots,L_s-T_s(N))\ne0
 \quad\text{for all sufficiently large }N.}          \tag{3.1}
\]

Indeed, after division by the \(\alpha_*\)-term, every other term tends
to zero exponentially.  The leading complex phase has nonzero modulus
and cannot self-cancel because the minimum contains only one index.

Consequently, exact zeros for infinitely many \(N\) force the coefficient
of every uniquely exposed initial index to vanish.

## 4. Generic weights always expose one derivative

For distinct \(\alpha,\beta\in\mathcal S(P,L)\), a tie is the proper
real hyperplane

\[
 \sum_i(\alpha_i-\beta_i)lambda_i\log|x_i|^{-1}=0.   \tag{4.1}
\]

A finite union of these hyperplanes cannot cover the positive orthant.
Thus a positive anisotropic vector \(\lambda\) with a unique minimum
always exists.  Small rational perturbations also work, so the cutoffs
may be taken with commensurable integer slopes after rescaling \(N\).

This removes the phase-separation caveat in Note 2184 for every branch
that admits Cayley coordinates \(0<|x_i|<1\).  For a general nonzero
complex algebraic base, such a local coordinate can be obtained using an
algebraic anchor \(a_i\) with

\[
 x_i=\frac{b_i-a_i}{b_i+a_i},\qquad |x_i|<1,
\]

at the cost of adjoining the fixed logarithms \(\log a_i\).  The
all-place arithmetic cost of those anchors is separate and is not claimed
to vanish here.

## 5. Effect on the main route

The geometric exit no longer requires finite exact WPR or a real-positive
specialization.  If the all-place determinant construction forces exact
zeros for an unbounded anisotropic family of cutoff vectors, (3.1)
forces a tangent derivative to vanish.  Minimal-arity descent can then
produce the translation stabilizer/weakly special locus required by the
Ax--Schanuel strategy.

The remaining obstruction is arithmetic: construct the same determinant
for the commensurable cutoff vector and prove the image-lattice bound of
Note 2196 uniformly in those slopes.

Run

```text
python tools/check-note2197-anisotropic-complex-tail.py
```

The checker verifies the complex tail asymptotic numerically at high
precision and audits generic separation for a representative finite
derivative set.
