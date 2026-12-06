# Note 2125. The relation ideal produces a full multi-form packet but only capacity-scale vanishing

## 1. Multiplication by the hypothetical relation

Let \(F\in K[X_1,\ldots,X_n]\) be the irreducible hypothetical relation of
degree \(d\), and put

\[
 Q(z)=F(L_1(z),\ldots,L_n(z)),\qquad Q(1)=0.         \tag{1.1}
\]

For a larger tensor degree \(D\ge d\), every monomial multiple

\[
 X^\mu F(X),\qquad |\mu|\le D-d,                     \tag{1.2}
\]

also vanishes at \(a\).  Since the polynomial ring is a domain,
multiplication by \(F\) is injective.  Thus (1.2) gives exactly

\[
\boxed{
 R_D=\binom{n+D-d}{n}}                               \tag{1.3}
\]

linearly independent algebraic specialization relations inside the
degree-\(D\) tensor packet.

On the G-function curve they become

\[
 G_\mu(z)=M_\mu(z)Q(z),\qquad |\mu|\le D-d.          \tag{1.4}
\]

The functions \(G_\mu\) are linearly independent over \(K(z)\), because
\(Q\) is not the zero function and the \(M_\mu\) are independent.
Nevertheless,

\[
 G_\mu(1)=0                                          \tag{1.5}
\]

for all \(R_D\) columns.  This is the first large two-point family genuinely
forced by one hypothetical polynomial relation.

## 2. Exact Wronskian factorization

For any nonzero function \(q\) and functions \(h_1,\ldots,h_R\), the
ordinary consecutive Wronskian satisfies

\[
\boxed{
 \operatorname{Wr}(qh_1,\ldots,qh_R)
 =q^R\operatorname{Wr}(h_1,\ldots,h_R).}             \tag{2.1}
\]

Indeed, the derivative column of \(qh\) is obtained from the derivative
column of \(h\) by a lower triangular matrix whose diagonal entries are all
\(q\); its determinant is \(q^R\).

Applying (2.1) gives

\[
 \operatorname{Wr}(G_\mu:|\mu|\le D-d)
 =Q(z)^{R_D}
 \operatorname{Wr}(M_\mu:|\mu|\le D-d).              \tag{2.2}
\]

If the selected endpoint zero is simple, then

\[
 \operatorname{ord}_{z=1}\operatorname{Wr}(G_\mu)
 \ge R_D,                                            \tag{2.3}
\]

with equality whenever the monomial Wronskian does not vanish at \(1\).
Adaptive generalized Wronskians may remove an accidental extra zero of the
second factor, but they cannot remove the common \(Q^{R_D}\) contribution.

## 3. Capacity comparison

As \(D\to\infty\) with fixed \(n,d\),

\[
 R_D={D^n\over n!}+O(D^{n-1}).                       \tag{3.1}
\]

Every \(G_\mu\) has logarithmic degree at most \(D\).  The D-property
multiplicity scale from Note 2122 is

\[
 C_\beta D^n.                                        \tag{3.2}
\]

Therefore the relation ideal produces endpoint vanishing of the optimal
power \(D^n\), but only with leading density \(1/n!\):

\[
 {R_D\over D^n}\longrightarrow{1\over n!}.           \tag{3.3}
\]

The known zero estimate has a field- and trajectory-dependent constant
\(C_\beta\), not a sharp universal constant below \(1/n!\).  Hence
(2.3) does not contradict the multiplicity theorem.

This explains why simple powers were too weak but also why the full ideal
packet is the correct next object: it reaches the right exponent.

## 4. Arithmetic jets of the packet

Every \(G_\mu\) is a polynomial of degree at most \(D\) in the \(L_i\).
Note 2123 therefore gives

\[
 q^kG_\mu^{(k)}(0)\in\mathcal O_K.                   \tag{4.1}
\]

Note 2124 gives the same integrality after removing the common endpoint
factor:

\[
 H_\mu(z)={G_\mu(z)\over z-1},\qquad
 q^kH_\mu^{(k)}(0)\in\mathcal O_K.                   \tag{4.2}
\]

Thus both the endpoint-zero packet and the divided packet admit
algebraic-integer adaptive jet determinants.  No new finite-place theorem
is needed to form them.

## 5. What the packet does and does not prove

The family (1.4) amplifies one relation into \(R_D\asymp D^n\) independent
functional forms and reaches the natural multiplicity exponent.  But all
endpoint zeros arise from the single common factor \(Q\).  Scheme
theoretically their ideal still has height one, matching the geometric
principal-ideal obstruction of Notes 2107 and 2119.

To obtain a contradiction one now needs one of:

1. a sharp multiplicity constant proving that the common-factor
   contribution \(R_D\) exceeds the permitted capacity;
2. extra endpoint cancellation after dividing by \(z-1\);
3. a determinant content gain large enough that the archimedean value of
   the divided packet falls below its norm threshold.

The first option is not provided by current D-property estimates.  The
second and third are the live two-point Hermite/Padé questions.

Run: python tools/check-note2125-relation-ideal-packet.py
