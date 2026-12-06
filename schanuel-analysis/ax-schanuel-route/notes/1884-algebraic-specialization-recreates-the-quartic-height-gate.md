# Note 1884. Algebraic specialization recreates the quartic height gate

## 1. The proposed bridge

Continue with Note 1882's remainder

\[
 R(U,V)=\sum_{(i,j)\in S_{r,D}}\eta_{i,j}U^iV^j
\]

and put

\[
 q(T)=R(T^r,(1-T)^r),\qquad \delta=\deg q\le rD.          \tag{1.1}
\]

At the generic complex anchor the known quantity is (q(t)).  The proposed
bridge chooses an algebraic number (a), very close to the selected complex
value of (t), and applies the number-field product formula to (q(a)).
This note gives the complete finite-scale ledger for that bridge.

We first work over \(\mathbf Q\).  The same computation over a fixed number
field multiplies every number-field term by its fixed degree and does not
change any exponent below.  Write

\[
 H_q=\log\max_k|q_k|,
 \quad d=[\mathbf Q(a):\mathbf Q],
 \quad X=\log H(P_a),                                      \tag{1.2}
\]

where \(P_a\) is the primitive minimal polynomial of \(a\) and \(H(P_a)\)
is its naive coefficient height.

## 2. Coefficient and evaluation heights

Expansion of each normal-form monomial gives

\[
 T^{ri}(1-T)^{rj}
   =\sum_{k=0}^{rj}(-1)^k\binom{rj}{k}T^{ri+k}.
\]

Consequently, if \(H_R\) is the logarithmic maximum coefficient height of
the remainder and \(M=|S_{r,D}|\), then

\[
 \delta\le rD,\qquad
 H_q\le H_R+rD\log2+\log M.                               \tag{2.1}
\]

Mahler's elementary coefficient bound and the standard evaluation-height
inequality give

\[
 d h(a)\le X+\tfrac12\log(d+1),                            \tag{2.2}
\]

\[
 d h(q(a))\le
 B(d,X):=d\bigl(H_q+\log(\delta+1)\bigr)
 +\delta\bigl(X+\tfrac12\log(d+1)\bigr).                  \tag{2.3}
\]

If \(q(a)\ne0\), the product formula at the selected embedding implies

\[
                         -\log|q(a)|\le B(d,X).             \tag{2.4}
\]

Thus \(|q(a)|<e^{-B(d,X)}\) forces \(q(a)=0\).  Formula (2.3)
already includes every conjugate of \(a\); counting only the selected root
would omit the decisive term \(dH_q\).

## 3. Exact transfer cost from \(t\) to \(a\)

Put

\[
 S_0=-\log|q(t)|,
 \quad A=-\log|t-a|,
 \quad \rho=\max(1,|t|+1),
\]

and

\[
 \Lambda=H_q+\log(\delta(\delta+1))+\delta\log\rho.        \tag{3.1}
\]

On the segment from \(t\) to \(a\), provided \(|t-a|\le1\), the elementary
derivative estimate is

\[
 |q(a)-q(t)|\le e^{\Lambda-A}.                              \tag{3.2}
\]

Therefore the completely explicit sufficient packet is

\[
 \boxed{
 S_0>B(d,X)+\log2,
 \qquad
 A>B(d,X)+\Lambda+\log2.}                                  \tag{3.3}
\]

It forces \(q(a)=0\).  The first inequality is the selected-value budget;
the second is the algebraic-approximation budget.  A stronger Wirsing-type,
Dirichlet-type, or specially constructed approximation can improve only the
second inequality.  It cannot alter the first.

## 4. The degree barrier and the optimized no-go

One zero \(q(a)=0\) does not imply \(q=0\) unless the specialization has
more algebraic degree than the polynomial being tested.  Precisely,

\[
 d>\delta\quad\hbox{and}\quad q(a)=0
 \quad\Longrightarrow\quad q=0,                            \tag{4.1}
\]

because otherwise \(P_a\mid q\).  Since the parametrization
\(T\mapsto(T^r,(1-T)^r)\) is dominant on \(B_r\), this then gives \(R=0\)
in its coordinate ring.

