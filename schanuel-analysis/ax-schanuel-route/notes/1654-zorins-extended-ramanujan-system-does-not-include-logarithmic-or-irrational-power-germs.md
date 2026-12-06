# Note 1654. Zorin's extended Ramanujan system does not include logarithmic or irrational-power germs

## 1. What is actually extended

Zorin's 2012 paper does not enlarge Ramanujan's system by adjoining a
logarithm, a modular parameter \(\tau\), or an irrational power.  Fix an odd
positive integer \(m\).  Besides the Eisenstein series

\[
 E_{2k}(q)=1-\frac{4k}{B_{2k}}
              \sum_{n\geq1}\sigma_{2k-1}(n)q^n,
\]

it adjoins the Lambert series

\[
 g_{u,v}(q)=\sum_{n\geq1}n^u\sigma_{-v}(n)q^n,
 \qquad v\leq m\text{ odd},\quad 0\leq u<v.                 \tag{1.1}
\]

Thus every added coordinate is an ordinary power series, analytic at the
cusp \(q=0\), with zero constant term and rational coefficients.  The word
"extended" refers exactly to the finite collection (1.1).

Put \(\delta=q\,d/dq\).  In the normalization \(P=E_2,Q=E_4,R=E_6\),
the first three equations are

\[
 \delta P=\frac{P^2-Q}{12},\qquad
 \delta Q=\frac{PQ-R}{3},\qquad
 \delta R=\frac{PR-Q^2}{2}.                                \tag{1.2}
\]

For odd \(v\geq3\), Zorin uses

\[
 \delta g_{u,v}=g_{u+1,v}\quad(0\leq u<v-1),\qquad
 \delta g_{v-1,v}=\frac{B_{v+1}}{2v+2}
                   \bigl(A_{v+1}(Q,R)-1\bigr),              \tag{1.3}
\]

where \(E_{v+1}=A_{v+1}(E_4,E_6)\), and for \(v=1\),

\[
                  \delta g_{0,1}=\frac{1-P}{24}.            \tag{1.4}
\]

There is no hidden \(\log q\), \(q^\alpha\), or \(\tau\) in these
coordinates.

## 2. The exact local ring and multiplicity exponent

Zorin works with

\[
 \mathcal R_m=\mathbf C[q,X_1,X_2,X_3,
       Y_{0,1},Y_{0,3},Y_{1,3},Y_{2,3},\ldots,Y_{m-1,m}],     \tag{2.1}
\]

and substitutes the analytic germ

\[
 (E_2,E_4,E_6,(g_{u,v}))\in\mathbf C[[q]]^N.               \tag{2.2}
\]

If \(r=(m+1)/2\), then the number of \(g\)-coordinates is

\[
                         1+3+\cdots+m=r^2,                  \tag{2.3}
\]

so the number of dependent-function coordinates is

\[
                              N=r^2+3.                      \tag{2.4}
\]

Theorem 2.1 states that, for every nonzero \(F\in\mathcal R_m\),

\[
 \operatorname {ord}_{q=0}F(q,E_2,E_4,E_6,(g_{u,v}))
 \leq C_m(\deg_qF+1)(\deg_{X,Y}F+1)^{r^2+3}.               \tag{2.5}
\]

The exponent is exactly the number \(N\) in (2.4), and is optimal in the
dimension-counting sense explained in Zorin's Remark 2.1.  It is not an
irrationality measure and contains no height parameter.

The proof invokes Nesterenko's conditional multiplicity lemma for a
solution \(f\in\mathbf C[[q]]^N\) of a rational polynomial differential
system.  Zorin then verifies the required stable-prime condition for the
specific derivation attached to (1.2)--(1.4).  In particular, the theorem
is not a black-box assertion for arbitrary extra solutions of arbitrary
extra equations.

## 3. Appending \(L=\log q\) and \(Y=q^\alpha\)

Formally there is no difficulty.  For algebraic irrational \(\alpha\), one
can enlarge the vector field by

\[
                         \delta L=1,\qquad \delta Y=\alpha Y. \tag{3.1}
\]

This is still a polynomial derivation over \(\overline{\mathbf Q}\).  But
the particular solution required by the anchored problem is not in the
local ring (2.2):

* \(\log q\notin\mathbf C[[q]]\) and has a logarithmic singularity at the
  cusp;
* \(q^\alpha\notin\mathbf C[[q]]\), and for irrational \(\alpha\) it is
  not in the Puiseux field
  \(\bigcup_s\mathbf C((q^{1/s}))\);
* after a finite ramification \(q=t^s\), these become
  \(s\log t\) and \(t^{s\alpha}\), so neither defect disappears;
* on the universal cover, the coordinate \(w=\log q\) sends the cusp to
  \(\Re w=-\infty\), not to a finite point supporting a
  \(\mathbf C[[w-w_0]]\)-germ to which (2.5) applies.

