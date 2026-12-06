# Note 1779. The square channel needs a triple-Hadamard alignment

## 1. Question and verdict

Put

\[
 L_1=\log 2,\qquad L_2=\log(3/2),\qquad
 \eta_a={L_1\over2},\quad \eta_b={L_2\over2},
 \quad (a,b)=(3,5).
\]

Then

\[
 {1\over4}(\log2)(\log3)=\eta_a^2+\eta_a\eta_b.       \tag{1.1}
\]

This note asks for the smallest CDT-style auxiliary that would turn the
hypothesis \((\log2)(\log3)\in\mathbf Q\) into a rational
overconvergent \(G\)-function.

There is a sharp algebraic answer inside the diagonal-Hadamard framework.

* Merely adjoining a square packet to CDT's product packet does **not**
  work. The two limiting constants multiply different dominant
  coefficient sequences.
* The least common Hadamard base has multiplicity vector \((2,1)\).
  Consequently the first packet that the single rational relation can
  actually rationalize is a triple, not a pair.
* This triple still has squared-lcm denominators. Thus the first
  obstruction is not an automatic increase from arithmetic exponent
  two to exponent three.
* The price is analytic: the possible finite singular set has six
  products, all six lying in the intermediate region for \((a,b)=(3,5)\).
  CDT's old near-diagonal contour supplies no admissibility proof for
  this packet.
* A deliberately optimistic rank-\(27\) ledger still has a positive
  numerical surplus of at least \(0.2906425\). Hence slope numerology
  does not rule out the idea. That rank-\(27\) object is nevertheless
  unavailable, because the proposed two-component degree-two packet is
  not rational and componentwise overconvergent.

The missing result is therefore a new triple-Hadamard differential and
functional-independence theorem together with a new contour. No such
theorem is asserted here.

## 2. Why two degree-two components do not assemble

Write

\[
 A_c=A(c,x)=\sum u_n(c)x^n,\qquad
 H_c=H(c,x)=\sum v_n(c)x^n,
\]

and \(E_c=H_c-\eta_cA_c\). CDT prove that \(E_c\) overconverges
through the small singularity of \(A_c\).

The natural square and mixed channels are

\[
\begin{aligned}
 S_{aa}&=H_a\star H_a-\eta_a^2(A_a\star A_a),\\
 S_{ab}&=H_a\star H_b-\eta_a\eta_b(A_a\star A_b).
                                                               \tag{2.1}
\end{aligned}
\]

Each is overconvergent, but neither has rational coefficients unless its
own limiting constant is rational. Relation (1.1) only says that the
sum of the two constants is rational.

This cannot be repaired by viewing (2.1) as a two-component
Hermite--Padé vector. Componentwise analytic continuation cannot cancel
a branch in one coordinate against a branch in another coordinate.
More concretely, the dominant sequences

\[
 u_n(a)^2,\qquad u_n(a)u_n(b)                              \tag{2.2}
\]

are different: their ratio is already \(1\) at \(n=0\) and \(a/b\ne1\)
at \(n=1\). Cancellation in a rational vector therefore imposes
the two separate equations

\[
 c_{aa,0}+c_{aa,1}\eta_a^2=0,\qquad
 c_{ab,0}+c_{ab,1}\eta_a\eta_b=0,                          \tag{2.3}
\]

not their sum. The single relation (1.1) supplies neither equation.

There is also a useful monomial proof of minimality. Record a Hadamard
base by the multiplicities of \(A_a,A_b\). The square and product bases
in (2.2) have exponent vectors

\[
                         (2,0),\qquad(1,1).                 \tag{2.4}
\]

Their coordinatewise least common upper bound is \((2,1)\). No
degree-two diagonal-Hadamard monomial can align them; total degree three
is necessary and sufficient. This is an exact obstruction within this
specified class of auxiliaries. It is not a no-go theorem for every
possible multivariable Hermite--Padé construction.

## 3. The minimal aligned scalar packet

Let \(q=\eta_a^2+\eta_a\eta_b\in\mathbf Q\) under the contradiction
hypothesis. The minimal aligned expression is

