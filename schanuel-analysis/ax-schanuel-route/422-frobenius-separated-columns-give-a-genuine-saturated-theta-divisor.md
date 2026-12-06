# Frobenius-separated columns give a genuine saturated theta divisor

## 1. The two common-weight columns

Let (p\ge5) be prime, put

\[
 n_p=\frac{p(p-1)}2,
\]

and form the same-weight integral theta columns

\[
 P_p=L^{n_p}\widetilde G_6,
 \qquad
 Q_p=\widetilde G_{6+p(p-1)},
 \qquad L=2X-Y.                                         \tag{1.1}
\]

Let

\[
 g_p=\operatorname{content}(P_p\wedge Q_p),
 \qquad
 d_p=\operatorname{content}(P_pQ_p'-Q_pP_p').           \tag{1.2}
\]

As in Note 421, (g_p\mid d_p).  The issue is whether the quotient contains
a genuinely new prime.

## 2. Frobenius beats source saturation

### THEOREM 2.1

For every prime (p\ge5),

\[
 \boxed{p\nmid g_p,\qquad p\mid d_p.}                   \tag{2.1}
\]

In particular, the saturated Wronskian map has Smith gain divisible by (p):

\[
 p\mid\frac{d_p}{g_p}.                                  \tag{2.2}
\]

### Proof

Let (A_p) be the level-four pullback of the Hasse invariant.  The
coefficientwise Eisenstein congruence and the q-expansion principle give

\[
 \widetilde G_{6+p(p-1)}
 \equiv c_pA_p^p\widetilde G_6\pmod p,                  \tag{2.3}
\]

where (c_p\ne0) accounts for harmless powers of two.  Also

\[
 L^{n_p}=\left(L^{(p-1)/2}\right)^p\pmod p.             \tag{2.4}
\]

Thus, after writing

\[
 U=L^{(p-1)/2},\qquad V=A_p,
\]

the two columns reduce to nonzero scalar multiples of

\[
 \widetilde G_6U^p,qquad \widetilde G_6V^p.             \tag{2.5}
\]

They are linearly independent over (\mathbb F_p).  Indeed, the Hasse
invariant has q-expansion (1) modulo (p), whereas

\[
 L=\frac{G_4}{G_2}=1+24q^2+O(q^4),
\]

so

\[
 U=1+12(p-1)q^2+O(q^4)
 \equiv1-12q^2+O(q^4)\not\equiv1\pmod p                \tag{2.6}
\]

for (p\ge5).  Hence some source (2\times2) coefficient minor is nonzero
modulo (p), proving (p\nmid g_p).

On the other hand, differentiating (2.5) in characteristic (p) kills both
(U^p) and (V^p).  The derivatives of the common factor
(\widetilde G_6) cancel in the Wronskian, so

\[
 P_pQ_p'-Q_pP_p'\equiv0\pmod p.                         \tag{2.7}
\]

Every output coefficient is divisible by (p), proving (p\mid d_p).
\(\square\)

This differs fundamentally from Note 410: there the two source columns were
already proportional modulo (p).  Here they remain independent, but their
ratio is a nonconstant (p)-th power, which the first jet cannot see.

## 3. Exact checks

`check-frobenius-saturated-theta-divisor.py` verifies the complete integer
source and target contents for

\[
 p=5,7,11,13,17.
\]

In every case (p\nmid g_p) and (p\mid d_p/g_p).  The prime (p=3) is an
exception: its source wedge already contains the factor three.

## 4. Size of a direct-sum use

The weight gap in (1.1) is (p(p-1)), or (n_p\asymp p^2/2) theta degrees.
If these two-column carriers are merely placed disjointly along a degree-(m)
ordered-word flag, their guaranteed logarithmic gain has the shape

\[
 m^3\sum_{p\le\sqrt m}\frac{\log p}{p(p-1)}=O(m^3),     \tag{4.1}
\]

because the prime sum converges.  This is a genuine gain, but it lacks the
extra (\log m) that the invalid balanced-carrier count appeared to provide.

### LIVE TARGET 4.1

Construct one overlapping multilevel determinant in which the same theta
levels support the Frobenius collisions for many (p) and (p)-power
periods simultaneously.  Its Smith gain must be measured after source
saturation.  A successful block should recover a divergent prime sum, rather
than the convergent direct-sum sum in (4.1).

This is the precise source-saturated formulation of the proposed multilevel
theta lift.

