# Note 1647. Near-graph counting does not give a critical exponential value measure

## 1. The proposed interface

Assume, for contradiction, that the anchored pair

\[
 \lambda=\log b,\qquad \theta=e^{\alpha\lambda}=b^\alpha
\]

lies on a fixed irreducible algebraic curve

\[
                         C:\ P(X,Y)=0.                     \tag{1.1}
\]

The proposed Pila--Wilkie input would concern algebraic points
\(\gamma=(\gamma _1,\gamma _2)\in C(\overline{\mathbf Q})\) for which

\[
                 0<|e^{\alpha\gamma _1}-\gamma _2|<e^{-V}. \tag{1.2}
\]

The desired output is not merely finiteness.  To cross the
Roy--Waldschmidt critical boundary one needs, in the notation

\[
 [\mathbf Q(\gamma):\mathbf Q]\leq D,qquad h(\gamma)\leq h,
\]

a uniform value estimate whose exponent is

\[
                         V=o(D^2h)                          \tag{1.3}
\]

in the relevant iterated limit.  Equivalently, if a near-set theorem is
written with multiplicative height \(T=e^h\) and distance
\(T^{-\mu(D)}\), it would have to supply

\[
                         \mu(D)=o(D^2),                     \tag{1.4}
\]

and it would have to exclude every nonzero residual, not just bound the
number of exceptional points.

This note audits that precise interface.  The conclusion is negative:
existing Pila--Wilkie and zero-counting theorems do not supply (1.3).

## 2. Exact Pila--Wilkie statements versus the required statement

There are three distinct results which must not be conflated.

### 2.1 Exact points on a definable graph

The bounded piece of the real or complex exponential graph is definable
in \(\mathbf R_{\rm an}\): after splitting complex coordinates into real
and imaginary parts, only restricted real analytic functions occur.  Its
positive-dimensional semialgebraic part is empty by functional
Lindemann--Weierstrass.  Pila--Wilkie and its bounded-degree extension
therefore give, for each *fixed* degree bound \(e\) and every
\(\varepsilon>0\),

\[
 \#\{q\in X^{\rm trans}(\overline{\mathbf Q}):
       [\mathbf Q(q):\mathbf Q]\leq e,\ H(q)\leq T\}
       \leq c(X,e,\varepsilon)T^\varepsilon .              \tag{2.1}
\]

This counts points lying **exactly** on the graph.  In the present problem
such a point would have both \(\gamma _1\) and
\(e^{\alpha\gamma _1}\) algebraic, which is already excluded (apart from
the trivial zero case) by Lindemann--Weierstrass.  Formula (2.1) says
nothing about a small nonzero value in (1.2).

### 2.2 Habegger's theorem for points near a definable set

Habegger's theorem is the closest available result.  For a closed set
definable in a **polynomially bounded** o-minimal structure, it counts
algebraic points of fixed degree and height at most \(T\) lying within
\(T^{-\mu}\) of the set.  If the set has empty algebraic part, then, for
each fixed \(e\) and \(\varepsilon>0\), there are constants

\[
 c=c(X,e,\varepsilon),\qquad
 \mu_0=\mu_0(X,e,\varepsilon)                              \tag{2.2}
\]

such that for \(\mu\geq\mu_0\) the number of those points is at most
\(cT^\varepsilon\).  Restricted exponential on a fixed compact box is
definable in \(\mathbf R_{\rm an}\), so the polynomial-boundedness
hypothesis is not the obstruction here.

The obstruction is the conclusion and its quantifiers:

1. \(e\) is fixed before the constants are produced;
2. the theorem gives no asymptotic estimate
   \(\mu_0(X,e,\varepsilon)=o(e^2)\);
3. it bounds the number of near points rather than proving that the set
   of near points is empty;
4. the method explicitly gives little control of the approximation
   exponent \(\mu_0\).

Putting \(T=e^h\) changes its distance threshold into

\[
                         T^{-\mu}=e^{-\mu h}.               \tag{2.3}
\]

Thus the exact missing estimate is visible: Habegger would need a
degree-uniform refinement with \(\mu_0(D,\varepsilon)=o(D^2)\), followed
by an independent argument eliminating the \(O(T^\varepsilon)\)
exceptional points.  Neither conclusion is part of the theorem.

### 2.3 Effective Pfaffian Pila--Wilkie

Effective Pfaffian versions make the constants in exact-point counting
effective in terms of the Pfaffian format.  They still count points on a
definable set.  Effectivity of the constant in (2.1) is not a lower bound
for a nonzero analytic residual, so it does not repair (2.2)--(2.3).

## 3. Why one approximant does not generate a counting contradiction

A Pila--Zannier argument normally combines a counting upper bound with a
large Galois orbit.  Here a single degree-\(D\) algebraic point has at most
\(D\) conjugates, but only the distinguished archimedean embedding is
known to satisfy (1.2).  If \(\sigma\) is another embedding, then

\[
 \sigma(e^{\alpha\gamma _1})
\]

is not defined by algebraically conjugating the transcendental analytic
value.  In particular one cannot infer

\[
 |e^{\sigma(\alpha)\sigma(\gamma _1)}-\sigma(\gamma _2)|
       \ll e^{-V}.                                         \tag{3.1}
\]

