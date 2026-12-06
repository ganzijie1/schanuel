# The S3 theta cycle preserves word length and cannot produce the coideal boundary

## Exact deck action on the logarithm letters

Put

\[
\alpha=d\log\lambda,\qquad
\beta=d\log(1-\lambda),
\]

and let

\[
A=\int_\gamma\alpha,\qquad B=\int_\gamma\beta
\]

on the exact path \(\gamma:-1\to-1/2\). The six deck transformations of
\(X(2)\) act on the column \((A,B)^t\) by

\[
\begin{array}{c|c}
\lambda\mapsto f(\lambda)&(A,B)\mapsto(A',B')\\ \hline
\lambda&(A,B)\\
1-\lambda&(B,A)\\
1/\lambda&(-A,-A+B)\\
1/(1-\lambda)&(-B,A-B)\\
(\lambda-1)/\lambda&(-A+B,-A)\\
\lambda/(\lambda-1)&(A-B,-B).
\end{array}
\]

Every matrix is integral and has determinant \(\pm1\).

The transformed paths still have algebraic endpoints:

\[
\begin{array}{c|c}
f&f(-1)\to f(-1/2)\\ \hline
\lambda&-1\to-1/2\\
1-\lambda&2\to3/2\\
1/\lambda&-1\to-2\\
1/(1-\lambda)&1/2\to2/3\\
(\lambda-1)/\lambda&2\to3\\
\lambda/(\lambda-1)&1/2\to1/3.
\end{array}
\]

Thus this is an exact arithmetic deck orbit, not an analytic
approximation.

## Orbit of the target quadratic

Write

\[
q(A,B)=2A^2-AB=\log2\log3.
\]

Its six transforms are

\[
\begin{aligned}
&2A^2-AB,\\
&-AB+2B^2,\\
&A^2+AB,\\
&AB+B^2,\\
&A^2-3AB+2B^2,\\
&2A^2-3AB+B^2.
\end{aligned}
\]

They span the full three-dimensional space
\(\operatorname{Sym}^2\langle A,B\rangle\). Their sum is

\[
6(A^2-AB+B^2),
\]

the \(S_3\)-invariant quadratic form.

The same statement in ordered-word coordinates uses

\[
q=4I_{\alpha\alpha}-I_{\alpha\beta}-I_{\beta\alpha}.
\]

Every deck transform is again a linear combination of words of length
two. No length-one term occurs.

All matrices, endpoints, orbit vectors, rank, and the invariant average are
checked in check-x2-s3-ordered-word-orbit.py.

## Why the orbit does not transport algebraicity

Knowing that the first orbit value \(q(A,B)\) is algebraic does not imply
that any other orbit value is algebraic. The differences contain
\(A^2\), \(AB\), and \(B^2\), none of which is controlled by the original
hypothesis.

An algebraic deck correspondence maps one algebraic endpoint path to
another, but it does not say that the vanishing ideal of the numerical
period point is stable under that correspondence. Assuming this stability
would be exactly the missing arithmetic orbit principle.

## Comparison with the Ax--Schanuel coideal target

For the Kummer period coordinates \(X_1,X_2,Z\), the decisive implication
from Note 357 is

\[
X_1X_2-q\in I_{\rm per}
\quad\Longrightarrow\quad
ZX_2\in I_{\rm per}.
\]

This lowers Kummer degree from two to one. Equivalently, it extracts a
coaction coefficient or applies the infinitesimal translation
\(Z\partial_{X_1}\).

By contrast:

1. the deck group acts linearly on the two Kummer letters;
2. its group algebra preserves every homogeneous word length;
3. the three-conjugate theta multiplication of Note 381 raises modular
   weight and has no degree-lowering component;
4. averaging the deck orbit only projects
   \(\operatorname{Sym}^2V\) onto its invariant summand.

Therefore no combination of the six deck actions, including the central
three-conjugate cycle, can produce \(ZX_2\) from a quadratic word.

**THEOREM.** The \(S_3\) deck representation preserves the Kummer word
length filtration and acts within \(\operatorname{Sym}^2V\) on the exact
logarithm-product coordinate. Its orbit spans all symmetric quadratic
words but has zero projection to the length-one Kummer sector.

## Verdict on the multilevel theta cycle

Note 381 remains a valid finite-lattice result: cycling conjugate theta
factors places a growing Smith factor on the target boundary direction.
But this factor acts on a weight-raised quadratic carrier. It is not an
Ax--Schanuel relation transporter because it does not differentiate the
numerical relation ideal.

The missing operator must have two simultaneous properties:

\[
\begin{array}{ll}
\text{finite side:}&\text{independent nonunit gain after saturation},\\
\text{period side:}&\text{nonzero length-two to length-one coaction boundary}.
\end{array}
\]

Deck symmetry supplies the first property after cycling, but categorically
cannot supply the second.

**REVISED LIVE TARGET.** Couple the three-conjugate finite lattice to a
genuine residue, Gauss--Manin boundary, or syntomic connecting morphism
which realizes \(Z\partial_{X_i}\) on the ordered period object. The map
must be non-split on the target exterior class of Note 376 and must return
to the fixed algebraic fibre without moving the parameter, as required by
Notes 368--369.
