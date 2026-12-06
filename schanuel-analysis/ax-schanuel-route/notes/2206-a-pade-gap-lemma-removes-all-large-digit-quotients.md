# Note 2206. A Padé gap lemma removes all large digit quotients

## 1. The small beta polynomial has a first-order differential equation

Put

\[
 R(X)=1-6X+X^2,
 \qquad
 G_p(X)=\sum_{a=0}^{p-1}B_aX^a\in\mathbf F_p[X].
\]

Here (p) is odd and the denominators of (B_a), (a<p), are
(p)-units.  The convolution in Note 2203, or equivalently the
generating-series identity

\[
 B(X)=-2A(X)\int_0^X A(T)\,dT,
 \qquad A(X)=R(X)^{-1/2},
\]

gives

\[
 \boxed{R G_p'-(3-X)G_p=-2+2X^{p-1}.}               \tag{1.1}
\]

In particular (B_0=B_{p-1}=0) and (B_1=B_{p-2}=-2).  The same
identity holds for

\[
 \sum_{a=0}^{p-1}(A_aS+B_a)X^a\in\mathbf F_p(S)[X], \tag{1.2}
\]

which is useful in the initial lcm layer where the logarithmic
coefficient has not yet vanished.

## 2. A forbidden coefficient gap

Let (D\in\mathbf F_p[X]), (D(0)\ne0), and write (c=\deg D<p/2).
There is no interval (0\le u\le v\le p-2) such that

\[
 [X^k]DG_p=0\quad(u\le k\le v),
 \qquad
 v>\max(u+c,2c).                                    \tag{2.1}
\]

Indeed, let (N) be the part of (DG_p) below degree (u).  The
assumed gap says

\[
 G_p-N/D=O(X^{v+1}).                                 \tag{2.2}
\]

Applying (1.1), clearing (D^2), and ignoring the term of degree
(p-1>v), shows that

\[
 W=R(N'D-ND')-(3-X)ND+2D^2                         \tag{2.3}
\]

is divisible by (X^v).  But

\[
 \deg W\le\max(u+c,2c)<v,
\]

so (W=0).  Thus (Y=N/D) would be a rational solution of

\[
 RY'-(3-X)Y=-2.                                     \tag{2.4}

No such low-height rational solution exists.  A pole away from a root
of (R) is impossible.  At a root of (R), a pole of order (k<c<p/2)
has nonzero leading coefficient proportional to (1-2k).  Hence (Y)
has no finite poles and is a polynomial.  At infinity a polynomial of
degree (n<p-1) contributes the nonzero leading coefficient (n+1),
again a contradiction.  Factors (X^t) in a prospective multiplier
are removed first; this only shortens its degree and shifts the gap, so
the same criterion applies.

This is the missing rigorous version of the Padé-normality heuristic:
a sufficiently long middle gap in a beta convolution is impossible.

## 3. Cartier sections of a row relation

Let (q=p^e), and put

\[
 H_q(X)=\sum_{b=0}^{q-1}A_bX^b
       =R(X)^{(q-1)/2}\pmod p.                       \tag{3.1}
\]

The digit sequence in a fixed lcm layer has generating polynomial

\[
 F_{p,q}(X)=H_q(X)G_p(X^q),                          \tag{3.2}
\]

because ([X^{aq+b}]F_{p,q}=A_bB_a).  If (h) rows have a relation
(lambda_0,\ldots,\lambda_{h-1}), set

\[
 \Lambda(X)=\sum_{i=0}^{h-1}\lambda_iX^{h-1-i}.
\]

Vanishing on (L) consecutive columns is exactly a coefficient gap

\[
 [X^k]\Lambda F_{p,q}=0,
 \qquad h\le k\le h+L-1.                            \tag{3.3}

Write (C=\Lambda H_q=\sum_{r=0}^{q-1}X^rC_r(X^q)).  Every nonzero
Cartier section (C_rG_p) inherits the gap

\[
 U_r=\left\lceil\frac{h-r}{q}\right\rceil,
 \qquad
 V_r=\left\lfloor\frac{h+L-1-r}{q}\right\rfloor.  \tag{3.4}

Moreover

\[
 \deg C_r\le
 \left\lfloor\frac{h+q-2-r}{q}\right\rfloor.       \tag{3.5}

Equations (2.1), (3.4), and (3.5) now give a purely integral rank
criterion; no nonvanishing assumption on the individual (B_a) is
used.

## 4. Consequences for ODBS

Let (Q) be the least (p)-power strictly larger than (m), and write
(q=Q/p).  The endpoint interval is ([m,3m)).

* If (Q\le2m), Note 2205's (Q)-threshold window already gives full
  rank.
* If (2m<Q<3m), put (d=Q-2m).  The columns after (Q) give an
  anti-triangular rank-(m-d) block on the bottom (m-d) rows.  It
  remains to give rank (d) on the top rows using the (q)-layer.  If
  (d\le q), the first (q)-threshold is again anti-triangular.  If
  (d>q), use (3.3) with
  (h=d) and (L=Q-m=(Q+d)/2).  Put (a=\lfloor d/q\rfloor).  Then
  (1\le a\le(p-1)/3), while every Cartier section satisfies
  
  \[
  U_r\le a+1,quad \deg C_r\le a+1,quad
  \min(V_r,p-2)\ge
  \min\left(\left\lfloor\frac{p+3a-2}{2}\right\rfloor,p-2\right).
  \]
  
  For (p\ge11) the last member is strictly larger than (2a+2), so
  the gap lemma forces every (C_r=0), hence (Lambda=0).  For (p=3)
  one always has (d<q).  Thus the crossing case is proved for
  (p=3) and every (p\ge11); only (p=5,7) with (d>q) remains.
* If (Q\ge3m), the whole width lies in the (q)-layer.  Apply (3.3)
  with (h=m,L=2m), and put (a=\lfloor m/q\rfloor).  Whenever
  (a\ge4), one has
  
  \[
  U_r,\deg C_r\le a+1,qquad
  \min(V_r,p-2)\ge3a-1>2a+2,
  \]
  
  so this stable-layer case is also full rank.

Consequently the all-order ODBS problem is reduced to the following
finite list of digit-quotient types:

\[
 \boxed{
 \begin{array}{ll}
 p=5,7 &: 2m<Q<3m,\ d>q,\\
 \text{all odd }p &: Q\ge3m,\ \lfloor m/q\rfloor\le3.
 \end{array}}                                      \tag{4.1}
\]

The word “finite” refers to quotient states, not to finitely many
orders: (q=p^e) is still arbitrary.  A Cartier-state induction is
still required for (4.1).  Thus this note is a strict reduction of
ODBS, not a claim that ODBS or Schanuel's conjecture is proved.

## 5. Verification

Run

```text
python tools/check-note2206-pade-gap-reduction.py
```

The checker verifies (1.1), the Cartier factorization, all floor
inequalities used above, and the claimed rank regions over a broad
finite range independently of the inequalities.