Combining \(d\ge\delta+1\) with (2.3)--(3.3) yields the unavoidable
selected-place requirement

\[
 S_0>(\delta+1)H_q
      +(\delta+1)\log(\delta+1)
      +\delta X+\frac\delta2\log(\delta+2).                 \tag{4.2}
\]

In particular,

\[
                         \boxed{S_0>(\delta+1)H_q}.          \tag{4.3}
\]

Taking \(d\) larger cannot improve (4.3): the coefficient-height term is
linear in \(d\), and its minimum subject to (4.1) is attained at
\(d=\delta+1\).  Taking a minimal polynomial of larger height also cannot
help, because the term \(\delta X\) has positive sign.  Algebraic
approximation quality is therefore not the bottleneck in this ledger.

Over a fixed field \(K\) of degree \(\kappa\), use relative degree
\(e=[K(a):K]>\delta\).  The same argument has
\([K(a):\mathbf Q]=\kappa e\) and gives the still stronger leading cost
\(\kappa(\delta+1)H_q\).

## 5. The \(F_r\)-division height

The frame itself has height zero, but producing its coordinates requires
monic division by

\[
 F_r(U,V)=\operatorname {Res}_T(T^r-U,(1-T)^r-V).
\]

If a candidate \(G\) of degree at most \(D\) is divided in \(U\), at most
\(\nu=\lfloor D/r\rfloor\) elimination layers occur.  A safe coefficient
height certificate has the form

\[
 \mathcal H_R\le H_G+\nu h(F_r)+O(D\log(D+r)).              \tag{5.1}
\]

Note 1872 gives

\[
 h(F_r)=(c_B+o(1))r^2.                                     \tag{5.2}
\]

The actual remainder can occasionally have smaller coefficients, but a
uniform proof based only on the input height and monic division must reserve
(5.1).  Substituting the certified value

\[
 \mathcal H_q=\mathcal H_R+rD\log2+\log M                 \tag{5.3}
\]

for \(H_q\) in (4.3), and using \(\delta=rD\), gives

\[
 S_{\rm cert}\ge(rD+1)\mathcal H_q.                        \tag{5.4}
\]

When \(D\asymp r\) and at least one division layer is present,

\[
 \mathcal H_q=\Omega(r^2),\qquad
 S_{\rm cert}=\Omega(r^4).                                 \tag{5.5}
\]

More generally the division contribution alone is

\[
 S_{\rm cert}=\Omega(rD\,\lfloor D/r\rfloor r^2).          \tag{5.6}
\]

Thus high-degree specialization recreates, rather than removes, the
quartic balanced-window gate already seen in the orbit-frame analysis.

## 6. What remains conditionally possible

There is a precise conditional positive statement.  If one can find an
algebraic \(a\) of degree \(d>rD\), minimal-polynomial height \(X\), and
approximation exponent \(A\) satisfying both inequalities (3.3), then all
Hasse coordinates vanish and the candidate equation is exact on \(B_r\).
The criterion is rigorous and does not assume a particular approximation
theorem.

It is not a cheaper completion of the present program.  Before the quality
of the approximation is even used, the selected residual must beat
\((rD+1)H_q\); with the uniform \(F_r\)-division ledger this is quartic for
\(D\asymp r\).  No theorem that only improves \(|t-a|\) changes that
inequality.  An escape would have to avoid copying the coefficient height
over all \(d>rD\) conjugates, for example through a genuinely relative norm
whose nonselected conjugates cancel with independently certified arithmetic
data.  Ordinary algebraic specialization supplies no such cancellation.

Run

```text
python tools/check-note1884-algebraic-specialization-ledger.py
```

The checker verifies the degree and coefficient bounds, minimal-polynomial
degree barrier, exact norm/product-formula model, optimization in \(d,X\),
monic \(F_r\) division, and the quartic balanced scaling.  It does not prove
an algebraic-approximation theorem, ACE, or Schanuel's conjecture.
