# Note 1771. The Hermite interface has one conditional positive-slope window

## 1. Verdict

This note inserts the actual Hermite parameters into Note 1768's inequality

\[
                         S_T-dH_T-\log\kappa_T>0.                 \tag{1.1}
\]

Three regimes must be separated.

1. **Fixed support is impossible asymptotically.**  The current packet has
   additive polynomial degree zero.  Its coefficient-space dimension is
   therefore exactly the number of frequencies.  A nonzero auxiliary with
   \(ST\) prescribed jets needs at least \(ST+1\) frequencies.
2. **The canonical minimally sparse construction and the unnormalized
   raw-determinant ledger have explicit slope obstructions.**  The canonical
   \(ST+1\)-frequency q-Hermite auxiliary has
   a first surviving derivative of size
   \(+T\log T+O_S(T)\), not a small value.  Direct cofactors cost
   \((S/4)T^2\log T+O_S(T^2)\), against only
   \((S/2)T\log T+O_S(T)\) analytic gain.
3. **A fixed positive kernel excess is conditionally feasible.**  With
   \(r^2=(1+\delta)ST\), a uniform projective Ferrers estimate and an
   additive-height Siegel selection would leave a strictly positive slope
   on an explicit \((S,\delta)\)-region.  Those two uniform estimates are
   exactly the unproved A7--A9 clauses of Note 1724.

Thus there is no unconditional positive interval hidden in the existing
notes.  There is, however, one precise conditional window; Section 6 gives
its exact inequality and optimal coarse choice of \(\delta\).

## 2. Parameter dictionary

To avoid collision with Note 1768's additive degree \(M\), write

\[
 \begin{array}{c|l}
 S&\text{number of fixed orbit centres},\\
 T&\text{initial multiplicity at every centre},\\
 N_0=ST&\text{number of exact initial jet conditions},\\
 R_T=r^2&\text{number of exponential columns/frequencies},\\
 \delta={R_T-N_0\over N_0}&\text{relative kernel excess},\\
 s=T+L&\text{first common surviving order},\\
 \ell=L/T&\text{relative extra depth}.
 \end{array}                                                     \tag{2.1}
\]

The economical square grid uses

\[
                         R_T=r^2=\lceil(1+\delta)ST\rceil.        \tag{2.2}
\]

Its functions are \(e^{(i+j\alpha)z}\); hence the additive polynomial
degree in Note 1768 is already

\[
                         M_X=0.                                  \tag{2.3}
\]

The finite-dimensional threshold there is therefore

\[
                         N_T=|U_T|=R_T.                           \tag{2.4}
\]

The initial Hermite system supplies only \(N_0<R_T\) exact conditions.
The real ECT bound gives

\[
                         0\le L<\delta T+O_S(1),
 \qquad 0\le\ell\le\delta+o(1).                                 \tag{2.5}
\]

This is the exact dimensional reason why Note 1768 does not already force
the auxiliary to vanish identically.

## 3. The analytic smallness coefficient is explicit

After division by the selected coefficient norm, the zero-removal estimate
recorded in Note 1684 is

\[
 \log {|V|_\sigma\over\max_u|a_u|_\sigma}
 \le -{S\over2}s\log s+O_S(s).                                  \tag{3.1}
\]

For \(s=T+L\), with fixed \(S,\delta\) and \(T\to\infty\), this gives the
actual upper-smallness exponent

\[
 S_T^{\rm an}
 ={S\over2}(T+L)\log T+O_{S,\delta}(T)
 ={S\over2}(1+\ell)T\log T+O_{S,\delta}(T).                     \tag{3.2}
\]

The leading coefficient \(S(1+\ell)/2\) is known.  This is not the same as
the edge estimates \(\exp[-O_S(T\log T)]\): those are lower-conditioning
costs for raw minors, not upper smallness of the selected auxiliary value.

## 4. One construction obstruction and one raw-ledger obstruction

### 4.1 Direct cofactors

If only \(N_0+1\) columns are used, the kernel is one-dimensional and ECT
forces \(s=T\).  Note 1684 gives the exact derivative-entry contribution

\[
 H_T^{\rm raw}
 =\sum_{n=1}^{S}\sum_{t=0}^{T-1}t\log r
 ={ST(T-1)\over2}\log r.                                        \tag{4.1}
\]

Since \(r^2\asymp ST\),

\[
                         \log r={1\over2}\log T+O_S(1),          \tag{4.2}
\]

and therefore

\[
 \boxed{H_T^{\rm raw}={S\over4}T^2\log T+O_S(T^2).}             \tag{4.3}
\]

Even with the most favorable degree-one Liouville coefficient, comparison
with (3.2) at \(L=0\) gives

