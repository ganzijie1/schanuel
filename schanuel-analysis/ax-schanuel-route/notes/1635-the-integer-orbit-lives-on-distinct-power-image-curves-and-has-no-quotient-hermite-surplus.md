# Note 1635. The integer orbit lives on distinct power-image curves and has no quotient Hermite surplus

## 1. Question and answer

Assume the hypothetical relation

\[
 P(\lambda,\theta)=0,\qquad
 \lambda=\log\beta,\qquad
 \theta=\beta^\alpha ,
\]

where \(P\in K[X,Y]\) is irreducible,
\(\alpha,\beta\in K\), \(\alpha\notin\mathbf Q\), and

\[
 d=\deg_XP>0,\qquad e=\deg_YP>0.
\]

The integer orbit is

\[
 (n\lambda,e^{n\lambda},e^{\alpha n\lambda})
       =(n\lambda,\beta^n,\theta^n),\qquad n\geq1.       \tag{1.1}
\]

The algebraicity of \(\beta^n\) is attractive, but the relation does not
put all pairs \((n\lambda,\theta^n)\) on \(P=0\).  The \(n\)-th pair is
instead a generic point of a new power-image curve \(C_n\).  These curves
are pairwise distinct, and their defining equations have complexity
growing at least linearly with \(n\) in one of the two directions.

Consequently:

* the map \((X,Y)\mapsto(nX,Y^n)\) is not an endomorphism of the relation
  quotient;
* the exponential derivation does not descend to that quotient;
* exact Hermite conditions at different integers force distinct prime
  powers, rather than giving extra conditions on one fixed prime;
* eliminating \(\lambda\) from a nonzero value at the \(n\)-th point gives
  a polynomial in \(\theta\) whose degree is linear in \(n\);
* adjoining the algebraic coordinate \(\beta^n\) adds a linear height cost
  and does not remove the remaining transcendental coordinate.

For quadratic \(\alpha\), Roy--Waldschmidt already give a simultaneous
approximation measure for \((\lambda,\theta)\) on the exact critical
\(D^2h\) scale.  The sharp question is therefore whether the assumed
relation and its integer power images create an unbounded logarithmic
improvement over that scale.  The calculations below show that they do not.

### 1.1 The Roy--Waldschmidt critical boundary

Theorem 2.7 of Roy--Waldschmidt applies directly when \(\alpha\) is
quadratic irrational.  In the notation used here, the function

\[
 \varphi_{\rm RW}(D,h)
 =C D^2h
   \left(\frac{h+\log D}{\log h+\log D}\right)^{1/2}       \tag{1.2}
\]

is a simultaneous approximation measure for
\((\lambda,e^{\alpha\lambda})=(\lambda,\theta)\).  Thus algebraic
\((\gamma_1,\gamma_2)\) of joint degree at most \(D\) and heights at most
\(h\) satisfy

\[
 \max(|\lambda-\gamma_1|,|\theta-\gamma_2|)
       \geq \exp(-\varphi_{\rm RW}(D,h)).                  \tag{1.3}
\]

Roy--Waldschmidt Corollary 1.2 would imply transcendence degree at least
two if

\[
 \liminf_{h\to\infty}\frac1h
 \limsup_{D\to\infty}\frac{\varphi(D,h)}{D^2}=0.           \tag{1.4}
\]

But for (1.2),

\[
 \lim_{D\to\infty}
 \frac{\varphi_{\rm RW}(D,h)}{D^2h}=C,                    \tag{1.5}
\]

so the expression in (1.4) equals \(C\), not zero.  The theorem is exactly
critical, not merely off by the full degree factor appearing in the
one-variable Waldschmidt measure of Note 1622.  When \(h\gg\log D\), the
extra square-root factor is larger than one; when \(\log D\gg h\), it
tends to one.

Theorem 1.1 of the same paper explains why the boundary is natural.  If a
complex number \(\xi\) is transcendental and \(\varphi\) is an
approximation measure for it, then, for every sufficiently large fixed
\(h\),

\[
 \limsup_{D\to\infty}\frac{\varphi(D,h)}{D^2}
       \geq 10^{-7}h.                                    \tag{1.6}
\]

Proposition 1.3 transfers this obstruction, up to fixed changes
\((D,h)\mapsto(c_1D,c_2h)\), from a transcendence basis to every finite
algebraic extension.  Therefore an assumed transcendence-degree-one
relation naturally supplies simultaneous approximants at the
\(\exp(-cD^2h)\) scale.  To contradict (1.2), the relation must improve
that construction by an unbounded factor, for example

