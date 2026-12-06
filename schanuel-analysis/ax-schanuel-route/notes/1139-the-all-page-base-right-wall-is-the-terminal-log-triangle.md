# The all-page base factor reduces to one finite terminal-support lemma

## 1. Exact result and exposed hypothesis

Fix `s>=2`, put

\[
 B=s^2+3s+1,
\]

and use the natural source order: first the source node `u`, then the active
chart packets, and then the Hermite depth.  On the level-zero right wall,
delete the target row

\[
 r_1=(B,2).
\]

The terminal-node block proves the following exact implication.  If natural
finite elimination has no off-terminal backflow, then the reduced target has
the single coordinate

\[
 \boxed{c_{s-1}=(B-1,0,0,s-1),}                          \tag{1}
\]

and its exact coefficient is

\[
 \boxed{(-1)^s(s-1).}                                    \tag{2}
\]

Thus `1,-2,3` have a proved terminal normalization on pages `s=2,3,4`.
The base target itself is already an unconditional all-page coloop by the
terminal logarithm.  The stronger claim that its natural finite RREF
representative has no other free support is false beginning at `s=5` in this
raw-`t` chart model; see Note 1146.

## 2. The exact terminal-node triangle

Write

\[
 c_v=e_{B-1,0,0,v}\qquad(1\le v\le s)
\]

and put

\[
 \rho_k=(B-1+k,2k).
\]

The pure Hermite column is

\[
 (e^{tw^2}-1)^v
 =v!\sum_{k\ge v}S(k,v){t^kw^{2k}\over k!}.              \tag{3}
\]

Consequently its terminal-node coefficient is

\[
 \boxed{
  \rho_k(c_v)={v!S(k,v)\over k!}.}                       \tag{4}
\]

Every lower row has `q<B`, hence is zero on all `c_v`.
At the wall, a row is nonzero on a `c_v` only when it is one of the
`rho_k`, by the simultaneous conditions

\[
 q-(B-1)=k,\qquad d=2k.                                  \tag{5}
\]

Thus the restriction of the actual matrix to the terminal columns is exactly
(4).  This does **not by itself** imply that full finite elimination preserves
the target representative: rows forced by earlier nonterminal pivots can
have terminal tails.

The formerly proposed statement was:

> **FTS(s).**  In the natural `(u,packet,v,a,r)` RREF of the lower rows and
> every boundary row except `rho_1`, reducing `rho_1` has no support outside
> `c_(s-1)`.  Equivalently, `rho_s` is absorbed by its earlier transition
> pivot and is not used in target reduction, and all other free-coordinate
> coefficients vanish.

Pages `s=2,3,4` verify `FTS(s)`.  At `s=5` the complete finite interface has
rank `2067`, while adjoining the FTS vector gives rank `2068` modulo each of
`1000003` and `1000033`; the observed obstruction is one additional
free-coordinate direction.  This proves failure over both tested finite
fields, but by itself does **not** prove failure over `Q`: an exact rational
rank bound or separating left-annihilator is still required.  Thus the
associated-graded transition theorem of Note 1135 cannot presently be
upgraded to this support claim, and `FTS(5)` remains under characteristic-zero
audit.

If `H_s` denotes the row span of the lower rows together with all boundary
rows except the target, the same missing statement can be written without
RREF language as the exact membership

\[
 \boxed{
 r_1-(-1)^s(s-1)e_{c_{s-1}}\in H_s.}                    \tag{5a}
\]

This is the precise finite pivot/support property which holds through page
four and is obstructed modulo two good primes on page five.  It is no longer
an all-page sublemma target unless the characteristic-zero audit overturns
that obstruction.

Whenever `FTS(s)` holds (in particular for `s=2,3,4`), the part acting on the
target is the matrix

\[
 T_s=\left({v!S(k,v)\over k!}\right)_
       {1\le k\le s-1,\ 1\le v\le s}.                    \tag{6}
\]

After deleting the target row `k=1`, rows `k=2,...,s-1` pivot successively
on columns

\[
 v=1,2,\ldots,s-2.                                       \tag{7}
\]

Indeed `S(k,v)=0` for `v>k`, while the diagonal entries are
`v!S(v,v)/v!=1`.  Column `v=s` is identically zero in (6).  Therefore after
reducing row `k=1`, the only terminal coordinate which can remain is
`v=s-1`.  Together with `FTS(s)`, this proves (1).

The role of the natural order is now explicit.  Formula (7) is a statement
about this filtration-compatible chart; an arbitrary lower pivot chart can
give a dense representative of the same quotient line.

## 3. Once support is known, the logarithm determines the coefficient

Let

\[
 y_v={(-1)^{v+1}\over v},\qquad1\le v\le s.              \tag{8}
\]

The formal identity

\[
 \sum_{v\ge1}{(-1)^{v+1}\over v}(e^x-1)^v
 =\log(e^x)=x                                             \tag{9}
\]

gives, by comparing the coefficient of `x^k`,

\[
 \sum_{v=1}^k {v!S(k,v)\over k!}y_v
 =\begin{cases}1,&k=1,\\0,&k\ge2.\end{cases}             \tag{10}
\]

Hence the truncated logarithm is a right null vector for all the
target-deleted rows of (6), while its pairing with the target row is one.
If `alpha_s` is the single reduced coefficient from Section 2, then

\[
 1=\alpha_s y_{s-1}
  =\alpha_s{(-1)^s\over s-1}.                             \tag{11}
\]

Therefore

\[
 \alpha_s={1\over y_{s-1}}=(-1)^s(s-1),                  \tag{12}
\]

which proves (2) conditional on `FTS(s)`.

This agrees with the complete finite-vector identity

\[
 y_0=\sum_{v=1}^s y_vc_v\in\ker P,
 \qquad C_0y_0=e_{(B,2)}.                                 \tag{13}
\]

Equation (13) independently proves the base target is a coloop for every
`s`, without `FTS(s)`.  Equations (4)--(12) give the exact normalization
once `FTS(s)` supplies the support.  The logarithm alone cannot determine a
representative's support in the much larger finite kernel chart.

## 4. Scope

Base coloop nonvanishing is closed for every page.  The one-coordinate
natural-support formula stops at `s=4`; page five requires one extra free
direction.  At `m>0` the normalized logarithm reaches
several rows `(B+h,2)`, and the actual natural Schur target becomes a dense
terminal Toeplitz--Hermite band.  Kernel nesting or the principal-part
backflow cancellation remains necessary there.

## 5. Symbolic audit

Run

```text
python tools/check-all-s-base-terminal-log-triangle.py --max-s 24
```

The checker works over exact rational numbers.  It constructs (6), verifies
the pivot sequence (7), reduces the target, checks (10), and obtains
`(-1)^s(s-1)` inside the terminal block.  It does not check or claim the
full finite-support lemma `FTS(s)`.
