# The full endpoint EGB compatibility fails from `b=2`

Status: the endpoint-block compatibility lemma proposed in Note 1110 is
false.  After all groups `a+v<N`, `N=2b`, are eliminated, the minimal-Hermite
endpoint columns have quotient rank **three**, not `N+1`.  Hence the
`(N+1) x (N+1)` negative-binomial matrix `E^(b)` cannot be the actual Schur
block once `N>=4`.  The first failure is `b=2`.

This is an exact all-order calculation in the actual `r=0` same-grade
symbol.  Adding further lower columns can only make the endpoint quotient
smaller, so it cannot repair the rank obstruction.

## 1. The actual same-grade series

Put `t=a+v`.  After aligning the source node

\[
 u=B-1-N+t,
\]

the `r=0` minimal-Hermite column `(t-v,0,v)` has the one-variable series

\[
 f^{(N)}_{t,v}(x)
 =x^{t+v}(1+x)^{-(t-v)},
 \qquad 0\le v\le t\le N.                    \tag{1}
\]

This is just the actual coefficient formula: on coefficient row `k`, the
only minimal Hermite index is `ell=v`, and the remaining index is
`beta=k-t-v`.  Multiplication by the common invertible denominator
`(1+x)^N` gives the polynomial columns

\[
 p^{(N)}_{t,v}(x)
 =x^{t+v}(1+x)^{N-t+v}.                       \tag{2}
\]

Let

\[
 S_N=\operatorname {span}_{\mathbb Q}
 \{p^{(N)}_{t,v}:0\le v\le t\le N\}.         \tag{3}
\]

The lower groups `t<N` satisfy the exact recursion

\[
 p^{(N)}_{t,v}=(1+x)p^{(N-1)}_{t,v},
 \qquad
 L_N:={\rm span}\{p^{(N)}_{t,v}:t<N\}
 =(1+x)S_{N-1}.                               \tag{4}
\]

Thus (4), rather than an unchanged copy of `E^(b)`, is the actual lower
Schur elimination.

## 2. Closed description of the column space

For `N>=1`, define

\[
 H_N=\{P\in\mathbb Q[x]:\deg P\le3N,\ 
 [x^{3N-1}]P=N[x^{3N}]P\}.                   \tag{5}
\]

Then

\[
 \boxed{S_N=H_N,\qquad \dim S_N=3N.}          \tag{6}
\]

Every generator (2) lies in `H_N`: only `p_(N,N)` reaches degree `3N`,
and its two leading coefficients are `1,N`.  To prove the reverse inclusion
inductively, write the three endpoint columns

\[
 q_v=p^{(N)}_{N,v}=x^{N+v}(1+x)^v.            \tag{7}
\]

Modulo `(1+x)H_(N-1)`, the three columns

\[
 q_0,\qquad q_{N-1},\qquad q_N               \tag{8}
\]

are independent.  Indeed, evaluation at `x=-1` first separates `q_0`.
After division by `1+x`, the other two representatives are

\[
 h_1=x^{2N-1}(1+x)^{N-2},\qquad
 h_2=x^{2N}(1+x)^{N-1}.                       \tag{9}
\]

The degree `3N-1` term separates `h_2`.  Finally `h_1` has leading pair
`1,N-2` in degrees `3N-3,3N-4`, whereas membership in `H_(N-1)` requires
the pair `1,N-1`.  Hence `h_1` is also nonzero in the quotient.  Induction
from `S_1=H_1` now gives

\[
 \dim S_N=\dim S_{N-1}+3=3N,
\]

and proves (6).

## 3. Exact elimination recursion

The preceding proof gives an explicit Schur recursion.  For `P in H_N`, set

\[
 A=(-1)^N P(-1),\qquad
 Q={P-Aq_0\over1+x}.                           \tag{10}
\]

Put

\[
 C=[x^{3N-1}]Q,
 \qquad Q_1=Q-C h_2,                          \tag{11}
\]

and

\[
 \delta=[x^{3N-4}]Q_1-(N-1)[x^{3N-3}]Q_1,
 \qquad B=-\delta.                            \tag{12}
\]

Then

\[
 Q_0=Q_1-Bh_1\in H_{N-1}=S_{N-1}             \tag{13}
\]

and the exact decomposition is

\[
 \boxed{P=Aq_0+Bq_{N-1}+Cq_N+(1+x)Q_0.}       \tag{14}
\]

Equation (14) is the requested all-order lower-block elimination formula.
It identifies canonical quotient coordinates `(A,B,C)`.

For an endpoint column `q_v` with `1<=v<=N-2`, division by `1+x` gives

\[
 {q_v\over1+x}=x^{N+v}(1+x)^{v-1},
 \qquad \deg=N+2v-1\le3N-5.                  \tag{15}
\]

It therefore belongs automatically to `H_(N-1)`.  Consequently

\[
 q_v\in(1+x)S_{N-1}=L_N
 \quad(1\le v\le N-2).                       \tag{16}
\]

The endpoint quotient map is thus

\[
 (q_0,q_1,\ldots,q_N)
 \longmapsto(e_0,0,\ldots,0,e_1,e_2),         \tag{17}
\]

and

\[
 \boxed{\operatorname {rank}(S_N/L_N)=3.}     \tag{18}
\]

## 4. First failure at `b=2`

For `N=4`, the five endpoint columns have only three independent classes.
Two explicit actual polynomial identities are

\[
 p_{4,1}+2p_{1,1}-2p_{2,0}-3p_{2,1}-p_{3,0}=0,              \tag{19}
\]

\[
 p_{4,2}+p_{1,1}-p_{2,0}-2p_{2,1}+p_{2,2}-2p_{3,2}=0.       \tag{20}
\]

Every non-endpoint term in (19)--(20) has `t<4`.  These are identities of
the full series (1), after multiplication by a common invertible series,
not identities in a truncated row window.

On the other hand Note 1110 proves

\[
 \det E^{(2)}=-4,
\]

so `E^(2)` has rank five.  Unitriangular row/column operations preserve
rank.  Therefore the actual post-elimination endpoint block, of rank three,
cannot be unitriangularly equivalent to `E^(2)`.  The same contradiction
holds for every `b>=2`.

For `b=1`, `N+1=3`, so the quotient rank three agrees with the observed
`3 x 3` block.  This explains exactly why the first page did not reveal the
failure.

## 5. Consequence for the main route

The negative-binomial determinant remains a correct determinant of the raw
endpoint coefficient window.  What fails is its claimed stability under
elimination of all lower same-grade groups.  Any continuation of PCL/EGB
must retain the three quotient channels (8) and transport the discarded
middle endpoint columns through their lower representatives (15); it cannot
use a full `(2b+1)`-dimensional endpoint diagonal.

The checker

```text
python tools/check-full-endpoint-egb-failure.py --max-n 12
```

verifies (2)--(18), the two exact `N=4` identities, and the rank mismatch
with `E^(b)`.

The two `N=4` polynomial identities (19)--(20) also have an independent Lean
certificate:

```text
cd lean_checks
lake env lean EndpointEGBFailureCheck.lean
```

The file imports only `Mathlib.Tactic.Ring` and proves both identities over an
arbitrary commutative ring.
