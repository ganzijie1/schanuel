# Odd Legendre descent removes parity but pulls the second cusp inward

## The exact odd-parameter identity

For the Legendre period used by Calegari--Dimitrov--Tang, put

\[
\eta_a=\frac12\log\frac{a+1}{a-1}.
\]

Then

\[
\eta_3=\frac12\log 2,
\qquad
\eta_5=\frac12\log\frac32,
\qquad
\eta_2=\frac12\log 3=\eta_3+\eta_5.
\]

Thus the even parameter \(2\) in the direct realization of
\((\log2)(\log3)/4=\eta_3\eta_2\) can be eliminated exactly.  This is not
just an identity of limiting values: it has a rational holonomic
realization.

Let \(u_n(a),v_n(a)\in\mathbb Q\) be the CDT Apery sequences with

\[
\frac{v_n(a)}{u_n(a)}\longrightarrow\eta_a.
\]

Define

\[
U_n=u_n(3)u_n(5),
\qquad
V_n=v_n(3)u_n(5)+u_n(3)v_n(5).
\]

Then \(V_n/U_n\to\eta_3+\eta_5=\eta_2\).  In generating-function
notation this is

\[
A_{35}=A_3\star A_5,
\qquad
H_{35}=H_3\star A_5+A_3\star H_5,
\]

where \(\star\) is the Hadamard product.  The target packet is therefore

\[
A=A_3\star A_3\star A_5,
\qquad
H=H_3\star H_{35}.
\]

If \(q=\eta_3\eta_2\) were rational, \(H-qA\) would have rational
coefficients and would be the unlikely overconvergent solution required by
the CDT strategy.  Both parameters \(3,5\) are odd, so the exact
\(4^n\) parity loss proved in note 330 disappears.

## Exact error decomposition

Write

\[
u=u_n(3),\quad w=u_n(5),\quad
e=v_n(3)-\eta_3u,\quad
f=v_n(5)-\eta_5w.
\]

The coefficient of \(H\) is

\[
v_n(3)\bigl(v_n(3)w+u f+\eta_5uw\bigr).
\]

Using \(q=\eta_3(\eta_3+\eta_5)\), subtraction gives the exact identity

\[
[x^n](H-qA)
=(2\eta_3+\eta_5)uew+e^2w+\eta_3u^2f+uef.
\]

The leading term is nonzero.  Since the \(a=3\) error cancels the dominant
\(3+\sqrt8\) growth while the factor \(w\) retains the dominant
\(5+\sqrt{24}\) growth, the new solution reaches the next singularity

\[
x_1=5-\sqrt{24}=5-2\sqrt6.
\]

It does cross the first singularity of the homogeneous triple Hadamard
product, but no farther than \(x_1\).

## The analytic price

The candidate singularities of \(A_3\star A_3\star A_5\) are the products
of the reciprocal Legendre roots.  In increasing positive order they are

\[
\begin{array}{c|c|c}
x&y=x^2/(x-1)&\text{multiplicity}\\ \hline
0.00297376629235&-0.00000886966226418&1\\
0.10102051443364&-0.01135192126215&2\\
0.29139874893624&-0.11983217748223&1\\
3.4317237244516&4.84295465087&1\\
9.8989794855663&11.011351921262&2\\
336.27390376032&337.27688639627&1.
\end{array}
\]

The unlikely solution removes the first entry, so its first remaining
negative cusp in the symmetrized coordinate is

\[
-A_{\rm odd},\qquad
A_{\rm odd}=\frac{(5-2\sqrt6)^2}{1-(5-2\sqrt6)}
=0.0113519212621508\ldots .
\]

Even granting the larger domain

\[
\Omega_{\rm odd}=\mathbb P^1\setminus
\{-A_{\rm odd},4,\infty\},
\]

the universal covering radius at \(0\) is only

\[
R_{\rm cov}
=(A_{\rm odd}+4)\frac{8m(1-m)K(m)K(1-m)}{\pi}
=0.195853208034680\ldots,
\]

where \(m=A_{\rm odd}/(A_{\rm odd}+4)\).  Hence

\[
\log R_{\rm cov}=-1.63038983894481\ldots .
\]

This is an upper bound obtained from a domain larger than the actual
continuation domain.  It is already below \(1\), before charging any
denominator growth.  A rescaling of the local coordinate rescales the
coefficient heights by the inverse amount and does not repair the
arithmetic--analytic balance.

## Conclusion for the logarithm target

**THEOREM.**  The identity

\[
\eta_2=\eta_3+\eta_5
\]

gives a rational, all-odd holonomic realization of
\((\log2)(\log3)/4\) and removes the exact binary denominator penalty of
the direct \((3,2)\) packet.

**BARRIER.**  The required triple Hadamard product creates a genuine next
cusp at \(x=5-2\sqrt6\), which becomes
\(-0.0113519\ldots\) after symmetrization.  Even the universal cover of a
strictly larger three-punctured domain has radius less than one.  Thus the
odd descent exchanges the even-denominator obstruction for a strictly
worse analytic-continuation obstruction.

**TARGET.**  A successful holonomic proof now needs an odd-parameter
addition formula implemented inside a lower-order packet whose error
cancels the \(5+2\sqrt6\) growth as well, or a construction not governed
by Hadamard products of the three Legendre sequences.  Merely optimizing
the contour or the covering map cannot close this model.
