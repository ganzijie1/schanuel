# Note 1826. The affine saturation index has a fast EGF recurrence but no proved asymptotic

## 1. The test problem

Use the endpoint pair from Note 1822,

\[
 U(t)=e^{2t}-1,\qquad V(t)=-\log(1-t),
\]

and the model unit

\[
 p(t)=2-e^{2t}=1-U(t),\qquad B=1.                    \tag{1.1}
\]

For the square rectangle

\[
 \mathcal H_d=
 \operatorname {span}_{\mathbf Z}\{U^iV^j:0\le i,j\le d\},
 \qquad N=(d+1)^2,
\]

let \(M_d\) be the \(N\times N\) ordinary-derivative jet matrix of
\(pU^iV^j\) in orders \(0,\ldots,N-1\).  Put

\[
 b=(1,0,\ldots,0)^{\mathsf T}.
\]

The affine saturation index is

\[
 c_d=\min\{c\ge1:\;c\,b\in M_d\mathbf Z^N\}.          \tag{1.2}
\]

Equivalently, \(c_d\) is the smallest positive coefficient of \(B\) for
which an integral \(H\) can make

\[
 c+p(t)H(U(t),V(t))
\]

vanish through order \(N-1\).

This note gives a fast exact recurrence, a Smith/Cramer formula, exact
values through \(d=4\), and finite data through \(d=6\).  It does not prove
an infinite family of prime divisors or an asymptotic lower bound.

There is also an essential scope warning.  Formula (1.1) comes from
\(P(X,Y)=2-X\), but

\[
 P(e,\log2)=2-e\ne0.
\]

Thus this model cannot itself be used under the hypothetical endpoint
relation.  It is a stress test for any proposed uniform saturation theorem,
not evidence for a relation at \((e,\log2)\).

## 2. Exponential-generating-function recurrence

Represent an analytic germ \(f\) by its derivative vector

\[
 \mathbf f=(f^{(0)}(0),f^{(1)}(0),\ldots,f^{(N-1)}(0)).
\]

Products are computed by the binomial convolution

\[
 (\mathbf a\star\mathbf b)_n
 =\sum_{k=0}^n\binom nk a_kb_{n-k}.                  \tag{2.1}
\]

The three input vectors are explicitly

\[
 \begin{aligned}
 \mathbf u_0&=0,& \mathbf u_n&=2^n &&(n\ge1),\\
 \mathbf v_0&=0,& \mathbf v_n&=(n-1)! &&(n\ge1),\\
 \mathbf p_0&=1,& \mathbf p_n&=-2^n &&(n\ge1).
 \end{aligned}                                      \tag{2.2}
\]

Starting with \(\mathbf 1=(1,0,\ldots)\), recursively form

\[
 \mathbf u^{\star i},\qquad \mathbf v^{\star j},
\]

and set

\[
 (M_d)_{n,(i,j)}
 =\left(\mathbf p\star\mathbf u^{\star i}
 \star\mathbf v^{\star j}\right)_n.                 \tag{2.3}
\]

Equations (2.1)--(2.3) are an exact integer recurrence.  They avoid
symbolic series expansion and construct \(M_d\) in polynomially many
integer operations for any fixed truncation \(N\).

Multiplication by \(p(0)=1\) is a unimodular lower-triangular operation on
the derivative-jet lattice.  Hence one may equivalently view (1.2) as the
denominator needed to approximate \(1/p\) by the rectangle
\(\{U^iV^j\}\).  This removes \(p\) from the rank question, but not from
the affine target vector.

## 3. Exact Cramer and Smith formulas

Assume \(\det M_d\ne0\), as verified in all computed cases.  Let
\(M_{d,k}\) be obtained by replacing column \(k\) of \(M_d\) by \(b\).
Cramer's rule gives

\[
 M_d^{-1}b=
 \left(\frac{\det M_{d,1}}{\det M_d},\ldots,
 \frac{\det M_{d,N}}{\det M_d}\right)^{\mathsf T}.    \tag{3.1}
\]

Therefore

\[
 c_d=
 \frac{|\det M_d|}
 {\gcd\bigl(\det M_d,\det M_{d,1},\ldots,\det M_{d,N}\bigr)}. \tag{3.2}
\]

It is also the least common multiple of the denominators of the entries
of \(M_d^{-1}b\).  Formula (3.2) is the affine Smith invariant: if

\[
 M_d=LDR
\]

is a Smith decomposition with unimodular \(L,R\), then \(c_d\) is the
order of the class of \(b\) in
\(\mathbf Z^N/M_d\mathbf Z^N\), obtained coordinatewise from
\(L^{-1}b\) and the diagonal entries of \(D\).

For a prime \(\ell\),

