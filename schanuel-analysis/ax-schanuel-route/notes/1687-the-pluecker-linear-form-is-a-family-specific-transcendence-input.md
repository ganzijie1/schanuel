# Note 1687. The Pluecker linear form is a family-specific transcendence input, not a Baker corollary

## 1. The objects in Note 1686

Fix a real algebraic number

\[
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,
 \qquad b\in\overline{\mathbf Q}_{>0}\setminus\{1\},
 \qquad \lambda=\log b,
 \qquad \theta=b^\alpha=e^{\alpha\lambda}.
 \tag{1.1}
\]

Here the real logarithm is used.  Gel'fond--Schneider says that \(\theta\)
is transcendental.  The contradiction hypothesis is that
\(\lambda,\theta\) are algebraically dependent over a fixed number field
\(K_0\) containing \(b,\alpha\).  The letter \(\Theta\) denotes an
indeterminate; evaluation \(\Theta\mapsto\theta\) is made only at the end.
The symbol \(\sigma\) is the selected real absolute value giving (1.1).

There is an unfortunate collision of notation in Note 1686: its \(B\) is
both a column base and a logarithmic coefficient-height bound.  In this
note the base is \({\cal B}\), while the height bound is \(H_u\).  For an
\(N\)-column base \({\cal B}\), the orbit-Hermite matrix, its fundamental
circuits, and the augmented Ferrers row give

\[
 R_e^{\cal B}(\Theta)=v(\Theta)z^{(e)}(\Theta)
 \in K_0(\Theta),\qquad
 L_{\cal B,u}(\Theta)=\sum_{e\notin{\cal B}}
 u_e(\Theta)R_e^{\cal B}(\Theta).                 \tag{1.2}
\]

After choosing a common denominator \(D_{\cal B}\in K_0[\Theta]\),

\[
 D_{\cal B}L_{{\cal B},u}=G_{{\cal B},u}
 \in K_0[\Theta].                                \tag{1.3}
\]

Thus the proposed inequality (1.2) of Note 1686 is a lower bound for a
very special polynomial value \(G_{{\cal B},u}(\theta)\), normalized by
the actual values of the free coordinates and the edge coordinates.  It
is not merely a statement about Pluecker coordinates.

## 2. Baker theory does not have the required input

A Baker--Wuestholz linear form has the form

\[
 a_1\log\gamma_1+\cdots+a_m\log\gamma_m,
 \qquad a_i,\gamma_i\in\overline{\mathbf Q}.       \tag{2.1}
\]

In contrast, after (1.3) is expanded, the present value has the form

\[
 G(\theta)=\sum_{k=0}^q g_k b^{k\alpha}
           =\sum_{k=0}^q g_k e^{k\alpha\log b},
 \qquad g_k\in\overline{\mathbf Q}.               \tag{2.2}
\]

The exponents \(k\alpha\log b\) are transcendental, and (2.2) is a sum
of exponentials, not a linear form in logarithms of algebraic numbers.
Taking a logarithm of the sum destroys linearity.  The algebraic relation
between \(\lambda\) and \(\theta\) does not make \(\theta\) algebraic and
does not repair the hypotheses of (2.1).

The applicable one-number theorem is the
Waldschmidt--Chudnovsky transcendence measure for \(b^\alpha\), already
audited in Note 1669.  In the present notation it has essentially the
degree cost

\[
 -\log|G(\theta)|\ \ll_{b,\alpha,K_0}
 q^3(H_G+\log q)\,{\log H_G+\log q\over(1+\log q)^2}. \tag{2.3}
\]

At \(q\asymp\sqrt T\) and \(H_G\asymp T\log T\), this is of order
\(T^{5/2}\) up to logarithms.  The desired additive ledger is only
\(T\log T\).  Therefore neither Baker's theorem nor the known algebraic-
power measure proves the inequality in Note 1686.

## 3. The unrestricted low-height statement is false

The words "arising from the large-kernel Siegel construction" must not be
read as "every polynomial tuple of the displayed degree and height".
Every free-coordinate tuple gives a kernel vector in a Pluecker chart;
small height alone is not the special structure needed for noncancellation.

The obstruction is elementary.  Let \(\xi>0\) be transcendental.  For
integers \(q,H\ge1\), the \((H+1)^{q+1}\) values

\[
 A(\xi)=\sum_{j=0}^q a_j\xi^j,\qquad 0\le a_j\le H,
\]

lie in an interval of length \(H\sum_{j=0}^q\xi^j\).  Two distinct values
therefore give nonzero polynomials \(A,B\) for which

