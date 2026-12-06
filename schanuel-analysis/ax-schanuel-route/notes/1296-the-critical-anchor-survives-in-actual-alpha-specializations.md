# The critical anchor survives in actual alpha specializations

## 1. The alpha dependence must be retained

Let `alpha=log(2)log(3)` provisionally be algebraic and nonzero.  For a
Newton column `c=(i,j,u,v)`, put

\[
 e=i-j,\qquad r=\min(i,j),\qquad
 (1+x)^{|e|}(2+x)^r=\sum_ha_hx^h.
\]

At a row `(q,n)`, set

\[
 p={q-r-h+n-e\over2},\qquad
 \zeta={q-r-h-n+e\over2}.                        \tag{1.1}
\]

The actual integer-scaled entry is

\[
 \boxed{
 A_\alpha(q,n;c)=q!\sum_h a_h\alpha^{j+\zeta}
 {u!S(p,u)\over p!}{v!S(\zeta,v)\over\zeta!},}   \tag{1.2}
\]

with the usual zero conventions.  The factor `alpha^(j+zeta)` comes from
`X_2^j` and the second exponential.  It varies with `h`; consequently one
must not set the jet matrix to `alpha=1` and then append an untransformed
symbolic anchor row.

In the same Newton basis the rational anchor is

\[
 A_o(c)=
 \begin{cases}
 (-\alpha)^r(-1/2)^u(-2/3)^v,&i=j=r,\\
 0,&i\ne j.
 \end{cases}                                      \tag{1.3}
\]

Equations (1.2)--(1.3) are the formulas now used by the parameterized
checker.

Implementation audit (Note 1313): the checker formerly omitted the
column-dependent factors `(-1)^(u+v)2^v` in (1.3).  This has been corrected
in `anchor_row`.  All specialization rank gains quoted below still pass
with the actual formula (1.3).

## 2. Reflection does not annihilate the odd anchor component

Although the endpoint jet matrix splits under

\[
 (i,j,u,v)\longleftrightarrow(j,i,v,u),            \tag{2.1}
\]

the anchor weights `-1/2` and `-2/3` are different.  Therefore (1.3) has
both a plus and a minus reflection component.  The full anchor adds one
row if at least one component survives its corresponding old/current row
space.

This corrects the tempting assertion that only the plus block can see the
anchor.

## 3. Finite actual-alpha certificates

For each displayed pair below, the complete old rows and all `4s` current
rows have the expected rank.  At every specialization

\[
                         \alpha=1,2,3,5,7,11,13
\]

modulo `1000003`, appending (1.3) raises each parity rank by one, and hence
raises the full rank by one:

\[
                         (s,L)=(3,3),(4,3).        \tag{3.1}
\]

At `alpha=1`, the same conclusion also passes `(s,L)=(5,4)`.  These are
nonzero-minor certificates at the stated specializations.  They are not an
interpolation proof for an unknown algebraic `alpha`.

Run

```text
python tools/check-anchor-alpha-specializations.py 3:3
python tools/check-anchor-alpha-specializations.py 4:3
python tools/check-general-endpoint-reflection-blocks.py 5 4 --anchor
```

## 4. Remaining all-alpha anchor lemma

The finite data strongly suggest that the source-quotient triangularization
sought in Note 1294 can be chosen compatibly with (1.2), leaving a constant
or monomial anchor diagonal.  The exact required statement is:

> **ALPHA-UNIFORM ANCHOR COLOOP.**  Over
> `Q[alpha,alpha^(-1)]`, the critical old/current matrix has a maximal
> minor whose augmentation by (1.3) is a unit times a power of `alpha`.

This would prove anchor separation for the hypothetical value
`alpha=log(2)log(3)` without knowing its minimal polynomial.  It should be
proved together with SOURCE-QUOTIENT TRIANGLE: a nonzero minor after one
numeric specialization is insufficient.

Update: Note 1312 tests and refutes the tempting claim that the relevant
FACE-2 cofactor is simply `alpha^2 C`.  The inverse fixed-depth shear mixes
different alpha powers.  The ALPHA-UNIFORM ANCHOR COLOOP above therefore
remains an actual Laurent-polynomial problem.  Notes 1313--1314 solve it:
individual RREF cofactors can have nonzero roots, but after the faithful
extension `alpha=beta^2` the common radial dilation identifies the
augmented system with pointed interpolation at the distinct amplitude
nodes `0,beta`.  The full maximal-minor ideal is therefore the unit ideal.