\[
 v_\ell(c_d)=
 v_\ell(\det M_d)-
 \min\left\{v_\ell(\det M_d),
 \min_kv_\ell(\det M_{d,k})\right\}.                 \tag{3.3}
\]

This is the exact \(p\)-adic test.

There is a useful but one-sided mod-\(\ell\) shortcut.  If

\[
 \operatorname {rank}_{\mathbf F_\ell}[M_d\mid b]
 >
 \operatorname {rank}_{\mathbf F_\ell}M_d,           \tag{3.4}
\]

then \(\ell\mid c_d\).  The converse is false: both ranks may agree modulo
\(\ell\), while lifting through higher powers of \(\ell\) fails.  At
\(d=4\), condition (3.4) detects \(137\), but not the genuine factors
\(2\) and \(3\).

## 4. Exact values and finite evidence

The recurrence and exact rational solve give

\[
 \begin{array}{c|c|c|c}
 d&N&c_d&\text{decimal digits}\\ \hline
 0&1&1&1\\
 1&4&1&1\\
 2&9&423911&6\\
 3&16&195160300966438410006737928984812683&36
 \end{array}                                        \tag{4.1}
\]

For \(d=4\), the exact 114-digit value is

\[
 \begin{split}
 c_4={}&236512013638733369874283084167870522199107140737263103367501\\
      &591485786649618098931005245456992959681200649813656384.
 \end{split}                                        \tag{4.2}
\]

The verified partial factorizations are

\[
 \begin{aligned}
 c_2&=73\cdot5807,\\
 c_3&=13\cdot41\cdot2591\cdot31583\\
 &\qquad{}\cdot4474489330769926728401567,\\
 c_4&=2^6\cdot3\cdot137\cdot193362821\cdot C_{101},
 \end{aligned}                                      \tag{4.3}
\]

where \(C_{101}\) denotes a verified composite 101-digit cofactor, not a
claimed prime.

Exact computation further gives 288 decimal digits for \(c_5\) and 628
for \(c_6\).  The small verified factors include

\[
 3\cdot5\mid c_5,\qquad
 2^8\cdot3^2\cdot5\cdot467\cdot2531\mid c_6.         \tag{4.4}
\]

The observed values satisfy

\[
 \frac{\log c_d}{d^4}
 =0.810,\ 1.003,\ 1.020,\ 1.061,\ 1.115
 \quad(d=2,\ldots,6),                                \tag{4.5}
\]

up to the shown rounding.  This strongly suggests quartic logarithmic
height in this model.  It is finite evidence only.  The prime factors are
irregular, and no divisibility chain \(c_d\mid c_{d+1}\) is present.

## 5. What is and is not proved

The following points are rigorous.

1. Equations (2.1)--(2.3) give a computable exact recurrence for every
   \(d\).
2. Equations (3.2)--(3.3) give the exact affine saturation and its local
   valuations.
3. The values through \(d=4\), digit counts through \(d=6\), and displayed
   factors are exact finite computations.
4. At \(d=4\), the mod-\(137\) rank jump is a short certificate that
   \(137\mid c_4\).

The following are not proved.

* There is no proved infinite set of \(d\) for which \(c_d>1\).
* There is no proved lower bound \(\log c_d\gg d^4\), or even a proved
  unboundedness theorem.
* The data do not refute an asymptotic uniform theorem without an infinite
  argument.
* This \(p=2-e^{2t}\) model does not satisfy the target endpoint relation.

What it does refute is the informal inference that full rational jet
solvability should make the affine primitive coefficient harmless.
Already at \(d=4\), the minimal coefficient has 114 digits, and the
obstruction includes higher \(2\)- and \(3\)-adic lifting invisible to
first-level rank.

## 6. Consequence for Note 1822

For \(B=1\), clearing denominators replaces the endpoint \(1\) by \(c_d\).
Thus

\[
 \log L(A)\ge\log c_d.                               \tag{6.1}
\]

The finite pattern in (4.5) is consistent with the cofactor-scale warning
in Note 1822 and inconsistent with expecting a small affine coefficient
from dimension counting alone.  A usable positive theorem still needs a
special target relation whose augmented jet lattice is uniformly
saturated, or a proof that its affine index has logarithm \(O(N)\) with a
small leading constant.

## 7. Finite audit

Run:

    python tools/check-affine-saturation-egf-recurrence.py

The checker constructs the matrices using (2.1), verifies exact
\(c_d\) through \(d=4\), checks the digit counts and small factors at
\(d=5,6\), and certifies the mod-\(137\) rank jump.  It also checks that
the mod-\(2\) ranks agree at \(d=4\), despite \(2^6\mid c_4\), demonstrating
why rank modulo one prime power is only a sufficient test.