Therefore Zorin's Theorem 2.1 cannot be applied to the six-coordinate
curve \((q,L,Y,E_2,E_4,E_6)\), nor does his proof establish the stable-prime
hypothesis for its enlarged derivation.

The modular parameter causes the same problem.  Since
\(\tau=L/(2\pi i)\), adjoining \(\tau\) also adjoins both a logarithmic
singularity and the transcendental coefficient \((2\pi i)^{-1}\).  It is
not one of Zorin's analytic Lambert-series coordinates.

## 4. Moving the centre does not recover the arithmetic theorem

At a fixed algebraic \(b\), \(0<|b|<1\), choose local branches and put
\(t=q-b\).  Then both target functions are ordinary analytic germs:

\[
 \begin{aligned}
  \log(b+t)&=\log b+
     \sum_{n\geq1}\frac{(-1)^{n+1}}{n}\left(\frac tb\right)^n,\\
  (b+t)^\alpha&=b^\alpha
     \sum_{n\geq0}{\alpha\choose n}\left(\frac tb\right)^n. \tag{4.1}
 \end{aligned}
\]

The derivation becomes \((b+t)d/dt\), so analyticity alone is restored.
This does **not** turn (2.5) into a theorem about the enlarged germs:

1. Zorin proved the stable-prime condition for his original derivation and
   the order at the cusp, not for the derivation with the two new
   coordinates at \(t=0\).
2. Even if a new stable-ideal analysis supplied the conditional
   multiplicity lemma, the natural exponent would rise from \(N\) to
   \(N+2\), because two function coordinates were added.
3. More decisively for values, the constants in (4.1) are exactly
   \(\log b\) and \(b^\alpha\).  Hence the translated Taylor curve is not
   defined over a number field unless the desired target values are put
   into the coefficient field.

Normalizing to \(L_0=\log(q/b)\) and
\(Y_0=(q/b)^\alpha\) gives algebraic Taylor coefficients, but at \(q=b\)
one only has \((L_0,Y_0)=(0,1)\).  Recovering the desired values requires
putting the two unknown constants back into the coordinate change.  Thus
the two choices form a strict dilemma:

\[
 \begin{array}{c|c|c}
 \text{centre} & \text{analytic/arithmetic germ} & \text{target retained}\\ \hline
 q=0 & \text{fails for }\log q,q^\alpha & \text{yes}\vphantom{\Large A}\\
 q=b & \text{analytic, but constants transcendental} & \text{yes}\\
 q=b\text{ normalized} & \text{algebraic coefficients} & \text{no: }(0,1)
 \end{array}                                                     \tag{4.2}
\]

This is the exact failure assumption: Zorin's local multiplicity theorem
requires ordinary analytic germs at the chosen finite centre, while the
Nesterenko value method additionally needs an arithmetic Taylor model.
No one choice of centre supplies both requirements and retains the two
target values.

## 5. No gain against the critical \(D^2h\) barrier

The estimate (2.5) is an upper bound for a **functional vanishing order**
in terms of polynomial degrees.  It does not estimate the height of an
algebraic approximant, does not produce a small nonzero value at \(q=b\),
and does not compare that value with \(D^2h\).  Consequently it contributes
neither a negative term nor an \(o(D^2h)\) improvement to the critical
Roy--Waldschmidt ledger.

Even a hypothetical extension with the expected exponent \(N+2\) would
only prevent excessive contact of an auxiliary polynomial with the
enlarged analytic curve.  To affect the anchored problem it would still
need an arithmetic auxiliary construction giving controlled coefficient
heights and a value criterion that forces two new transcendence
directions.  Zorin explicitly presents his result as a possible input for
future arithmetic work on odd zeta values; he does not derive such a value
theorem from the multiplicity estimate alone.

Hence the rigorous conclusion is:

\[
 \boxed{\text{Zorin supplies an optimal cusp multiplicity lemma for
 Lambert--Eisenstein series, but no logarithmic/irrational-power value
 estimate.}}                                                     \tag{5.1}
\]

The potentially useful part is methodological: classify invariant prime
ideals for the enlarged vector field.  But completing that classification
would address only the analytic multiplicity half; a new arithmetic theory
for logarithmic or generalized-power germs would still be necessary.

## 6. Primary sources

* E. Zorin, *Multiplicity Estimate for Solutions of Extended Ramanujan's
  System*, Journal de Theorie des Nombres de Bordeaux **24** (2012),
  773--781, https://doi.org/10.5802/jtnb.821.
* Yu. V. Nesterenko, *Modular Functions and Transcendence Questions*,
  Sbornik: Mathematics **187** (1996), 1319--1348.
* Yu. V. Nesterenko, *Some Identities of Ramanujan Type*, Moscow Journal of
  Combinatorics and Number Theory **1** (2011), no. 2 (the source cited by
  Zorin for the enlarged differential system).