\[
 \exp\{-cD^2h L(D)\},\qquad L(D)\longrightarrow\infty,     \tag{1.7}
\]

while keeping degree \(O(D)\) and height \(O(h)\).

### 1.2 A fixed relation changes only constants

The specialization mechanism is explicit here.  Let \(\gamma\) be an
algebraic approximation to \(\theta\).  Near the generic point
\((\lambda,\theta)\), one has

\[
                         P_X(\lambda,\theta)\neq0.         \tag{1.8}
\]

Indeed, otherwise \(P_X(\lambda,\theta)=0\) would imply
\(P\mid P_X\), impossible in characteristic zero.  The implicit-function
theorem therefore gives a root \(\eta\) of

\[
                         P(\eta,\gamma)=0
\]

such that

\[
 |\eta-\lambda|\leq C_P|\gamma-\theta|.                  \tag{1.9}
\]

If \(\deg(\gamma)\leq D\) and \(h(\gamma)\leq h\), then

\[
 [\mathbf Q(\eta,\gamma):\mathbf Q]
       \leq d[K:\mathbf Q]D,\qquad
 h(\eta)\leq C_P'(h+1).                                  \tag{1.10}
\]

Thus \(P\) lifts one approximation of \(\theta\) to a simultaneous
approximation of \((\lambda,\theta)\), but only changes degree, height,
and distance by fixed constants.  It supplies no \(L(D)\) in (1.7).
This is the concrete form of Roy--Waldschmidt Proposition 1.3 for the
present curve.

### 1.3 Integer powers consume, rather than create, logarithmic gain

The same approximating pair generates algebraic proxies for the first
\(N\) orbit points:

\[
                  (n\eta,\gamma^n),\qquad 1\leq n\leq N.
\]

All of them remain in the field \(\mathbf Q(\eta,\gamma)\), but

\[
 h(n\eta)\leq h(\eta)+\log n,\qquad
 h(\gamma^n)=n h(\gamma),                                \tag{1.11}
\]

and, on a fixed neighbourhood with
\(\max(1,|\theta|,|\gamma|)\leq R\),

\[
 |\theta^n-\gamma^n|
 \leq nR^{n-1}|\theta-\gamma|.                           \tag{1.12}
\]

Put

\[
 \epsilon=\max(|\eta-\lambda|,|\gamma-\theta|),
\]

and let \(\epsilon_N\) be the maximum error among the first \(N\) orbit
pairs.  Since the packet contains \(n=1\),

\[
                         \epsilon_N\geq\epsilon.          \tag{1.13}
\]

Thus simultaneous approximation quality does not amplify at all, while
the height budget is
\(H_N=O(N(h+1)+\log N)\) and contains the exact term
\(h(\gamma^N)=Nh(\gamma)\).  In the ordinary regime where the approximant
height is comparable with the declared budget, relative to the critical
scale one has

\[
 \frac{-\log\epsilon_N}{D^2H_N}
 \ll \frac{-\log\epsilon}{D^2Nh}.                        \tag{1.14}
\]

There is no growing logarithmic advantage; for an original
\(-\log\epsilon\asymp D^2h\), the normalized efficiency decays like
\(1/N\).  If one multiplies, rather than maximizes, the \(N\) errors, the
negative logarithms add only linearly; the height and image-curve costs
below also add at least linearly, so this alternative is at best neutral.

Using independent algebraic approximants on \(C_n\) is no better.  The
equation \(P_n\) below has \(U\)-degree \(nd/\delta_n\), and its height
can contain \(n\log n\).  Lifting an approximation through \(P_n\) pays
the orbit index in algebraic degree or equation height.  Hence neither
the common-field packet nor the separate-image packet produces the
unbounded \(L(D)\) required by (1.7).

## 2. Exact power-image equation

Let \(C\) be the curve \(P(X,Y)=0\) in
\(\mathbf A^1\times\mathbf G_m\), and define

\[
 \phi_n:C\longrightarrow\mathbf A^1\times\mathbf G_m,\qquad
       (X,Y)\longmapsto(U,V)=(nX,Y^n).                  \tag{2.1}
\]

Write \(C_n=\overline{\phi_n(C)}\), let \(P_n(U,V)\) be its irreducible
equation, and put

\[
 \delta_n=[K(C):K(nX,Y^n)].
\]