\[
\boxed{
 P=
 H_a\star H_a\star A_b+
 H_a\star H_b\star A_a-
 q\,A_a\star A_a\star A_b.}                                \tag{3.1}
\]

All three terms in (3.1) have rational coefficients. They have the same
dominant base \(A_a\star A_a\star A_b\), and expansion with
\(H_c=\eta_cA_c+E_c\) cancels that base by the definition of \(q\).
Every surviving monomial contains at least one \(E\)-factor. The same
Hadamard overconvergence argument used by CDT therefore proves
overconvergence past the smallest triple product, subject to the usual
choice of continuation paths.

The denominator count is equally direct:

\[
\begin{aligned}
 [1,\ldots,n]^2v_n(a)^2u_n(b)&\in\mathbf Z,\\
 [1,\ldots,n]^2v_n(a)v_n(b)u_n(a)&\in\mathbf Z.
\end{aligned}
\]

Thus

\[
                  [1,\ldots,n]^2[x^n]P\in\mathbf Z.         \tag{3.2}
\]

The triple has not increased the principal lcm exponent. Its full
\(A/H\) monomial closure has exactly six raw coefficient channels:

\[
 H_a^{\star i}\star A_a^{\star(2-i)}
 \star H_b^{\star j}\star A_b^{\star(1-j)},
 \quad 0\le i\le2,\quad0\le j\le1.                         \tag{3.3}
\]

This six is the exact raw channel count. Linear independence of all six
is not being claimed. In particular, the count must not be confused
with the order of the minimal scalar differential operator after
Hadamard convolution and \(Y_0(2)\) symmetrization; that order has not
been proved here.

## 4. The six possible finite products

Let

\[
 a_\pm=a\pm\sqrt{a^2-1},\qquad b_\pm=b\pm\sqrt{b^2-1}.
\]

Because \(a_-a_+=1\), the eight signed triple products have six distinct
values:

\[
 a_-^2b_-,\ a_-^2b_+,\ b_-,\ b_+,\ a_+^2b_-,\ a_+^2b_+.
                                                               \tag{4.1}
\]

These are the possible finite Hadamard singularities before proving
that any are apparent. Under CDT's quotient coordinate
\(Y(z)=z^2/(z-1)\), the values for \((a,b)=(3,5)\) are

\[
\begin{array}{c|r|r}
\text{product}&z&Y(z)\\ \hline
a_-^2b_-&0.00297376629235&-0.00000886966226419\\
a_-^2b_+&0.291398748936&-0.119832177482\\
b_-&0.101020514434&-0.0113519212622\\
b_+&9.89897948557&11.0113519213\\
a_+^2b_-&3.43172372445&4.84295465087\\
a_+^2b_+&336.273903760&337.276886396
\end{array}                                                   \tag{4.2}
\]

None has the CDT near-diagonal pattern “one below
\(10^{-12}/16\), all others beyond \(10^6\).” In fact all six lie in
the intervening annulus. Therefore Appendix A.6's old lune argument
does not certify \(h\circ\psi\) for (3.1). This statement is deliberately
weaker than claiming that every point in (4.2) is a genuine singularity
of the special linear combination or that the old map necessarily hits
all of them; either stronger assertion needs a new local-monodromy
calculation.

## 5. What rank is actually known

For CDT's double product, the symmetrized homogeneous operator has order
four. Four derivatives and six integrals of the unlikely function,
together with seven pure functions, give rank

\[
                         4+6+7=17.                          \tag{5.1}
\]

For (3.1), only the raw six-channel closure (3.3) is presently proved;
its differential rank is not.
A proof must still compute a minimal annihilator after symmetrization,
identify genuine versus apparent singularities, prove the analogue of
CDT's resultant-based functional independence, and state the resulting
number of derivative and integral channels.

There is finite-field evidence, not a theorem, about the unsymmetrized
base sequence

\[
                         c_n=P_n(3)^2P_n(5).                 \tag{5.2}
\]

Using 240 terms modulo \(10^9+7\), a polynomial-coefficient recurrence
search finds no relation with shift order at most five and coefficient
degree at most twenty; the first relation in that search appears at
shift order six and degree eleven. This bounded search neither proves
minimality outside its box nor identifies the differential order after
symmetrization. It is recorded only to prevent silently reusing CDT's
order-four operator.

