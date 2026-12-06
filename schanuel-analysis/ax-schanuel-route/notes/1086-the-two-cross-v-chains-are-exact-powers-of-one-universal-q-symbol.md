# The two cross-`v` chains are exact powers of one universal `Q` symbol

Status: this note exactly diagonalizes the two collision chains of Note 1085.
After a harmless power-of-two normalization, consecutive Hermite blocks
differ by multiplication by one universal series `Q`; the whole chain is
triangularly equivalent to `Q,Q^2,...,Q^m`.  This is an all-page identity.
The remaining stable-boundary step is to prove independence of the truncated
`Q`-power endpoint states after the old lower rows are quotiented.

## 1. Uniform form of either top chain

Let `d` be either `D=2s+1` or `D-1=2s`, fix `1<=m<=s`, and put

\[
 (a_v,r_v,v)=(d-m-v,m-v,v),\qquad0\le v\le m.  \tag{1}
\]

These are precisely the odd or even chains from Note 1085.  Set

\[
 x=tw,qquad y=tw^2,qquad
 A(y)={e^y-1\over y}.                            \tag{2}
\]

The exact source series is

\[
 g_v=t^{m-v}w^{d-2v}(2+x)^{m-v}
      (1+x)^{-(d-m-v)}(e^y-1)^v.                \tag{3}
\]

Since `(e^y-1)^v=y^vA(y)^v`, (3) becomes

\[
 g_v=t^mw^d(2+x)^{m-v}(1+x)^{-(d-m-v)}A(y)^v.  \tag{4}
\]

## 2. One universal ratio

Normalize

\[
 C_v={2^vg_v\over t^mw^d}.
\]

Then

\[
 C_0=B_{d,m}(x):=(2+x)^m(1+x)^{-(d-m)},         \tag{5}
\]

and the ratio of consecutive columns is independent of `d,m,v`:

\[
 {C_{v+1}\over C_v}
 =R(x,y):={2(1+x)\over2+x}A(y).                 \tag{6}
\]

Thus

\[
 \boxed{C_v=B_{d,m}R^v}.                        \tag{7}
\]

Put

\[
 Q(x,y)=1-R(x,y).                               \tag{8}
\]

The normalized adjacent difference which kills the common top-deficit
coefficient is exactly

\[
 C_v-C_{v+1}=B_{d,m}R^vQ.                       \tag{9}
\]

## 3. The chain flag is the `Q`-power flag

Because `R=1-Q`, the change of basis

\[
 (R^vQ)_{0\le v<m}longleftrightarrow(Q^k)_{1\le k\le m} \tag{10}
\]

is triangular with diagonal entries `(-1)^(k-1)`.  Therefore

\[
 \boxed{
 \operatorname {span}\{C_v-C_{v+1}:0\le v<m\}
 =B_{d,m}\operatorname {span}\{Q,Q^2,\ldots,Q^m\}.}       \tag{11}
\]

No genericity or finite-page rank computation enters (11).

## 4. Leading Rees symbol

After substituting `x=tw,y=tw^2`,

\[
 {2(1+tw)\over2+tw}=1+{tw\over2}+O(t^2),
 \qquad A(tw^2)=1+{tw^2\over2}+O(t^2).
\]

Consequently

\[
 \boxed{Q(tw,tw^2)=-{t\over2}w(1+w)+O(t^2).}    \tag{12}
\]

In particular

\[
 Q^k=(-2)^{-k}t^kw^k(1+w)^k+O(t^{k+1}).         \tag{13}
\]

The leading coefficient vector of every `Q^k` is a signed Pascal row, and
its first and last deficits are distinct.  Hence the powers are independent
in the unrestricted Rees module.

## 5. Exact remaining endpoint statement

The no-backflow problem is now narrower than the original cross-`v` claim.
All off-chain columns already have unique initial labels by Note 1085, and
all chain differences are the `Q`-power flags (11).  It remains to prove:

> After quotienting the old lower rectangle, the truncated endpoint states
> of `B_(D,m)Q^k` and `B_(D-1,m)Q^k` retain the Pascal leading pivots (13),
> except for exactly the Ferrers cells accounted for by `T_n` and `H_n`.

Formula (13) suggests a direct binomial/Ferrers proof: order first by the
`t`-valuation `k`, then by the smallest `w`-degree.  The unresolved point is
to show that correction by off-chain columns cannot cancel that pivot after
the finite source wall is imposed.