\[
 S_T^{\rm an}-H_T^{\rm raw}
 =-{S\over4}T^2\log T+O_S(T^2).                                 \tag{4.4}
\]

Thus the available unnormalized raw-cofactor bound loses by a factor
asymptotic to \(T/2\).  This is an actual exponent obstruction for that
ledger, not an unknown-constant issue.  It is not a lower bound for the
height of every primitive projective kernel vector: a common determinantal
content, or a structured combination of several charts, could cancel part
of (4.1).  Proving such cancellation with controlled denominator ideal is
precisely the still-open primitive/Ferrers theorem used conditionally in
Section 6.

The complete HCIZ/total-positivity determinant is still more visibly
pairwise.  Note 1664 computes

\[
 \log C_{ST}-S\log C_T
 ={1\over2}S(S-1)T^2\log T+O_S(T^2).                             \tag{4.5}
\]

Hence that unnormalized determinant cannot furnish the additive
\(T\log T\) condition number required by (1.1).

### 4.2 The canonical minimally sparse support

The explicit q-Hermite auxiliary of Note 1665 is

\[
 F_{S,T}(z)=e^{\alpha z}-H_{S,T}(e^z).                            \tag{4.6}
\]

It has exactly \(ST+1\) frequencies and \(ST\) prescribed zeros counted
with multiplicity, so it is the canonical minimal-support test.  Its
coefficient height satisfies

\[
 h_{\rm coeff}(H_{S,T})
 =O_{b,\alpha}(TS^2+ST\log(ST+2)).                               \tag{4.7}
\]

But its first surviving derivative is explicitly

