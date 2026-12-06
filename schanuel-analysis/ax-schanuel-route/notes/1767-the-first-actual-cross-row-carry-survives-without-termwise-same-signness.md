# Note 1767. The first actual cross-row carry survives without termwise same-signness

## 1. Result

The abstract carry collision isolated in Note 1763 occurs in the literal
Hermite row transition, but its first tied coefficient does not cancel.
For positive real `alpha` and `b>1`, the combined scalar-weight-two
coefficient is strictly negative.

Termwise same-signness is nevertheless false: the row-one quadratic
allocation and row-two linear allocation can have opposite signs.  Hence
ECT or strict total positivity cannot prove the global theorem merely by
orienting every Cauchy--Binet summand separately.  The surviving sign is a
grouped identity produced by the rank-one Darboux boundary of Note 1764.

This proves survival of the first carry only.  It does not yet give an
all-row grouped-positivity recurrence or a global economic square minor.

## 2. The literal two-row transition

Use independent row variables `U,V`.  The first clean factor is

\[
 S_1(t)=\begin{pmatrix}
 t+1/(b-1)&-1/(b-1)\\
 b/(b-1)&t-b/(b-1)
 \end{pmatrix}.                                  \tag{2.1}
\]

At the row-one adjacent nodes `alpha,alpha+1`, form the actual transformed
pivot matrix

\[
 P_U=\bigl(S_1(\alpha)(1,U)^t,
 S_1(\alpha+1)(1,bU)^t\bigr).                  \tag{2.2}
\]

Use the fraction-free Note1764 factor

\[
 \widehat Q_U(t)=P_U
 \begin{pmatrix}t-\alpha&0\\0&t-\alpha-1\end{pmatrix}
 \operatorname {adj}P_U,
 \qquad S_2=\widehat Q_US_1.                    \tag{2.3}
\]

The next-row adjacent determinant is

\[
 D(U,V)=\det\bigl(
 S_2(2\alpha)(1,V)^t,
 S_2(2\alpha+1)(1,bV)^t\bigr).                 \tag{2.4}
\]

Its denominator is `(b-1)^2`.  Let `N(U,V)=(b-1)^2D(U,V)` and write
`c_20=[U^2]N`, `c_01=[V]N`.  Under the actual specialization

\[
 U=\Theta,\qquad V=\Theta^2,                    \tag{2.5}
\]

these are precisely the two allocations of total scalar weight two.

## 3. Exact grouped coefficient

Put `q=b-1>0`.  Direct fraction-free expansion and collection give

\[
 \boxed{c_{20}+c_{01}=-\alpha^2b\,P_\alpha(q)}, \tag{3.1}
\]

where

\[
 \begin{aligned}
 P_\alpha(q)={}&\alpha^2(\alpha+1)^2q^3\\
 &+2(2\alpha+1)((\alpha-1)^2+2)q^2\\
 &+6(-\alpha^2+4\alpha+1)q+16\alpha.
 \end{aligned}                                  \tag{3.2}
\]

This polynomial is positive for every `alpha>0,q>0`.  If its linear
coefficient is nonnegative, every displayed coefficient is positive.  If
the linear coefficient is negative, then `alpha>2+sqrt(5)`.  The quadratic
part

\[
 Bq^2+Cq+16\alpha                            \tag{3.3}
\]

has `B>0` and discriminant

\[
 C^2-64\alpha B
 =-4(5\alpha^2-4\alpha+3)
     (11\alpha^2+4\alpha-3)<0.                 \tag{3.4}
\]

It is therefore positive, and adding the positive cubic term proves
`P_alpha(q)>0`.  Equation (3.1) follows.

Thus the first diagonal carry fibre is not in the kernel of diagonal
specialization.  The abstract determinant `V-U^2` from Note1763 remains a
valid warning about the insufficiency of local nonvanishing alone, but it
is not the value taken by this Hermite packet.

## 4. Termwise total positivity is not the explanation

The individual coefficient `c_01` factors as

\[
 c_{01}=2\alpha^2b^2
 \{2\alpha^2(b-1)-\alpha(b+1)-(b-1)\}.          \tag{4.1}
\]

It changes sign in the positive chamber.  For example, at
`alpha=3/2`,

\[
 \begin{array}{c|cc}
 b&c_{20}&c_{01}\\ \hline
 2&-11601/32&-18\\
 3&-14661/8&81/2.
 \end{array}                                    \tag{4.2}
\]

The relative signs oppose at `b=3`, while their sum remains negative by
(3.1).  Since the inequalities are strict, the same behavior occurs for
irrational `alpha` in a neighborhood of `3/2`.

Therefore no proof can simply assert that all tied allocations have the
same sign after ECT ordering.  What is positive is the grouped carry sum,
not each allocation.

## 5. Interpretation through the rank-one boundary

Note1764 writes every adjacent update as a forced square multiple of the
old symplectic state plus one separable boundary tensor.  In the present
packet, `c_20` is the old quadratic channel and `c_01` is the first new
boundary carry into the same scalar degree.  Formula (3.1) shows that their
sum has a hidden positive normal form even though their raw orientations
differ.

The next precise target is consequently:

> **Grouped rank-one carry lemma.**  After each ordered real ECT pivot
> interval, collect all separable boundary allocations with the same
> scalar layer weight.  Their oriented sum has a fixed nonzero sign, or
> admits a triangular recurrence with a fixed-sign leading coefficient.

Proving this lemma would replace the exponentially large carry state of
Note1763 by one scalar grouped state per actual coefficient degree, which
is compatible with an `O(r^2)` global minor.  Equation (3.1) proves only
its first nontrivial case.

## 6. Checker

`tools/check-first-actual-cross-row-carry.py` reconstructs the two literal
fraction-free Darboux steps, extracts `c_20,c_01`, verifies (3.1)--(3.4),
and checks the sign change (4.2) exactly.
