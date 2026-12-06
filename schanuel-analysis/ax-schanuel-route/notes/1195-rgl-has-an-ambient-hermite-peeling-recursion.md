# RGL has an ambient Hermite peeling recursion

The low-prefix rank of Note 1193 is controlled by the full finite wall:
intersecting only the two images truncated at `Q<Q_h` leaves many spurious
low jets.  Nevertheless the dependence on the ambient Hermite level has a
clean recursion.

## 1. Guard-rank function

Fix `q=s-v` and let `Q_h` be the first saturated radial coordinate.  For
`0<=g<=B-Q_h`, impose the common-image equation only on complete radial
fibres

\[
                         Q<Q_h+g.                     \tag{1}
\]

Let `R_(s,q)(g)` be the dimension of the induced common image on the low
prefix `Q<Q_h`.  Thus

* `R_(s,q)(0)` is the intersection dimension of the two naively truncated
  images;
* `R_(s,q)(B-Q_h)` is the genuine globally extendable low-prefix rank.

The elementary parameter formulas are

\[
 Q_h=2s+1+q^2+3q,                                    \tag{2}
\]

\[
 D_{s,q}:=B-Q_h=s(s+1)-q(q+3).                       \tag{3}
\]

If `v>1`, then

\[
 D_{s,q}-D_{s-1,q}=2s.                               \tag{4}
\]

## 2. Observed peeling identity

Every audited page satisfies

\[
 \boxed{R_{s,q}(2s+g)=R_{s-1,q}(g)
 \quad(0\le g\le D_{s-1,q}).}                        \tag{5}

For example, at `q=1`,

\[
\begin{aligned}
 R_{2,1}&=(23,18,12),\\
 R_{3,1}&=(42,40,37,35,31,28,\;23,18,12),\\
 R_{4,1}&=(53,52,51,50,50,48,46,44,\;
           42,40,37,35,31,28,23,18,12).
\end{aligned}                                        \tag{6}

The suffixes begin after offsets `2s=6` and `2s=8`.  At `q=2`,

\[
 R_{3,2}=(60,50,40),                                  \tag{7}
\]

while the suffix of `R_(4,2)` beginning after eight positions is exactly
`(60,50,40)`.  At `q=3`, the base page has `(112,98,84)`.

The identity

\[
 (R_{2,1}(0),R_{2,1}(1),R_{2,1}(2))
 =(23,18,12)
\]

and its occurrence as the last three values of `R_(3,1)` were also checked
over the rationals, not only modulo a prime.

## 3. Consequence for RGL

At the full wall, equations (4)--(5) give

\[
 R_{s,q}(D_{s,q})
 =R_{s-1,q}(D_{s-1,q}).                              \tag{8}

Iterating reduces every ambient level to `v=1`, namely `s=q+1`.  Hence the
low-prefix upper bound required by RGL follows from only two all-order
statements:

1. **Hermite peeling lemma:** prove (5) in characteristic zero;
2. **base arm theorem:** prove
   \[
   R_{q+1,q}(2)=4q(2q+1).                             \tag{9}
   \]

This is a major reduction: the growing ambient Hermite tower need not be
controlled simultaneously.  It can be removed one level at a time, while
the base problem has only one positive Hermite level and two guard fibres.

## 4. Algebraic mechanism expected behind (5)

When `(s,v)` is replaced by `(s-1,v-1)`, the arm depth `q` and hence the
current rational chart are unchanged.  The Hermite factors satisfy

\[
 H_v(J)=H_1(J)H_{v-1}(J),
 \qquad H_1(J)={e^J-1\over J},                        \tag{10}

and `H_1(J)` is lower unipotent.  Multiplication by it sends the smaller
levels `0,...,v-1` to the current levels `1,...,v`; the only unmatched
piece is the new rational level zero.  The source/target wall grows by

\[
 B_s-B_{s-1}=2s+2,                                   \tag{11}

whereas the low cutoff grows by two.  Their difference is exactly the
`2s`-row guard in (5).

Thus a proof of (5) should combine:

* the exact factorization (10);
* finite Toeplitz translation by the wall displacement (11);
* elimination of the unmatched rational `v=0` block on the intervening
  `2s` radial fibres by its Padé/Popov basis.

All three ingredients exist separately in Notes 1156, 1160, and 1191.
What remains is their exact block-triangular assembly, including the claim
that the rational block contributes no residual low trace after those
`2s` fibres.

## 5. Verification

`tools/check-low-prefix-guard-recursion-modp.py` computes `R_(s,q)` from
the actual common-image equations and verifies the suffix identity (5).
It does not assume the total rank formula.

