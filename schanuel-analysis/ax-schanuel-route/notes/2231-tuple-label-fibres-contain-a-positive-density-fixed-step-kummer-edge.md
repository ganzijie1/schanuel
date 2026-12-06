# Note 2231. Tuple-label fibres contain a positive-density fixed-step Kummer edge

## 1. The label construction has an exact edge, not just large fibres

Fix an embedding \(\sigma\) and use the relation from Definition 10.1(iii)
of arXiv:2611.39117:

\[
 \prod_{l=0}^{z-1}\sigma(\beta_{l,i})^{e_l}=a_i^A
 \qquad(1\le i\le n),                              \tag{1.1}
\]

where \(e\in\mathbf Z^z\setminus\{0\}\), \(A\ne0\). Change signs so
that \(e_{l_0}>0\). For \(c\in\{0,\ldots,Q-1\}^z\), the proof of
Proposition 10.4 defines

\[
 j(c)=\left\lfloor\frac{c_{l_0}}{e_{l_0}}\right\rfloor,
 \qquad c^*(c)=c-j(c)e,
 \qquad s_c=A j(c).                                \tag{1.2}
\]

Whenever both \(c\) and \(c+e\) lie in the box,

\[
 j(c+e)=j(c)+1,qquad c^*(c+e)=c^*(c).             \tag{1.3}
\]

Thus these two centers have exactly the same label and

\[
 s_{c+e}-s_c=A,qquad
 Y_{c+e}-Y_c=A L.                                  \tag{1.4}
\]

Exponentiating gives the coordinatewise algebraic identity

\[
 \boxed{
 \frac{\sigma(b_{c+e,i})}{\sigma(b_{c,i})}=a_i^A.} \tag{1.5}
\]

The edge is therefore a Kummer chord whose logarithmic displacement is
the target vector \(A L\).

## 2. Positive density and parameter order

Let \(B_Q=\{0,\ldots,Q-1\}^z\). A union bound over the coordinate
boundary strips gives

\[
 \#\{c\in B_Q:c+e\in B_Q\}
 \ge Q^z-\|e\|_1Q^{z-1}.                           \tag{2.1}
\]

In particular the edge density tends to one for fixed \(e\). There are
only finitely many embeddings, so \(\|e\|_1\) and \(|A|\) may be bounded
once and for all before \(Q\) and the interpolation parameter \(H\) are
chosen.

This is materially stronger than the estimate that there are only
\(O(Q^{z-1})\) labels. It supplies, at every embedding, a fixed-step
translation on almost every center. Adding the edge orientation or the
integer \(A\) to an analytic label multiplies its capacity by a constant
independent of \(H\); it does not create the \(H^{m+1}\) group count of
Note 2230.

The adapted edge direction may be different at different embeddings.
That is compatible with an all-place determinant estimate: one may use a
different determinant-preserving permutation or unimodular finite-
difference basis after applying each embedding, just as Proposition 12.3
uses different label maps at different embeddings. The algebraic minor
itself remains the same.

## 3. Consequence for ACCI

The remaining issue is no longer the existence or density of a Kummer
direction. It is to convert (1.5) into the polynomial relation
\(P(L)=0\) inside the same selected minor.

Note 2232 performs the first exact conversion: a \(2\times2\) Pluecker
coordinate formed from the two center rows and two adjacent frequency
columns has normalized value \(a_i^{-A}-1\). Hence a homogeneous
truncated-log kernel on Pluecker coordinates approximates \(-A L_i\)
using only algebraic entries of the reference matrix.

## 4. Verification

Run

```text
python tools/check-note2231-fixed-step-fibres.py
```

Primary source: <https://arxiv.org/html/2611.39117>, Definition 10.1 and
the proof of Proposition 10.4.