This is the same non-equivariance isolated in Note 1636.  The guaranteed
packet of near points therefore has cardinality one.  Since
\(1\leq cT^\varepsilon\), a counting upper bound cannot exclude it.

Even under the fictitious assumption that all \(D\) conjugates remained
near the graph, one would need

\[
                         D>c(D,\varepsilon)T^\varepsilon.   \tag{3.2}
\]

Habegger's theorem has degree-dependent \(c(D,\varepsilon)\), so (3.2)
does not follow in the fixed-height, \(D\to\infty\) regime needed by the
Roy--Waldschmidt criterion.

## 4. Local transversality turns near-graph approximation into ordinary
curve approximation

At the transcendental point \(p=(\lambda,\theta)\), the curve is smooth.
Assume \(P_Y(p)\ne0\) and write its local branch as \(Y=f(X)\).  Put

\[
                         g(X)=e^{\alpha X}-f(X).             \tag{4.1}
\]

Then \(g(\lambda)=0\) and

\[
 \begin{aligned}
 g'(\lambda)
 &=\alpha\theta-f'(\lambda)\\
 &=\alpha\theta+{P_X(p)\over P_Y(p)}\\
 &={({\cal D}_\alpha P)(p)\over P_Y(p)},
 \qquad {\cal D}_\alpha=\partial_X+\alpha Y\partial_Y.    \tag{4.2}
 \end{aligned}
\]

The invariant-curve classification in Note 1626 and the genericity of
\(p\) give \((\mathcal D_\alpha P)(p)\ne0\).  Hence there are local
constants \(0<c_P<C_P\) such that

\[
 c_P|x-\lambda|
 \leq |e^{\alpha x}-f(x)|
 \leq C_P|x-\lambda|.                                     \tag{4.3}
\]

Consequently an algebraic point \((\gamma _1,f(\gamma _1))\in C\)
satisfies

\[
 |e^{\alpha\gamma _1}-\gamma _2|<e^{-V}
 \quad\Longleftrightarrow_{P}\quad
 |\gamma _1-\lambda|<e^{-V}.                              \tag{4.4}
\]

The proposed near-exponential-graph problem is therefore locally the
ordinary problem of approximating one point on one algebraic curve.  The
restriction \(P(\gamma)=0\) removes one ambient coordinate but does not
square the error.  Note 1643 shows that curve geometry and height
conversion alone naturally saturate the \(D^2h\) scale.

If \((\mathcal D_\alpha P)(p)=0\), the contact order could be at least two.
But this is an additional tangency equation, not a consequence of
\(P=0\); an unbounded improvement would require unbounded contact, which
would force the algebraic branch to coincide with the exponential leaf
and is excluded by the same invariant-curve argument.

## 5. Why analytic and Pfaffian zero estimates stop at exact zeros

Khovanskii--Gabrielov, Pfaffian, and differential-equation zero estimates
bound one of the following:

* the number of exact zeros of \(g\) on a compact domain;
* the multiplicity of an exact zero;
* the number of isolated intersections between an algebraic variety and
  an analytic leaf.

In the current local problem the exact-zero information is already
optimal: (4.2) says that \(\lambda\) is a simple zero of \(g\).  A zero
count does not bound the nonzero number \(|g(\gamma _1)|\) from below.
The analytic Lojasiewicz inequality merely recovers (4.3).

To turn a zero estimate into a value estimate one must add arithmetic:
an auxiliary polynomial or interpolation determinant, coefficient-height
control, and a product-formula/Liouville lower bound.  That is precisely
the transcendence-measure machinery whose critical ledger is
\(D^2h\); the zero estimate alone does not improve its arithmetic side.

## 6. Exact missing theorem

This audit leaves a clean target.  Any near-graph route must provide at
least one genuinely new ingredient of the following kind.

1. **A value theorem:** uniformly for algebraic
   \(\gamma\in C\),

   \[
    0<|e^{\alpha\gamma _1}-\gamma _2|
       \geq \exp\{-o(D^2h)\};                              \tag{6.1}
   \]

2. **A near-Galois packet:** one near point produces more points near the
   same definable graph than the Pila--Wilkie upper bound, with constants
   uniform in \(D\);
3. **A relation-sensitive arithmetic determinant:** transversality is
   paid for arithmetically in a way that saves an unbounded factor from
   the Roy--Waldschmidt critical equality.

No cited Pila--Wilkie, near-definable-set, effective Pfaffian, or analytic
zero-counting theorem currently supplies any of these.  Thus this route
does not beat \(D^2h\); after localization it collapses to the ordinary
curve-approximation barrier already isolated in Notes 1643 and 1645.

## 7. Primary references used in this audit

* J. Pila, *Rational Points of Definable Sets and Results of
  Andre--Oort--Manin--Mumford Type*, IMRN 2009,
  https://doi.org/10.1093/imrn/rnp022.
* P. Habegger, *Diophantine Approximations on Definable Sets*, Selecta
  Math. 24 (2018), 1633--1675,
  https://arxiv.org/abs/1608.04547.
* G. Binyamini, G. O. Jones, H. Schmidt and M. E. M. Thomas, *An effective
  Pila--Wilkie theorem for sets definable using Pfaffian functions, with
  some Diophantine applications*, https://arxiv.org/abs/2301.09883.
