# Note 1790. The special quotient has an order-ten modular candidate

## 1. Status

Continue Note 1783 with

\[
 P_n=v_n(3)^2u_n(5)+v_n(3)v_n(5)u_n(3)
             -q\,u_n(3)^2u_n(5),\qquad q\in\mathbf Q,
\]

and

\[
 G(y)=P(x)+P\left({x\over x-1}\right),\qquad
 y={x^2\over x-1}.
\]

This note gives a reproducible high-confidence candidate, not a proved
minimal operator over \(\mathbf Q(q,y)\):

\[
\boxed{\text{candidate ODE order }10,\qquad
       \text{polynomial }y\text{-degree }46.}               \tag{1.1}
\]

Equivalently, the coefficient candidate has shift order \(46\) and
polynomial \(n\)-degree \(10\). It is stable under two primes, three
independent specializations of \(q\), and 280 held-out exact modular
rows. The normalized 517-entry kernel is identical for
\(q=2,7,12345\) modulo \(10^9+7\), suggesting that the operator
annihilates the two \(q\)-linear components separately.

The honest gap is rational reconstruction and an identity proof over
\(\mathbf Q(q)\). Finite-field fitting, however extensive, is not that
proof.

## 2. Exact quotient coefficients

The two points over \(y\) are \(x\) and \(w(x)=x/(x-1)\), since

\[
                              x^2-yx+y=0.
\]

Put \(t_n(y)=x^n+w(x)^n\). Newton's recurrence gives the exact
polynomial identities

\[
 t_0=2,\qquad t_1=y,\qquad
 t_n=y(t_{n-1}-t_{n-2}).                                  \tag{2.1}
\]

If \(G(y)=\sum_{m\ge0}g_my^m\), then

\[
                  g_m=\sum_{n=m}^{2m}P_n[y^m]t_n(y).        \tag{2.2}
\]

Thus every tested coefficient is obtained by a finite exact
calculation. The sequences \(u_n(c)\) and \(v_n(c)\) use the common
recurrence of Note 1783 with initial data

\[
 u_0=1,\quad u_1=c,\qquad v_0=0,\quad v_1=1.               \tag{2.3}
\]

No numerical inversion of \(y=x^2/(x-1)\) is involved.

## 3. The modular operator search

For a recurrence box \((r,d)\), form the exact finite-field matrix

\[
 {\cal M}_{N}(r,d)=
 \left(n^j g_{n+k}\right)_{
 0\le n<N-r,\ 0\le k\le r,\ 0\le j\le d}.                 \tag{3.1}
\]

Using \(N=900\), the first point on the low-differential-order frontier
is

\[
                         (r,d)=(46,10).                    \tag{3.2}
\]

At each of \(p=1000000007,1000000009\), 620 terms determine a
one-dimensional kernel. The resulting relation vanishes on 280 further
rows that were not used to determine it. At the first prime, the same
normalized vector works termwise for \(q=2,7,12345\); all 517
coordinates agree.

The containing boxes

\[
 (r\le45,d\le10),\qquad (r\le80,d\le9)                    \tag{3.3}
\]

have full column rank modulo \(1000000007\). Hence they contain no
relation for the \(q=2\) modular sequence. This is a genuine exact
finite-field rank statement, but it does not exclude:

* a rational operator with \(d\le9,r>80\);
* exceptional rational values of the unknown \(q\);
* a characteristic-zero obstruction to lifting the candidate kernel.

Other points on the experimentally observed order/degree tradeoff are
\((28,11),(22,12),(19,13)\). They are consistent with
desingularizations or left multiples of one underlying holonomic
module; they are not four independently certified minimal operators.

## 4. Genuine and candidate extraneous divisors

The exact algebraic equations for the six quotient candidates of
Note 1783 are

\[
\begin{aligned}
 Q_2(y)&=8y^2-88y-1,\\
 Q_4(y)&=576y^4-196992y^3+917232y^2+112752y+1.
\end{aligned}                                               \tag{4.1}
\]

The two \(b_\pm\) points are the roots of \(Q_2\); the four
\(a_\pm^2b_\pm\) points are the roots of \(Q_4\). Note 1783 proves,
independently of the operator guess, that the all-small root of \(Q_4\)
is removable and the other five roots are genuine exponent-\(1/2\)
singularities of \(G\).

Let \(L_{10}(y)\) be the coefficient of \(\theta^{10}\) in the modular
candidate. At both tested primes,

\[
 L_{10}(y)=
 Q_2(y)Q_4(y)(y-4)^5R_{35,q}(y),\qquad \deg R_{35,q}=35.   \tag{4.2}
\]

At \(p=1000000007,q=2\), the remaining polynomial factors with degrees
\(10\) and \(25\). At \(p=1000000009,q=7\), its factor degrees are
\(1,1,4,5,6,6,12\). Factor splitting across primes is expected and
does not change the total degree \(35\).

The classification that is already rigorous is:

* five roots in (4.1) are genuine exponent-\(1/2\) singularities;
* the all-small root of \(Q_4\) is removable for the distinguished
  solution \(G\).

Conditional on lifting (1.1), \(y=4\) and the roots of \(R_{35,q}\)
are extraneous singularities for the distinguished germ, because the
Hadamard singular-product theorem gives no finite singularities there.
Calling them *apparent singularities of the full operator* would be
stronger: that requires the characteristic-zero operator and its local
exponents for every solution. This note does not make that stronger
claim.

The presence of the entire rational factor \(Q_4\), including the one
removable algebraic root, is natural: an operator over \(\mathbf Q(y)\)
cannot select just one root of an irreducible quartic in its leading
coefficient.

## 5. What remains and the resource boundary

The next strict step is one of:

1. reconstruct the 517 coefficients over \(\mathbf Q\), then verify
   the relation symbolically from (2.1)--(2.3); or
2. derive the order-ten quotient module directly from the degree-eleven
   \(x\)-operator of Note 1783 and remove its rational submodule before
   scalarization.

Only after that step is it legitimate to compute indicial polynomials
at \(Q_2Q_4(y-4)R_{35,q}=0\), certify classical apparentness, and call
order ten minimal. The modular exclusions in (3.3) make order ten the
best current candidate, not a theorem.

The checker uses 900 quotient coefficients, source sequences through
index 1800, and finite-field matrices up to \(820\times810\). On the
current workspace it runs in about ten seconds. This is the current
explicit search boundary: differential degree at most nine was excluded
only through shift order eighty.

## 6. Reproducibility

Run

    python tools/check-special-quotient-operator-probe.py

It verifies (2.1)--(2.3) in the coefficient construction, the
one-dimensional \((46,10)\) kernels, 280 held-out rows at each prime,
cross-\(q\) compatibility, both empty lower boxes in (3.3), and the
factor divisibility in (4.2).
