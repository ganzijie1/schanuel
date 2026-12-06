# The square-system cost is the Hilbert function of the relation quotient

## 1. Saturated relation lattice

Let `xi=(xi_1,...,xi_t)` be a fixed complex point and let `V_D` be the
integer lattice of polynomials of total degree at most `D`.  Write

\[
 \operatorname{ev}_\xi:V_D\longrightarrow\mathbf C,
 \qquad P\longmapsto P(\xi),
\]

and

\[
 R_D=\ker(\operatorname{ev}_\xi).                    \tag{1.1}
\]

The subgroup `R_D` is saturated: if `nP in R_D` for a nonzero integer `n`,
then `P(xi)=0`, hence `P in R_D`.  Therefore

\[
 \Lambda_D=V_D/R_D                                  \tag{1.2}
\]

is a free abelian group.  Its rank is

\[
 h_\xi(D)=\dim_\mathbf Q
 \operatorname{span}_\mathbf Q\{\xi^\nu:|\nu|\le D\}. \tag{1.3}
\]

Evaluation descends to an injective homomorphism
`Lambda_D -> C`.

If `trdeg_Q Q(xi)=rho`, standard Hilbert-function theory gives

\[
 h_\xi(D)=O_\xi(D^\rho).                             \tag{1.4}
\]

Thus the relevant arithmetic dimension under a defect hypothesis is the
Hilbert function of the relation quotient, not the ambient number of
monomials.

## 2. Quotient full-system lemma

Choose a lattice basis `e_0,...,e_(h-1)` of `Lambda_D`, and put

\[
 \eta=(e_0(\xi),...,e_{h-1}(\xi)).                   \tag{2.1}
\]

Let `B=(b_ij) in M_h(Z)` have nonzero determinant and define quotient
forms

\[
 Q_i=\sum_j b_{ij}e_j,\qquad 0\le i<h.              \tag{2.2}
\]

Write the class of the constant polynomial as

\[
 [1]=\sum_jc_je_j,
 \qquad A_0=\max(1,\sum_j|c_j|).                    \tag{2.3}
\]

The factor `A_0` is necessary because `[1]` need not be primitive in the
filtered quotient lattice.  If `H=max(1,max|b_ij|)`, then

\[
 \boxed{
 \max_i|Q_i(\xi)|\ge\frac1{A_0h!H^{h-1}}.}          \tag{2.4}
\]

### Proof

Put `y=B eta`.  The adjugate identity gives

\[
 \eta=\frac{\operatorname{adj}(B)y}{\det B}.
\]

Every cofactor is at most `(h-1)!H^(h-1)`, and `|det B|>=1`.  Since
`1=sum_j c_j eta_j`, one has `||eta||_infinity>=A_0^(-1)`, and hence

\[
 1\le A_0h(h-1)!H^{h-1}||y||_infinity.
\]

This is (2.4).  `QED`

The lemma permits some values to be exactly zero only if the quotient rows
remain independent.  Since evaluation is injective on `Lambda_D`, a
nonzero quotient row never evaluates to zero.  Exact algebraic relations
have already been removed into `R_D`.

## 3. Effective standard-monomial realization

For the lemma to be useful, the quotient basis must have controlled lifts
back to ordinary polynomials.  Let

\[
 I_\xi=\{P\in\mathbf Q[X_1,...,X_t]:P(\xi)=0\}.
\]

Fix once and for all a rational Groebner basis of `I_xi`, clear its
denominators, and use the associated standard monomials.  In degree at most
`D` they form a `Q`-basis of the quotient.  Repeated polynomial reduction
has coefficient height at most `exp(O_xi(D))` after a fixed-degree Groebner
basis is chosen; a coarser `exp(poly_xi(D))` bound is already sufficient for
typing the ledger.

There is one integrality caveat.  The standard monomials need not themselves
be a `Z`-basis of `Lambda_D`; the index of the lattice they generate must be
included in the determinant/content bound.  Denote the logarithm of that
index, together with denominator clearing for the chosen reductions, by
`C_D`; include `log A_0` in this term.  The correct lifted form of (2.4) is then

\[
 \max_i|Q_i(\xi)|
 \ge \exp(-C_D)\,(h!H^{h-1})^{-1}.                  \tag{3.1}
\]

Equivalently, simultaneous upper bounds `|Q_i(xi)|<=exp(-S_D)` contradict
the defect quotient once

\[
 S_D>C_D+(h-1)\log H+\log(h!).                      \tag{3.2}
\]

Unlike a number-field norm, this is a one-embedding statement.  Its
discreteness comes from the integral quotient lattice.

## 4. What RGL must supply

The all-height RGL packet is locally square, but to apply (3.2) one must
construct a map

\[
 \mathcal Q_D:\Lambda_D\longrightarrow\mathbf Z^{h_\xi(D)}             \tag{4.1}
\]

whose coefficient matrix in an integral quotient basis is square and
invertible, and whose row evaluations at `xi` are simultaneously small.
The required ledger is:

\[
 \begin{array}{c|c}
 \text{quantity}&\text{required control}\\ \hline
 h_D& O(D^\rho)\\
 \log H_D&\text{height of corrected global packet}\\
 C_D&\text{relation-quotient denominator/content cost}\\
 S_D&\text{analytic smallness of every quotient row}
 \end{array}                                          \tag{4.2}
\]

and the strict inequality is

\[
 S_D>C_D+(h_D-1)\log H_D+\log(h_D!).                 \tag{4.3}
\]

RGL currently proves the local rank/noncancellation part that would make
`det Q_D` nonzero after a correct globalization.  It does not yet prove:

1. that the local packet descends to the relation quotient `Lambda_D`;
2. that its number of independent rows is exactly `h_D`;
3. that all those rows have one common analytic smallness estimate; or
4. the strict exponent inequality (4.3).

## 5. Relation to Philippon's criterion

Philippon's elimination criteria organize essentially the same mechanism
without choosing an explicit lattice basis: the Hilbert function, ideal
height, and local value of an eliminating ideal replace `h_D`, `C_D`, and
the left side of (3.1).  The quotient full-system lemma is therefore not a
new independence criterion; it is the elementary linear-algebra skeleton
that the present RGL packet would have to feed.

The advantage of writing it explicitly is that it prevents two recurrent
type errors:

* counting ambient monomials instead of the defect Hilbert function;
* treating a locally square Ferrers block as a globally square integral
  system on the relation quotient.

## 6. The next numerical decision

The next task is now a scale comparison, not another local rank proof.
For the actual global interpolation construction one must express

\[
 (h_D,\log H_D,C_D,S_D)                              \tag{6.1}
\]

in one common parameter and decide (4.3).  If the existing analytic gain is
only of the same order as `(h_D-1)log H_D+C_D`, no local determinant theorem
can repair the route.  If it has a strict surplus, the remaining work is the
explicit integral globalization map (4.1).
