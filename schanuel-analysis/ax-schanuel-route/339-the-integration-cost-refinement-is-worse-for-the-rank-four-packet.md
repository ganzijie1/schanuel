# The integration-cost refinement is worse for the rank-four packet

## Encoding the packet before the last integration

Consider again

\[
1,\quad L_2,\quad L_3,\quad J_q,
\qquad
J_q(z)=\int_0^z\frac{L_2(t)L_3(t)-q}{1-t}\,dt.
\]

Before charging the final division by the coefficient index, the first
three nonconstant numerator series have the optimistic LCM profiles

\[
\begin{array}{c|c}
\text{function}&\text{LCM profile}\\ \hline
L_2&[1,\ldots,n]\\
L_3&[1,\ldots,n]\\
(1-z)J_q'&[1,\ldots,n]\,[1,\ldots,n/2].
\end{array}
\]

Thus the denominator array for \(m=4\) has:

- one \(b=1\) column active on rows \(2,3,4\), so \(u=1\);
- one \(b=1/2\) column active only on row \(4\), so \(u=3\).

The flat CDT cost is

\[
\begin{aligned}
\tau^\flat
&=1\left(1-\frac{1^2}{4^2}\right)
+\frac12\left(1-\frac{3^2}{4^2}\right)\\
&=\frac{15}{16}+\frac7{32}
=\frac{37}{32}.
\end{aligned}
\]

This is already the most favorable ordering: the constant is first, the
two depth-one logarithms are next, and the depth-two numerator is last.

## Exact integration cost from the CDT theorem

The final integral contributes the exponent vector

\[
\mathbf e=(0,0,0,1).
\]

The CDT integration-cost term depends only on
\(\sum e_i=1\), \(\max e_i=1\), and \(m=4\).  Their explicit minimization
gives

\[
\tau^\sharp(\mathbf e)=\frac7{16}.
\]

This is the same \(m=4\), one-integration value computed in their
integration-cost examples; the location of the single \(1\) in
\(\mathbf e\) does not enter the formula.

Consequently

\[
\tau(\mathbf b;\mathbf e)
=\tau^\flat+\tau^\sharp
=\frac{37}{32}+\frac7{16}
=\frac{51}{32}
=1.59375.
\]

## Failure before the analytic numerator

For holonomic input functions, the integration-aware CDT theorem still
requires

\[
\log|\varphi'(0)|>\tau(\mathbf b;\mathbf e).
\]

The exact universal-cover maximum from note 337 is

\[
\log R_{\rm cov}
=1.47633596597362\ldots .
\]

Therefore

\[
\log R_{\rm cov}
<\frac{51}{32},
\]

with deficit

\[
\frac{51}{32}-\log R_{\rm cov}
=0.117414034026381\ldots .
\]

No choice of the analytic numerator, rearrangement radii, or Bost--Charles
convexity parameters can apply this particular integration-cost encoding:
the denominator threshold itself already fails.

## Comparison with direct prime-layer encoding

The last division by \(n\) does not behave like a generic independent
integration.  Its third prime layer first occurs only at \(n=3p\).
Encoding the coefficient denominators directly by the three columns

\[
[1,\ldots,n],\qquad
[1,\ldots,n/2],\qquad
[1,\ldots,n/3]
\]

charges the last row by the sparse locations of its actual prime layers.
For the four-function packet this gives the much smaller optimistic cost

\[
\frac{15}{16}
+\left(\frac12+\frac13\right)\frac7{16}
=\frac{125}{96}
=1.3020833\ldots .
\]

The paper itself warns that \(\tau^\sharp\) is an upper bound and can be
strictly lossful in low-rank examples.  Our packet exhibits the same
effect:

\[
\frac{51}{32}>\frac{125}{96}.
\]

## Consequence

**BARRIER.**  The CDT integration-cost theorem, used literally with one
added integral, cannot treat the direct logarithm packet.  It fails the
conformal-size hypothesis before its refined analytic estimates enter.

**REDUCTION.**  Any remaining use of CDT holonomy must encode the actual
three prime layers directly, without the generic \(\tau^\sharp\)
integration surcharge.  Note 338 excludes the basic uniform-numerator
bound for that encoding.

**TARGET.**  The only surviving version inside this framework is the
convexity or multi-radius theorem applied to the direct three-column
profile.  It must exploit different analytic radii for the depth-one
logarithmic submodule and the depth-three extension, rather than treating
the last operation as a generic integration.

