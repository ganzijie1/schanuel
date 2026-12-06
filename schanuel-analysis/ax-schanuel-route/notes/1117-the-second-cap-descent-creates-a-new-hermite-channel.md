# The second cap descent creates a new Hermite channel

## 1. Result

The apex identity of Note 1115 does not iterate as a two-row recurrence.
The first failure is already at Newton order two.  For every `m>=1`, put

\[
 R_m=H_{2,m+2}+{m+1\over2}H_{1,m+1}.
\]

On the honest source cap `V_{<=m}` one has the exact formula

\[
 \boxed{
 R_m\big|_{V_{\le m}}=
 \begin{cases}
 0,&m=1,\\[2mm]
 {1\over2}e_{(0,m-2,0,1)},&m\ge2.
 \end{cases}}                                      \tag{1}
\]

Here `e_(u,a,r,v)` is the indicated source-coordinate functional.  Thus the
coefficient `(m+1)/2` removes the old negative-binomial channel, but a new
second-Hermite jet remains.  In particular, for every `m>=2`,

\[
 H_{2,m+2}|_{V_{\le m}}
 \notin \operatorname{span}\{H_{0,m},H_{1,m+1}\}|_{V_{\le m}}. \tag{2}
\]

This is the first exact obstruction to the proposed scalar cap-error descent.

## 2. Proof

For a source type `(a,r,v)`, a raw coefficient contributing to
`H_(2,m+2)` has `t`-degree `k<=2`.  If its honest cap is at most `m`, then
the only old cap-`m` contribution which can also occur in `H_(1,m+1)` is

\[
 (u,a,r,v)=(0,m,0,0).
\]

At this coordinate the two coefficients are

\[
 [t^2w^{m+2}]w^m(1+tw)^{-m}={m(m+1)\over2},
 \qquad
 [tw^{m+1}]w^m(1+tw)^{-m}=-m.
\]

They cancel after adding `(m+1)H_(1,m+1)/2`.

There is one further low-cap contribution.  For `m>=2`, take

\[
 (u,a,r,v)=(0,m-2,0,1).
\]

The first Hermite factor is

\[
 e^{tw^2}-1=tw^2+{t^2w^4\over2}+O(t^3w^6).
\]

Its second term gives coefficient `1/2` in `H_(2,m+2)`.  The row
`H_(1,m+1)` is zero at this coordinate, so it cannot be cancelled.  Direct
degree enumeration shows that these are the only contributions of cap at
most `m`.  Finally, replacing `t` by `log(1+T)` does not change either term:
at deficit `m+2` there is no degree-one contribution at the new Hermite
coordinate, while the negative-binomial cancellation uses the declared
Newton coefficients.  This proves (1).

The apex identity of Note 1115 says that `H_(0,m)` and `H_(1,m+1)` have the
same one-dimensional restriction to `V_(<=m)`.  The coordinate on the
right side of (1) is different from their sole coordinate `(0,m,0,0)`.
Hence (2) follows.

## 3. Rank profile and interpretation

For the diagonal rows

\[
 H_{0,m},H_{1,m+1},H_{2,m+2},\ldots
\]

restricted to `V_(<=m)`, the first ranks are

\[
\begin{array}{c|cccccccc}
m=1&1&1&1&1&1&1&1&1\\
m=2&1&1&2&2&3&3&4&4\\
m\ge3&1&1&2&3&4&5&6&7
\end{array}
\]

in the displayed audited prefix (the last line is literal for the tested
orders, not an all-order rank theorem).  Thus no fixed scalar recurrence in
the diagonal rows can prove all rim containment.  Every positive Hermite
depth can introduce a genuine jet channel; already the depth-two channel is
forced by (1).

This does not disprove rim-cascade containment.  It identifies what a valid
proof must add: a triangular packet space carrying the Hermite-depth
channels, followed by the odd boundary-difference elimination.  The
three-channel packet of Note 1115 alone is insufficient once `q=2` occurs.

## 4. Consequence for RCI

The all-page containment proof cannot proceed by repeatedly replacing
`H_(q,m+q)` with one higher row modulo the cap.  The first ordinary rims
which contain `q=2` require an auxiliary generator for
`e_(0,m-2,0,1)`.  Any proposed recurrence omitting this channel fails first
at `m=2`, where

\[
 \left(H_{2,4}+{3\over2}H_{1,3}\right)|_{V_{\le2}}
 ={1\over2}e_{(0,0,0,1)}.                    \tag{3}
\]

The next step is therefore to transport the complete Hermite jet packet,
not merely the apex `1,2,1` packet, through the Ferrers rim.  Formula (1)
gives the first mandatory correction and a sharp regression test for such a
transport.

## 5. Verification

Run

```text
python tools/check-second-cap-descent-obstruction.py
```

The checker verifies (1) for `s=1,...,10` at two independent good primes.
The proof above is over the rationals and does not depend on the finite
audit.
