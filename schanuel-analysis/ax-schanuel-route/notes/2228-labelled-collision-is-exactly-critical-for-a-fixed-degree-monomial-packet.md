# Note 2228. Labelled collision is exactly critical for a fixed-degree monomial packet

## 1. The apparent quadratic obstruction is false

Let

\[
 M_d=\binom{n+d}{n}
\]

be the number of monomials of degree at most \(d\) in \(n\) variables.
If an entry of an integer interpolation matrix has logarithmic height
\(O(d)\), the adjugate cost is not \(O(M_d^2)\). It is

\[
 O(M_d d)=O(d^{n+1}).                              \tag{1.1}
\]

The extra factor \(M_d\) comes from the size of a cofactor and the factor
\(d\) from the height of one entry. Confusing the entry height with the
matrix dimension produces the spurious \(M_d^2\) barrier.

## 2. The collision exponent has exactly the same scale

Lemma 12.2 of arXiv:2611.39117 gives, for Taylor dimension \(n=k+1\),

\[
 W(R,G)\ge c_0 R^{1+1/n}G^{-1/n},                 \tag{2.1}
\]

when \(R\) occupied rows are distributed among at most \(G\) groups
(up to the occupancy constant \(\eta^{1+1/n}\)). Put \(R=M_d\). For
bounded \(G\),

\[
 W(M_d,G)\asymp d^{n+1},                           \tag{2.2}
\]

which is exactly the scale in (1.1). More precisely,

\[
 \frac{M_d^{1+1/n}G^{-1/n}}{M_d d}
 =\frac{M_d^{1/n}}{dG^{1/n}}
 \longrightarrow \frac{1}{(n!G)^{1/n}}.           \tag{2.3}
\]

Thus labelled collision is **critical**, not subcritical. It does not
win automatically, but it is strong enough for the leading constants to
decide the comparison.

## 3. Why the reference construction can amplify the constant

The reference paper does not keep the group count bounded. It has
\(N D_A(H)\) groups, but simultaneously has enough rows that

\[
 \Gamma_H=
 \frac{c_0\eta^{1+1/n}}{H}
 \left(\frac{M_H}{N D_A(H)}\right)^{1/n}            \tag{3.1}
\]

has a positive limit. Proposition 12.3 then supplies a total negative
term \(\Gamma_H M_HH\), again the full height scale.

More importantly, Lemma 13.2 makes the quantity controlling \(\Gamma\)
arbitrarily large by first increasing its auxiliary parameter \(T\). In
the notation of that paper the decisive factor contains
\((K/N)^{1/n}\), together with the declared weight factors. The proof
makes the complete ratio grow exponentially in \(T\), while its displayed
denominator is only polynomial in \(T\).

For a contradiction to Schanuel, an assumed polynomial relation \(P\)
has one fixed degree \(d\). We are therefore allowed to choose \(T\) and
the separated interpolation weights *after* \(P\) and \(d\) are fixed.
No estimate uniform in all degrees is required.

## 4. The exact remaining bridge

The scaling audit leaves a concrete algebraicity-preserving packet
attachment problem (APPA):

1. from \(P(u)=0\), construct an algebraic integer interpolation matrix
   whose columns contain the complete monomial vector
   \((u^\alpha)_{|\alpha|\le d}\), without inserting \(u\) as a matrix
   coefficient;
2. make the rows enter the groups \((\mu,a)\) of Lemma 12.2, so the
   collision estimate applies to every selected minor;
3. prove that at least one selected minor remains nonzero after this
   attachment;
4. bound the attachment's finite-place and all-embedding cost by a fixed
   constant \(C(P)M_HH\); then choose \(T\) so that

\[
 \Gamma>C(P)+E_{\rm ar}+E_{\rm an}+1.              \tag{4.1}
\]

The source paper proves the last comparison once such a packet is inside
its algebraic matrix. What it does not provide is item 1: its columns
encode linear forms in logarithms, not a polynomial relation among the
logarithms.

Hence the obstruction after Note 2227 is not lack of asymptotic analytic
power. It is the algebraic construction and nonvanishing of APPA.

## 5. Verification

Run

```text
python tools/check-note2228-critical-collision-scale.py
```

The checker verifies (2.3), the exact finite-degree ratios, and the
convex group bound used in (2.1).

Primary source: <https://arxiv.org/html/2611.39117>, Lemma 12.2,
Proposition 12.3, and Lemma 13.2.
