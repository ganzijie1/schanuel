# The one-torsion-character case is still relative Schanuel

## Status

`CASE SPLIT / KNOWN-BOUNDARY AUDIT`.  Baker's theorem completely handles
linear forms in logarithms of algebraic numbers, but it does not close the
rank-one quotient in which exactly one character is torsion and the
complementary coordinate is a non-torsion logarithm.  This is the smallest
remaining arithmetic subcase of RLI-curve.

## 1. Two torsion characters are impossible

Let `u_1,u_2` be the two additive coordinates of the equality surface.  If
two independent integer characters have torsion multiplicative values, an
integral change of basis gives

\[
 e^{u_1}=\zeta_N,
 \qquad e^{u_2}=\zeta_M.
\]

The chosen logarithms then satisfy

\[
 u_1\in 2\pi i\,\mathbb Q,
 \qquad u_2\in 2\pi i\,\mathbb Q,
\]

so they are `Q`-linearly dependent.  This contradicts the equality-surface
hypothesis.  Hence the double-torsion endpoint is eliminated before any
period argument.

## 2. Exactly one torsion character

Suppose instead

\[
 e^{u_1}=\zeta_N,
 \qquad e^{u_2}=\alpha\in\overline{\mathbb Q}^{\,*}
\]

with `u_1,u_2` `Q`-linearly independent.  After choosing branches,
`u_1=2 pi i k/N` while `u_2=log(alpha)+2 pi i ell`.  Baker's theorem proves
the relevant algebraic-coefficient linear forms are nonzero, and
Gelfond--Schneider gives the expected linear independence consequences.

What is still needed in the matched cylinder is a nonlinear statement such as

\[
 c\notin
 \overline{\mathbb Q(u_1,u_2,e^{u_1},e^{u_2})},
 \qquad e^c\in\overline{\mathbb Q}^{\,*}.
\]

Since `u_1` is a rational multiple of `2 pi i`, this becomes a relative
algebraic-independence problem for `pi i`, `log(alpha)`, and a second
algebraic logarithm.  Baker controls only linear forms and cannot exclude the
required polynomial dependence.

## 3. Consequence for the Ax--Schanuel route

The torsion decomposition removes the double-torsion branch and the globally
log-integrable branch of Note 612.  The surviving one-torsion case is not a
new Baker problem; it is a relative Schanuel statement with one period
coordinate.  Functional Ax--Schanuel controls the generic family but does not
give the pointwise algebraic-independence inequality at the selected branch.

The remaining targets are therefore RLI-curve with one torsion character and
the strictly rotund RLI-rotund case.  Any claimed Baker-only proof of this
step would be proving a stronger nonlinear theorem than Baker's linear-form
theorem supplies.