## 6. The optimistic rank-27 slope audit

It is still informative to grant the strongest inexpensive fiction:
retain CDT's 17 functions and append a second copy of its ten-channel
unlikely block. This gives \(M=27\). This is precisely the two-component
model ruled out in Section 2, so the following is a numerical stress
test, not a construction.

The denominator row sums then have multiplicities

\[
 \sigma=0\ (1\text{ time}),\qquad
 \sigma=2\ (2\text{ times}),\qquad
 \sigma=4\ (24\text{ times}).
\]

CDT's exact convex formula gives

\[
\tau^\flat_{27}
 ={2(3+5)+4(7+9+\cdots+53)\over27^2}
 ={2896\over729}=3.972565157750\ldots .                     \tag{6.1}
\]

The added-integration vector has fifteen entries equal to one. Evaluating
CDT's minimization functional at the admissible rational point
\(\xi=12/7\) gives

\[
 I_{12/7}^{27}(12/7)={44842321\over720720}
\]

and therefore the rigorous upper estimate

\[
\tau^\sharp_{27}
\le {2\over27^2}\left(15{12\over7}
       +I_{12/7}^{27}(12/7)\right)
={63375121\over262702440}.                                  \tag{6.2}
\]

Consequently

\[
\tau_{27}\le
 {1106977681\over262702440}
 =4.213808143541\ldots .                                    \tag{6.3}
\]

If one additionally grants the old map and its coarse
\(\mathcal B(\varphi)<10\), then

\[
\begin{aligned}
\log\left(256{1287\over2516}\right)-\tau_{27}
   &\ge0.661012890715\ldots,\\
0.661012890715\ldots-{10\over27}
   &\ge\boxed{0.290642520344\ldots}>0.                       \tag{6.4}
\end{aligned}
\]

Thus the optimistic enlarged rank improves, rather than destroys, the
coarse slope surplus. But both grants are false or unproved: Section 2
blocks the rank-\(27\) rational packet, and Section 4 blocks reuse of the
old contour certification.

## 7. Exact next theorem

A genuine CDT-style route through (3.1) needs the following package.

* A symmetrized operator \(\mathcal L_3\) annihilating the triple base,
  with proved order \(r_3\), singular divisor, and local exponents.
* A rational relation packet \(G_3\) descending from (3.1), with
  denominator type \([1,\ldots,2n]^2\).
* A resultant or monodromy proof producing \(M_3\) functionally
  independent pure/derivative/integral functions.
* An admissible map for the complete genuine subset of (4.2).
* The strict inequality

\[
 \boxed{\mathcal B(\varphi_3)
 <M_3\bigl(\log|\varphi_3'(0)|-\tau_3\bigr).}                \tag{7.1}
\]

Equation (3.2) says there is no unavoidable principal-lcm loss at the
first step. Equations (4.2) and (7.1) locate the present obstruction:
the new differential singularity geometry and its functional rank must
be proved together. Calling the construction “two-dimensional
Hermite--Padé” does not supply either theorem.

## 8. Sources and reproducibility

The primary source is F. Calegari, V. Dimitrov, and Y. Tang,
*The linear independence of \((1,\zeta(2),L(2,\chi_{-3}))\)*,
especially Sections 14.1--14.5 and “Avenues from Hermite--Padé
constructions,” [arXiv:2408.15403v2](https://arxiv.org/abs/2408.15403).
The authors themselves suggest simultaneous approximation of several
logarithms as a possible direction and cite:

* G. Rhin and P. Toffin, *Approximants de Padé simultanés de logarithmes*,
  J. Number Theory **24** (1986), 284--297;
* S. David, N. Hirata-Kohno, and M. Kawashima, *Linear forms in
  polylogarithms*, Ann. Sc. Norm. Super. Pisa **23** (2022), 1447--1490.

The command

    python tools/check-joint-square-product-packet.py

recomputes (4.2) and (6.1)--(6.4). The optional bounded recurrence
experiment is

    python tools/check-joint-square-product-packet.py --recurrence-probe

and is explicitly labelled computational evidence rather than proof.