Since \(K(nX,Y^n)\) contains \(K(X,Y^n)\),

\[
                 1\leq\delta_n\leq\min(n,e).           \tag{2.2}
\]

The equation can be computed without choosing an \(n\)-th root:

\[
 {\cal R}_n(U,V)
 =\operatorname {Res}_Z\!\left(n^dP(U/n,Z),Z^n-V\right).       \tag{2.3}
\]

Up to a nonzero scalar,

\[
                    {\cal R}_n=P_n^{\delta_n}.          \tag{2.4}
\]

Indeed, the resultant vanishes exactly when \(P(U/n,Z)=0\) and
\(Z^n=V\) have a common solution.  The generic number of preimages of a
point of \(C_n\) is \(\delta_n\), which gives the multiplicity in (2.4).

The two projection degrees give the exact bidegrees

\[
 \boxed{\quad
 \deg_UP_n=\frac{nd}{\delta_n},\qquad
 \deg_VP_n=\frac{e}{\delta_n}.
 \quad}                                                   \tag{2.5}
\]

Equivalently,

\[
             \deg_U{\cal R}_n=nd,\qquad
             \deg_V{\cal R}_n=e.                         \tag{2.6}
\]

After the displayed denominator clearing, a safe coefficient-height
bound is

\[
 h_1({\cal R}_n)
 \leq n\{h_1(P)+d\log n\}
      +O((n+e)\log(n+e)).                                \tag{2.7}
\]

Both the degree and the \(n\log n\) height term can be real.  For
\(P(X,Z)=X-Z\),

\[
 {\cal R}_n(U,V)=U^n-n^nV
\]

up to sign, or, before clearing denominators,

\[
                  V-(U/n)^n.
\]

Thus its \(U\)-degree is \(n\) and its logarithmic coefficient height is
\(n\log n\).

If \(P(X,Z)=Z^e-X\), then

\[
 \delta_n=\gcd(e,n),\qquad
 P_n(U,V)=U^{n/\delta_n}
          -n^{n/\delta_n}V^{e/\delta_n}                 \tag{2.8}
\]

up to a scalar.  This shows why the possible power in (2.4) must be kept,
but it does not produce compression beyond the actual covering degree.

## 3. The power images cannot be shared

The ratio of the two projection degrees is independent of
\(\delta_n\):

\[
       \frac{\deg_UP_n}{\deg_VP_n}=\frac{nd}{e}.         \tag{3.1}
\]

Therefore

\[
                       C_m=C_n\quad\Longrightarrow\quad m=n. \tag{3.2}
\]

This uses \(d,e>0\).  The omitted coordinate curves are precisely the
vertical or horizontal cases already excluded by
Lindemann--Weierstrass or Gel'fond--Schneider in Note 1626.

There is also a pointwise explanation.  Since \(\theta^n\) is
transcendental and \(\lambda\) is algebraic over \(K(\theta^n)\), the
point \((n\lambda,\theta^n)\) is a generic point of \(C_n\).  Hence, for
every \(Q\in K[U,V,V^{-1}]\),

\[
 Q(n\lambda,\theta^n)=0
 \quad\Longleftrightarrow\quad
 P_n\mid Q.                                               \tag{3.3}
\]

One numerical zero over \(K\) is therefore already an identity on the
whole image curve.  It is not one cheap scalar interpolation condition.

## 4. Why neither the power map nor the derivation descends

Let

\[
 E=K(Y)[X]/(P),\qquad
 {\cal D}=\partial_X+\alpha Y\partial_Y.                  \tag{4.1}
\]

For \({\cal D}\) to induce a derivation on \(E\), it would be necessary
that

\[
                         P\mid{\cal D}P.                  \tag{4.2}
\]

Note 1625 proves that no nonunit irreducible Laurent polynomial can satisfy
(4.2).  Thus \({\cal D}\) does not descend.  Differentiating the equality
\(P=0\) inside \(E\) is invalid: analytically,

\[
 {\cal D}P(\lambda,\theta)
 =\left.\frac{d}{dt}P(\lambda+t,\theta e^{\alpha t})
   \right|_{t=0}
\]

is the transverse derivative and is nonzero in the function field.

Likewise, the substitution \(X\mapsto nX,\ Y\mapsto Y^n\) would descend
to an endomorphism of \(E\) only if \(C_n=C\).  By (3.2), this is
impossible for \(n>1\).  The integer orbit consequently cannot be
iterated inside one fixed relation quotient.

