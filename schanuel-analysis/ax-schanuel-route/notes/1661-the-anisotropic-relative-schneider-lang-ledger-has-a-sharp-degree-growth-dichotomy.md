# Note 1661. The anisotropic relative Schneider--Lang ledger has a sharp degree-growth dichotomy

## 1. Why anisotropic degrees must be tested

Assume, only for contradiction bookkeeping, that

\[
 b=e^\lambda\in\overline{\mathbf Q}^{\,*},\qquad
 \theta=e^{\alpha\lambda},\qquad
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,\theta)=1,
\]

with \(\alpha\) algebraic irrational.  Note 1658 packages the points
\(n\lambda\) by the three functions \(z,e^z,e^{\alpha z}\).  A tempting
escape from the cubic measure is to keep the degree in \(e^{\alpha z}\)
small.  To test it, use the genuinely anisotropic auxiliary space

\[
 \Phi(z)=\sum_{a<A}\sum_{i<I}\sum_{j<J}
 c_{aij}z^a e^{(i+j\alpha)z},\qquad
 N=AIJ.                                                   \tag{1.1}
\]

Take a fixed number \(S\) of centres \(n\lambda\) and impose order \(T\)
at each.  Even granting an optimal kernel construction, one must have

\[
 ST<N,\qquad T\asymp_S AIJ.                              \tag{1.2}
\]

The point of this note is that the parameters controlling analytic gain
and arithmetic degree are different, but cannot both be made favourable.

## 2. Exact derivative entries

For \(c=i+j\alpha\),

\[
 {d^t\over dz^t}\bigl(z^ae^{cz}\bigr)\big|_{z=n\lambda}
 =b^{in}\theta^{jn}
 \sum_{r=0}^{\min(a,t)}{t\choose r}(a)_r
 (n\lambda)^{a-r}c^{t-r}.                                \tag{2.1}
\]

Thus, for fixed \(S\), the standard monomial presentation of every
interpolation row has relation-field degree bounded by

\[
 H_{\rm geom}\ll A+SJ,                                  \tag{2.2}
\]

whereas the direct algebraic coefficient-height bound up to order \(T\)
has the optimistic scale

\[
 H_{\rm arith}\ll T\log(A+I+J+T).                       \tag{2.3}
\]

Multiplying a derivative row by a common factorial changes the
presentation, not this logarithmic scale.  We now grant the best possible
function-field Siegel lemma: with \(ST\leq cN\), \(c<1\) fixed, it returns
coefficients with the same two scales (2.2)--(2.3), up to constants.  Any
loss here only strengthens the negative conclusion below.

## 3. The analytic radius is controlled by frequency

The exponential type of (1.1) is

\[
 W\asymp I+J.                                             \tag{3.1}
\]

On a circle of radius \(R\), the coarse growth ledger is

\[
 \log|\Phi|\ \lesssim\ H_{\rm arith}+A\log R+WR.          \tag{3.2}
\]

The \(S\) zeros of order \(T\) contribute \(-ST\log R\), up to constants
depending on the fixed centres.  Optimizing the last two terms gives

\[
 R_{\rm opt}\asymp {ST-A\over W}asymp_S {AIJ\over I+J}, \tag{3.3}
\]

when the right side tends to infinity.  Consequently the largest
available growing Schwarz gain is, optimistically,

\[
 G_{\rm an}\ll N\log^+\!\left({AIJ\over I+J}\right).     \tag{3.4}
\]

For the apparent escape \(J=O(1)\), this becomes only

\[
 G_{\rm an}\ll AI\log^+ A.                              \tag{3.5}
\]

So keeping the irrational-power degree bounded forces the polynomial
direction \(A\) to grow if one wants an unbounded logarithmic contraction.

## 4. The relation norm charges precisely that polynomial direction

Let \(K_0\) contain the fixed algebraic data and the alleged relation, and
put \(K=K_0(\lambda,\theta)\).  Since \(K/K_0(\theta)\) is finite, a
nonzero derivative value can be normed to a polynomial value at \(\theta\).
Even under the optimal Siegel assumption above, its degree and height have
the scales

\[
 E\ll A+SJ,\qquad B\ll T\log(A+I+J+T).                  \tag{4.1}
\]

Inserting these guaranteed construction bounds into the verified general
algebraic-power measure from Notes 1622 and 1633 gives the sufficient
zero-forcing threshold, suppressing only logarithms and fixed constants,

\[
 M_\theta(E,B)\asymp_{\rm ledger} E^3B
 \asymp_S (A+J)^3N\log N.                               \tag{4.2}
\]

Compare (3.4) and (4.2).  There is a sharp dichotomy.

* If \(A+J\to\infty\), the available arithmetic lower-bound threshold contains the
  unbounded factor \((A+J)^3\), while the analytic side has only one
  logarithm.
* If \(A+J=O(1)\), then \(N\asymp I\), \(W\asymp I\), and (3.3) gives
  \(R_{\rm opt}=O(1)\).  There is no growing Schwarz logarithm, while
  (2.3) still has the derivative-height scale \(N\log N\).

In particular, fixing \(J=1\) does not evade the known measure.  The
degree formerly visible in \(\theta^j\) reappears through the powers
\(\lambda^a\), and the alleged relation converts that \(\lambda\)-degree
into \(\theta\)-degree when the norm is taken.

## 5. Local dynamical scaling gives no hidden multiplicity

The same obstruction is visible without the global auxiliary function.
On a relation curve with local coordinates \((x,y)\), put

\[
 H_1=y e^{-\alpha x}-1.
\]

At a point where \(H_1=0\), the scaled exponential equation is

\[
 y^m-e^{\alpha mx}=e^{\alpha mx}\bigl((1+H_1)^m-1\bigr)
 =e^{\alpha mx}H_1\bigl(m+O(H_1)\bigr).                 \tag{5.1}
\]

In characteristic zero the second factor is a unit.  Hence

\[
 \operatorname {ord}(y^m-e^{\alpha mx})
 =\operatorname {ord}(y-e^{\alpha x}).                  \tag{5.2}
\]

The maps \((x,y)\mapsto(mx,y^m)\) replicate the equation but do not
increase its local intersection multiplicity.  Thus they cannot supply
the missing factor in (4.2).

## 6. What this settles, and what it does not

This is an optimistic obstruction ledger, not an impossibility theorem for
all future relative Schneider--Lang arguments.  It shows that the standard
Siegel-plus-general-measure estimates do not certify the most natural
anisotropic escape inside the present auxiliary family: lowering the
\(e^{\alpha z}\)-degree transfers the growing degree bound to the
\(z\)-direction required by the Schwarz radius.  A special kernel with
proved degree or height cancellation would be genuinely new input and is
not excluded by this ledger.

A successful replacement must therefore do at least one of the following:

1. improve the selected-place algebraic-power measure from cubic to a
   degree cost compatible with the single analytic logarithm;
2. create a genuine multiplicity amplification absent from (5.2);
3. compress the relation-field norm so that the \(\lambda\)-degree \(A\)
   does not become degree \(\asymp A\) at \(\theta\);
4. obtain an analytic contraction carrying an extra polynomial factor in
   \(A+J\), rather than only \(\log R\).

The calculation refines Note 1658: the cubic monomial count by itself is
not the full ledger.  Once derivative height and anisotropic growth are
included, the obstruction is a degree-growth dichotomy, not merely a
formal equality of two \(D^3\) dimensions.