\[
 0<|A(\xi)-B(\xi)|
 \le {H\sum_{j=0}^q\xi^j\over (H+1)^{q+1}-1}.     \tag{3.1}
\]

Regard this as the two-coordinate linear form
\(u_1R_1+u_2R_2\) with

\[
 (u_1,u_2)=(A,-B),\qquad (R_1,R_2)=(1,1).         \tag{3.2}
\]

At least one of \(A(\xi),B(\xi)\) is at least one, so its projectively
normalized value is at most the right hand side of (3.1).  Hence its
negative logarithm is

\[
 q\log H-O_\xi(q+\log(q+2)),                      \tag{3.3}
\]

which cannot be bounded by
\(C(H_u+q^2\log(q+2))\), where \(H_u=\log H\), for all tuples: first take
\(q>2C\), then take \(H_u\gg q^2\log q\).  This is exactly the quantifier
obstruction of Note 1670, now written in projectively normalized
two-coordinate form.

The example (3.2) is not asserted to be an actual orbit-Hermite edge.  Its
role is sharper: no theorem based only on low height, projective
normalization, positivity, or Pluecker linear algebra can imply the desired
bound.  An actual theorem must use the special coupled sequence
\((u_e,R_e^{\cal B})\) selected by the Hermite construction.

Even transcendence alone is far too weak.  For the Liouville number

\[
 \xi_L=\sum_{n\ge1}10^{-n!},\quad
 q_m=10^{m!},\quad p_m=q_m\sum_{n\le m}10^{-n!},
\]

the constant-coordinate form \(q_m\xi_L-p_m\), normalized by \(q_m\),
satisfies

\[
 0<\left|\xi_L-{p_m\over q_m}\right|
 <2q_m^{-(m+1)}.                                  \tag{3.4}
\]

Thus no fixed linear-in-height constant follows from the word
"transcendental".  The special arithmetic of \(b^\alpha\) is essential,
and its currently known general measure is still (2.3).

## 4. Is the lemma equivalent to the target?

In isolation, no.  The proposed inequality concerns only the particular
Hermite/Ferrers family, while algebraic independence of
\((\lambda,\theta)\) quantifies over all nonzero bivariate algebraic
polynomials.  Neither statement formally implies the other without the
auxiliary construction.

Within the route of Notes 1659--1686, however, it is a decisive
transcendence input.  Assume all of the following with the stated uniform
constants:

1. the large-kernel vector has \(H_u\ll\delta^{-1}T\log T+O_S(T)\);
2. every required economical-base and Ferrers-edge ratio has cost
   \(C'SL\log T+O_S(T)\), with \(L<\delta T+O_S(1)\);
3. the *specific selected* nonzero form (1.2) satisfies the low-height
   noncancellation inequality of Note 1686.

Then the conditional ledger of Note 1684 contradicts
\(P(\lambda,\theta)=0\): first choose \(\delta\) small relative to \(C'\),
then choose \(S\) large relative to \(1/\delta\).  Consequently a proof of
the family-specific lemma, together with the still-open analytic edge
theorem and the height construction, would prove the rank-two anchored
algebraic-independence statement.  Calling it a routine Baker estimate
would therefore hide essentially the decisive arithmetic step.

This also corrects the minimal theorem in Note 1686.  Its quantifier should
be:

> for the explicitly specified Siegel-selection rule and the resulting
> primitive tuple \(u^{(T)}\), or for a separately characterized structured
> subclass proved to contain one admissible tuple, the first nonzero form
> satisfies the bound.

It must not say "every low-height polynomial tuple in the kernel".  One
must additionally define whether \(q\) bounds the degrees of the \(u_e\)
alone or the cleared numerator (1.3), and include the degree and height of
\(D_{\cal B}\) in the latter conversion.

## 5. Status

The exact Pluecker reduction of Note 1686 remains valid.  Its inequality
(1.2) is not proved, is not a Baker consequence, and cannot be promoted to
an unrestricted low-height lemma.  The honest remaining statement is a
family-specific transcendence/noncancellation theorem coupled to a
uniform distinct-node Ferrers-edge estimate.  Neither the anchored
statement nor Schanuel's conjecture is proved.

`tools/check-pluecker-linear-form-circularity.py` checks the common-
denominator reduction, the finite pigeonhole inequality behind (3.1), the
parameter contradiction to an unrestricted additive bound, and the exact
Liouville truncation estimates used in (3.4).