The exact compatibility that does hold is a pullback identity:

\[
 {\cal D}_{X,Y}\bigl(Q(nX,Y^n)\bigr)
       =n({\cal D}_{U,V}Q)(nX,Y^n).                       \tag{4.3}
\]

It relates the transverse fields on two different curves; it does not
make either quotient differential.

## 5. Exact Hermite cost on the orbit

For

\[
 \Psi_Q(t)=Q(t\lambda,\theta^t)
\]

one has

\[
 \Psi_Q^{(r)}(n)
 =\lambda^r({\cal D}^rQ)(n\lambda,\theta^n).              \tag{5.1}
\]

Every \(P_n\) is again a noninvariant prime for \({\cal D}\).  Applying
the valuation lemma of Note 1625 to each \(P_n\), (3.3) gives

\[
 \boxed{\quad
 \Psi_Q^{(r)}(n)=0\ (0\leq r<T_n)
 \quad\Longleftrightarrow\quad
 P_n^{T_n}\mid Q.
 \quad}                                                   \tag{5.2}
\]

Since the \(P_n\) are pairwise distinct, conditions at a finite set
\(S\) force

\[
                       \prod_{n\in S}P_n^{T_n}\mid Q.      \tag{5.3}
\]

If \(a=\deg_UQ\) and \(b\) is its Laurent \(V\)-width, then

\[
 a\geq\sum_{n\in S}T_n\frac{nd}{\delta_n}
      \geq\frac d e\sum_{n\in S}nT_n,\qquad
 b\geq\sum_{n\in S}T_n\frac e{\delta_n}
      \geq\sum_{n\in S}T_n.                              \tag{5.4}
\]

For \(S=\{1,\ldots,N\}\) and \(T_n=T\), this is

\[
 a\geq\frac d e\,T\frac{N(N+1)}2,\qquad b\geq TN.         \tag{5.5}
\]

In the generic case \(\delta_n=1\), the sharper bounds are

\[
 a\geq dT\frac{N(N+1)}2,\qquad b\geq eTN.                 \tag{5.6}
\]

Thus the apparent \(TN\) numerical jet conditions actually consume
distinct curve factors with quadratic total \(U\)-degree.  There is no
Ferrers or Hermite surplus to export to a Gel'fond criterion.

## 6. Values, reduction denominators, degrees, and heights

Let

\[
 Q(U,V)=\sum_{0\leq i\leq a,\ 0\leq j\leq b}c_{ij}U^iV^j.
\]

The exact polynomial representing the \(r\)-th derivative at the
\(n\)-th orbit point is

\[
 A_{n,r}(X,Y)=({\cal D}^rQ)(nX,Y^n)
\]

\[
 =\sum_{i,j}c_{ij}
   \sum_{u=0}^{\min(i,r)}
   {r\choose u}(i)_u(\alpha j)^{r-u}
   n^{\,i-u}X^{i-u}Y^{nj}.                               \tag{6.1}
\]

It satisfies

\[
 \deg_XA_{n,r}\leq a,\qquad
 \deg_YA_{n,r}\leq nb,                                   \tag{6.2}
\]

\[
 h_1(A_{n,r})
 \leq h_1(Q)+a\log n+
 r\{h(\alpha)+\log(2(a+b+1))\}.                          \tag{6.3}
\]

Write

\[
 P(X,Y)=p_d(Y)X^d+\cdots+p_0(Y),\qquad
 T=\max(0,a-d+1),\qquad \Delta(Y)=p_d(Y)^T.
\]

Reduction modulo \(P\) has the form

\[
 \Delta A_{n,r}\equiv
       \sum_{k=0}^{d-1}B_{n,r,k}(Y)X^k\pmod P,            \tag{6.4}
\]

with

\[
 \deg_YB_{n,r,k}\leq nb+Te.                              \tag{6.5}
\]

A coarse coefficient bound adds only the explicit reduction cost

\[
 h_1(B_{n,r,\bullet})
 \leq h_1(A_{n,r})
 +T\{h_1(P)+\log(d+1)\}+O(\log((a+1)(b+1))).              \tag{6.6}
\]

These formulae expose two facts hidden by quotient notation:

1. powers of the leading coefficient are genuine denominators;
2. the \(Y\)-degree of an orbit value grows as \(nb\).

Allowing coefficients directly in \(K(\theta)\) can hide these costs, but
then the coefficients already depend on the transcendental target and
have no number-field height.  Such interpolation cannot enter a
product-formula or Gel'fond criterion.

