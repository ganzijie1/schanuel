# The apex rim descends through one three-channel cap error

## 1. Result

This note proves the first nontrivial all-page inclusion required by the
rim-cascade intersection theorem of Note 1111.  Put

\[
 D=2s+1.
\]

Then the top-weight cascade generator has the explicit intermediate-row
realization

\[
 \boxed{H_{0,D}=-{1\over D}H_{1,D+1}.}             \tag{1}
\]

Since `(q,d)=(1,D+1)` is a nonzero label of the intermediate Ferrers band,
(1) proves, over `Q` and for every `s>=1`,

\[
 \boxed{H_{0,D}\in\operatorname{row}(E_s).}        \tag{2}
\]

More importantly, (1) is the cap-vanishing endpoint of an exact descent
identity whose error has only three source coordinates.  Those coordinates
are precisely the ordinary, radial, and first-Hermite channels which generate
the paired Ferrers cascade.

## 2. Newton endpoint rows

Use the honest source types

\[
 (a,r,v),\qquad0\le r\le a,qquad a+r+2v\le D,
\]

and source shifts `0<=u<B`.  The normalized endpoint generator is

\[
 g_{a,r,v}(t,w)
 =t^rw^{a+r}(2+tw)^r(1+tw)^{-a}(e^{tw^2}-1)^v.
\]

The Newton row entry is

\[
 H_{q,d}(u,a,r,v)
 =[T^{q-u}w^d]g_{a,r,v}(\log(1+T),w).             \tag{3}
\]

Only Newton degrees zero and one occur below, so no higher signed-Stirling
coefficient enters the proof.

## 3. Exact apex-descent identity

For every integer `1<=m<=D`, define the source row `b_m` by its only possible
nonzero entries:

\[
\begin{array}{c|c}
(u,a,r,v)&b_m(u,a,r,v)\\ \hline
(1,m+1,0,0)&1\\
(0,m,1,0)&2\\
(0,m-1,0,1)&1.
\end{array}                                        \tag{4}
\]

An entry in (4) is omitted when its type violates the honest cap
`a+r+2v<=D`.  Then

\[
 \boxed{H_{1,m+1}+mH_{0,m}=b_m.}                  \tag{5}
\]

This is an identity of full source rows, not an equality modulo lower rows.

### Proof

The row `H_(0,m)` has `u=0` and Newton degree zero.  A nonzero contribution
requires

\[
 r=0,\quad v=0,\quad a=m,
\]

and its coefficient is one.  Thus it is the coordinate functional at
`(0,m,0,0)`.

For `H_(1,m+1)`, first take `u=1`.  The Newton degree is zero, so the only
possible contribution is `(a,r,v)=(m+1,0,0)`, with coefficient one.

For `u=0`, the Newton degree is one.  There are exactly four ways to obtain
one power of `t`:

1. take one negative-binomial power from `(1+tw)^(-a)`, giving the type
   `(m,0,0)` with coefficient `-m`;
2. use the leading `t^r` with `r=1`, giving `(m,1,0)` with coefficient `2`;
3. take the first term of `e^(tw^2)-1`, giving `(m-1,0,1)` with coefficient
   one;
4. no other factor can contribute degree one while retaining `w^(m+1)`.

The `-m` coordinate cancels `mH_(0,m)`.  The remaining three entries are
exactly (4), proving (5).  Since degrees zero and one are unchanged by
`t=log(1+T)`, the calculation is already in the declared Newton coordinates.

## 4. Honest-cap filtration

Let `V_{<=m}` be the source subspace spanned by types satisfying

\[
 a+r+2v\le m
\]

and all allowed source shifts.  Every entry of `b_m` has cap exactly `m+1`.
Consequently (5) gives the quotient identity

\[
 \boxed{
 H_{0,m}|_{V_{\le m}}
 =-{1\over m}H_{1,m+1}|_{V_{\le m}}.}             \tag{6}
\]

Thus the apex relation is valid at every associated-graded stage.  Its only
failure on the full page is pushed exactly one cap level upward, never across
several cap levels.

At `m=D`, no honest type has cap `D+1`; all three entries in (4) disappear.
Equation (5) becomes (1).  The intermediate row `H_(1,D+1)` is present
because the Ferrers support bound is

\[
 q\ge\left\lceil{(D+1)-D\over2}\right\rceil=1.
\]

This completes the proof of (2).

## 5. Why the error has the paired-Ferrers shape

The three entries in (4) split into

\[
 (1,m+1,0,0)
\]

from the next source shift, and

\[
 (0,m,1,0),\qquad(0,m-1,0,1)
\]

from the radial and first-Hermite arms.  Their coefficients are `1,2,1`.
Hence descending one cap level creates one ordinary shift channel and two
local endpoint channels.  This is the first-row source version of the two
Ferrers staircases in Notes 1078--1079.

It also explains why a proof by treating every low row as a scalar multiple
of one higher row cannot continue below the apex: at `m<D`, the obstruction
is not diffuse, but it is genuinely three-channel.  The rim cascade must
eliminate these `b_m` packets triangularly.

## 6. Finite absorption order

For orientation, a Newton prefix audit adds intermediate rows in increasing
deficit.  The last deficit needed to absorb the entire explicit cascade is

\[
\begin{array}{c|cccc}
s&1&2&3&4\\ \hline
\text{last required }d&7&18&32&50.
\end{array}
\]

For `s=2,3,4` this is `2(s+1)^2`, the canonical Laurent rank.  The apex
generator is always absorbed immediately at `d=D+1` by (1); lower-weight
rims require the later paired-Ferrers eliminations.  These cutoff data are
diagnostic only.  They are not used in the proof of (1)--(6).

## 7. Remaining all-page lemma

Equation (5) supplies an exact induction mechanism, but one still must show
that the three-channel packets cancel in the order encoded by the ordinary
rims and odd boundary differences of Note 1111.  A sufficient next lemma is:

> **Three-channel rim descent.**  After all cap levels above `m+1` have been
> eliminated, the packet `b_m` has a unique reduction by the next ordinary
> rim and, on odd rim levels, the surviving two terms combine as
> `H_(q-1,d-1)-qH_(q,d)`.

Together with (6), this lemma would prove every cascade generator belongs to
`row(E_s)` by descending induction on the cap.  The independent negative-
binomial minor of Note 1111 would then give the lower bound `dim C_s=c_s`.
An upper-bound Ferrers elimination would still be needed to exclude common
rows outside the cascade.

Thus the membership half of `RCI(s)` is no longer a black-box rank claim: its
apex and its exact one-step error are proved, and the remaining calculation is
a triangular resolution of the explicit packets (4).

## 8. Reproduction

Run

```text
python tools/check-apex-descent-identity.py
```

The checker verifies every identity (5) for `s=1,...,10` at two primes and
confirms that the support (4) vanishes at `m=D`.  The mathematical proof above
is characteristic zero and does not depend on those modular checks.
