# The target Bloch cycle has only three-torsion in exact finite-field presentations

Note 2327 predicts that the positive-density Hasse `p`-factors disappear
after passing to the saturated Bloch complex.  This can be seen directly in
integer Smith normal forms.

## 1. Complete five-term presentation

For each prime `p>3`, take the free abelian group on
`F_p minus {0,1}` and impose every five-term relation
\[
 [x]-[y]+[y/x]
 -\left[{1-x^{-1}\over1-y^{-1}}\right]
 +\left[{1-x\over1-y}\right]=0.                     \tag{1}
\]
Exact Smith reduction for
\[
 p=5,7,11,13,17,19,23,31                            \tag{2}
\]
gives a cyclic pre-Bloch quotient of order `p+1` in every case.  The usual
modified exterior-square quotient removes the expected factor of two and
leaves `|B(F_p)|=(p+1)/2`.

## 2. Exact order of the five-sheet target

Reduce
\[
 \Xi=[1/3]-[2/3]+2[-1/2]-2[1/2]                     \tag{3}
\]
in the same integer presentations.  Its order is
\[
 \operatorname {ord}(\Xi)=
 \begin{cases}
 1,&p=1\pmod6,\\
 3,&p=5\pmod6,
 \end{cases}                                         \tag{4}
\]
for every prime in (2).  In particular, on the two Hasse-cancellation
classes,
\[
 p=7\pmod {24}\Longrightarrow\operatorname {ord}(\Xi)=1,
 \qquad
 p=11\pmod {24}\Longrightarrow\operatorname {ord}(\Xi)=3. \tag{5}
\]
There is no `p`-primary target class.

## 3. Consequence

The modular cancellation of Note 2323 is real, but ordinary Bloch homology
cannot turn it into primitive `p`-content.  The five-sheet class becomes at
most three-torsion after the five-term relations are saturated.  Therefore
the missing arithmetic information lies in the **extended** Bloch group:
the logarithmic flattenings and their integral branch lattice, whose
regulator retains `log2 log3` even when the ordinary Bloch class is torsion.

This redirects the rectangular construction once more, now very
specifically.  Its columns must record flattening integers (the two log
channels) together with the pre-Bloch generators.  Dropping those columns
too early produces the saturated group of (4) and necessarily erases every
candidate `p`-factor.

The next target is the Smith/Fitting theory of the **extended five-term
flattening matrix**, not the ordinary five-term relation matrix.

Checker: `tools/check-note2328-finite-bloch-smith-target.py`.