## 7. Elimination at a nonzero orbit value

If \(A_{n,r}(\lambda,\theta)\neq0\), put

\[
 R_{n,r}(Y)=\operatorname {Res}_X(P(X,Y),A_{n,r}(X,Y)).
\]

Put \(a_{n,r}=\deg_XA_{n,r}\leq a\).  Then \(R_{n,r}\neq0\) and

\[
 \deg R_{n,r}\leq dnb+ea_{n,r}\leq dnb+ea,               \tag{7.1}
\]

\[
 h_1(R_{n,r})
 \leq a_{n,r}h_1(P)+d\,h_1(A_{n,r})
       +\log((d+a_{n,r})!).                               \tag{7.2}
\]

For the roots \(x_1=\lambda,x_2,\ldots,x_d\) of
\(P(X,\theta)\),

\[
 R_{n,r}(\theta)
 =p_d(\theta)^{a_{n,r}}
   \prod_{i=1}^d({\cal D}^rQ)(nx_i,\theta^n).             \tag{7.3}
\]

The selected small value is therefore accompanied by all other branches,
exactly as in Note 1620.  Multiplying packets for \(n\in S\) gives total
degree at most

\[
 db\sum_{n\in S}n+ea|S|,                                 \tag{7.4}
\]

and additive height and other-branch losses.  The orbit has not generated
many small factors at fixed elimination degree; it has paid the sum of
the orbit indices.

## 8. The algebraic coordinate does not repair the ledger

One may include the known algebraic value \(e^{n\lambda}=\beta^n\).  For

\[
 F(U,Z,V),\qquad
 {\cal L}=\partial_U+Z\partial_Z+\alpha V\partial_V,
\]

define

\[
 \Phi_F(t)=F(t\lambda,\beta^t,\theta^t).
\]

Then

\[
 \Phi_F^{(r)}(n)
 =\lambda^r({\cal L}^rF)(n\lambda,\beta^n,\theta^n).
                                                               \tag{8.1}
\]

If the degrees of \(F\) in \(U,Z,V\) are \(a,c,b\), specialization gives
a polynomial in \(X,Y\) of degrees at most \(a,nb\), but its coefficient
height contains

\[
                         cn\,h(\beta).                    \tag{8.2}
\]

More explicitly, a safe bound is

\[
 h_1(A^F_{n,r})
 \leq h_1(F)+a\log n+cn\,h(\beta)
 +r\{h(\alpha)+\log(2(a+b+c+1))\}.                        \tag{8.3}
\]

The coordinate \(\beta^n\) therefore keeps the coefficients algebraic,
which is useful, but it costs linearly in \(n\).  It neither identifies
the distinct curves \(C_n\) nor eliminates \(\theta\).

## 9. No-go conclusion

The relation \(P(\lambda,\theta)=0\) provides one generic point on one
curve.  Passing to integer multiples produces a family of distinct image
curves whose exact equations, Hermite factors, elimination degrees, and
algebraic coefficient heights all record the orbit index.

Hence the proposed quotient-orbit packet fails in two separate places:

* structurally, there is no power or differential dynamics on the fixed
  quotient \(K(Y)[X]/(P)\);
* quantitatively, moving from \(n\) to \(n+1\) adds a new prime factor and
  linear image complexity.

This is a strict no-go for extracting an excess packet merely from the
assumed relation and the identities
\(e^{n\lambda}=\beta^n,\ e^{\alpha n\lambda}=\theta^n\).
It does not exclude a future auxiliary construction with new approximate
arithmetic cancellation, but any such construction must beat the explicit
degree, denominator, height, and other-branch ledgers above.

For quadratic \(\alpha\), the exact target is now sharper than the general
one-variable comparison in Note 1634: a successful use of the relation
must turn the critical Roy--Waldschmidt scale \(D^2h\) into
\(D^2hL(D)\) approximation quality with \(L(D)\to\infty\), or improve the
measure itself to \(o(D^2h)\).  The integer power images do neither.

Primary source: D. Roy and M. Waldschmidt,
[Simultaneous Approximation and Algebraic Independence](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/xq22667638726378.pdf),
Theorem 1.1, Corollary 1.2, Proposition 1.3, and Theorem 2.7.

The checker
tools/check-integer-orbit-power-image-curves.py verifies the power-image
resultants, covering multiplicities, derivative pullback, quotient
denominators, Hermite prime powers, and aggregate degree ledgers.
