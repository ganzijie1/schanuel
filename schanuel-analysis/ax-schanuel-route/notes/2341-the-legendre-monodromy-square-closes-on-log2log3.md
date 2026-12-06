# The Legendre monodromy square closes on `log 2 log 3`

The residual `eta_3` in Note 2340 is not an arbitrary transcendental scalar.
It is an off-diagonal monodromy entry.  Keeping both Legendre directions
until the mixed boundary turns the two irrational edge amplitudes into the
rational target under the contradiction hypothesis.

## 1. One-factor local monodromy

Use the period-adapted pair
\[
 A_a,qquad E_a=H_a-\eta_aA_a.
\]
At the small Legendre singularity, `A_a` changes sign while `E_a` is the
overconvergent branch.  Returning to the rational germ basis `(A_a,H_a)`
gives the involution
\[
 M_a(A_a)=-A_a,qquad
 M_a(H_a)=H_a-2\eta_aA_a,                            \tag{1}
\]
or
\[
 M_a=\begin{pmatrix}-1&-2\eta_a\\0&1\end{pmatrix},
 \qquad M_a^2=1.                                    \tag{2}
\]
Thus the troublesome amplitude in Note 2340 is exactly a monodromy edge:
\[
 (M_a-1)H_a=-2\eta_aA_a.                            \tag{3}
\]

## 2. The two-direction square

Let `M_3` and `M_2` act on the two tensor factors.  They commute.  Starting
from `H_3 tensor H_2`, the four corners are
\[
\begin{aligned}
v_{00}&=H_3\otimes H_2,\\
v_{10}&=H_3\otimes H_2-2\eta_3A_3\otimes H_2,\\
v_{01}&=H_3\otimes H_2-2\eta_2H_3\otimes A_2,\\
v_{11}&=H_3\otimes H_2-2\eta_3A_3\otimes H_2
       -2\eta_2H_3\otimes A_2
       +4\eta_3\eta_2A_3\otimes A_2.
\end{aligned}                                      \tag{4}
\]
Therefore
\[
 \boxed{v_{11}-v_{10}-v_{01}+v_{00}
 =4\eta_3\eta_2A_3\otimes A_2
 =(\log2\log3)A_3\otimes A_2.}                     \tag{5}
\]

Under the contradiction hypothesis `log 2 log 3 in Q`, the mixed boundary
is rational even though neither horizontal nor vertical edge is.  This is
the precise reason that the intermediate two columns must not be collapsed
to a scalar column.

## 3. Comparison with the flattening square

Note 2331 gives the second square
\[
 \Phi_{11}-\Phi_{10}-\Phi_{01}+\Phi_{00}=T^2,
 \qquad T=2\pi i.                                   \tag{6}
\]
Equations (5) and (6) have the same cubical boundary operator.  The desired
rectangular Hermite--Fitting object is therefore no longer unspecified: it
is a comparison of two two-direction squares,
\[
\begin{array}{ccc}
\text{Legendre square}&\longmapsto&
 (\log2\log3)A_3\otimes A_2\\
\downarrow&&\downarrow\\
\text{flattening square}&\longmapsto&T^2.
\end{array}                                        \tag{7}
\]
The five-sheet dilogarithm identity supplies the comparison in degree zero;
the next missing lemma is compatibility of that comparison with both edge
maps at finite Hermite level.  If compatible, its top Fitting minor retains
the Tate anchor `T^2` while all single-period edge amplitudes cancel inside
the two-column complex.

This advances the construction beyond a mere call for “two columns”: the
columns are the two monodromy edges in (4), their differential is the
alternating square boundary, and their top target is explicitly (5).

Checker: `tools/check-note2341-legendre-monodromy-square.py`.