\[
 F_{S,T}^{(T)}(n\log b)
 =T!\bigl(x_nA'_S(x_n)\bigr)^TD_n,                               \tag{4.8}
\]

with

\[
                         -\log|D_n|=O_{b,\alpha}(S^2T+\log(ST+2)).
                                                                  \tag{4.9}
\]

For fixed \(S\), Stirling therefore gives

\[
 \log|F_{S,T}^{(T)}(n\log b)|
 =T\log T+O_{S,b,\alpha}(T),                                    \tag{4.10}
\]

apart from the displayed algebraic collision factor already included in
the linear error.  The normalized first residual is large rather than
small.  Thus the most natural \(ST+1\)-frequency choice has no positive
smallness exponent to insert in (1.1).

## 5. What sparsifying the support can and cannot do

Let

\[
                         D_T=R_T-ST                               \tag{5.1}
\]

be the kernel dimension before possible rank defects.

* If \(R_T\) is fixed while \(T\to\infty\), eventually \(ST\ge R_T\), and
  ECT forces every auxiliary satisfying the exact initial conditions to be
  zero.  Thus genuinely fixed support cannot carry the asymptotic
  construction.
* Fixing the additive degree does not help: the current packet already has
  \(M_X=0\).  Its entire dimension resource is the growing support.
* If \(D_T=1\), (4.3) is the available cofactor cost, and the canonical
  sparse construction (4.6) has no small first residual.
* If \(D_T=o(ST)\), then \(\delta_T=D_T/(ST)\to0\).  The standard
  large-kernel Siegel quotient in Note 1684 has coefficient

\[
                         {N_0\over D_T}={1\over\delta_T},         \tag{5.2}
\]

  and hence the available height ledger is

\[
                         H_T\le {C\over\delta_T}T\log T+O_S(T).
                                                                  \tag{5.3}
\]

Equation (5.3) is an upper bound, not a universal lower bound for every
structured kernel vector.  Therefore it proves a barrier for the present
Siegel method, not an impossibility theorem for all sparse selections.  Any
successful \(\delta_T\to0\) construction would have to prove a new
structured cancellation eliminating the \(1/\delta_T\) slope.  No such
theorem appears in the current notes.

Thus the only presently viable scaling is a positive excess ratio \(\delta\)
fixed before \(T\to\infty\).

## 6. The exact conditional positive-slope window

The two missing uniform estimates may be stated with constants independent
of \(S,\delta,T\):

\[
 H_T\le {C\over\delta}T\log T+O_S(T),                             \tag{6.1}
\]

and, for the normalized first surviving Ferrers edge,

\[
 \log\kappa_T
 \le C'SL\log T+O_S(T).                                         \tag{6.2}
\]

In a genuine fixed-number-field application of Note 1768, the height term
in (1.1) is \(dH_T\).  In the anchored relation-field main chain it is
replaced by the packet-specific selected-place coefficient \(C_0H_T\).
Write

\[
                         A=C_0C                                 \tag{6.3}
\]

for that chain; replace \(C_0\) by \(d\) in the literal Note 1768 setting.

Combining (3.2), (6.1), and (6.2), and writing \(L=\ell T\), gives the
leading slope

\[
 \boxed{
 \Phi(S,\delta,\ell)
 ={S\over2}(1+\ell)-{A\over\delta}-C'S\ell,
 \qquad0\le\ell\le\delta.}                                    \tag{6.4}
\]

### Conditional theorem 6.1

Assume (6.1)--(6.2), including all primitive-content, denominator, and
selection clauses of Note 1724.  If

\[
 S\left({1\over2}-\delta\max\{C'-1/2,0\}\right)
                         >{A\over\delta},                         \tag{6.5}
\]

then \(\Phi(S,\delta,\ell)>0\) uniformly for every allowed first-survival
depth \(0\le\ell\le\delta\).  The anchored contradiction then closes for
all sufficiently large \(T\).

Indeed, the minimum of (6.4) over the interval is attained at \(\ell=0\)
when \(C'\le1/2\), and at \(\ell=\delta\) when \(C'>1/2\), giving exactly
(6.5).

A simpler sufficient inequality discards the favorable analytic contribution
from \(L\) and charges the full edge cost:

\[
                         {S\over2}>{A\over\delta}+C'S\delta.      \tag{6.6}
\]

For \(C'>0\), the right-side cost is minimized at

\[
                         \delta_* =\sqrt{A\over C'S}.             \tag{6.7}
\]

At this value, (6.6) is feasible exactly when

\[
                         \boxed{S>16AC'.}                         \tag{6.8}
\]

subject to \(\delta_*\) lying in the packet's allowed range.  This is the
strict constant form of Note 1684's order of choices: first obtain uniform
\(A,C'\), then choose \(S\), then \(\delta\), and finally let \(T\) grow.

The current notes do not prove (6.1)--(6.2) with numerical uniform
constants.  In particular A7--A8 of Note 1724 are still open.  Therefore
(6.5)--(6.8) are conditional acceptance regions, not completed cases.

## 7. Why the generic primitive route has the wrong visible S-slope

The alternative primitive-polynomial estimate of Notes 1663 and 1689 is

\[
 -\log|G_s(\theta)|
 \le C_0\{B_s+q_s^2\log(q_s+2)\}+O_S(s).                         \tag{7.1}
\]

The currently available degree bound is

\[
                         q_s=O(rS).                               \tag{7.2}
\]

Using \(r^2=(1+\delta)ST\), its generic visible contribution is

\[
 q_s^2\log q_s=O\bigl((1+\delta)S^3T\log T\bigr).                \tag{7.3}
\]

This is only an upper cost; special primitive cancellation may make the
actual degree smaller.  But (7.3) grows cubically in \(S\), whereas the
analytic coefficient in (3.2) grows linearly in \(S\).  Consequently the
published generic degree bound cannot justify the instruction “choose \(S\)
large.”  The viable conditional window of Section 6 necessarily uses the
projective Ferrers ratio or a structured two-residual certificate which
removes this generic \(S^3\) charge.

## 8. Strict ledger

| Quantity | Best explicit statement in the existing notes | Leading term usable here |
|---|---|---|
| \(N_T\) | \(r^2=\lceil(1+\delta)ST\rceil\) | \((1+\delta)ST\) |
| analytic \(S_T\) | zero removal, Note 1684 | \(\frac S2(1+\ell)T\log T\) |
| raw \(H_T\) | direct cofactors | \(\frac S4T^2\log T\) |
| large-kernel \(H_T\) | optimistic/conditional Siegel selection | \((C/\delta)T\log T\) |
| raw full-minor \(\log\kappa_T\) | HCIZ/Barnes cost | \(\frac12S(S-1)T^2\log T\) |
| desired projective \(\log\kappa_T\) | unproved Ferrers lemma | \(C'S\ell T\log T\) |
| generic primitive degree cost | \(q_s=O(rS)\) | at most \(O(S^3T\log T)\) |
| minimal q-Hermite residual | exact formula | \(+T\log T+O_S(T)\), not small |

The table shows exactly what is known and what is only desired.  There is
no presently proved tuple of constants for which (1.1) is positive.  The
unnormalized raw ledger and the canonical minimally sparse construction
have explicit negative slopes.  The
economic large-kernel route has the conditional positive region (6.5), and
closing it is equivalent to proving the uniform projective/Bezout height
theorem already isolated in Notes 1684, 1689, 1703, and 1720--1724.

## 9. Verification

The checker `tools/check-hermite-liouville-slope-ledger.py` verifies the raw
cofactor leading coefficient, the minimization over \(\ell\), and the
optimized sufficient window (6.7)--(6.8).  It checks the algebraic ledger,
not either missing uniform estimate.
