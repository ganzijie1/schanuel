# Elimination to a `log 2` transcendence measure has a degree-square tax

## 1. Why this is a genuine arithmetic descent

Put `g=log 2`.  Suppose, for contradiction, that an irreducible

\[
             P(X,Y)\in\mathbb Z[X,Y],\qquad P(e,g)=0                 \tag{1.1}
\]

exists.  Let `A_n(X,Y)` be an integer auxiliary polynomial which is not
divisible by `P`, and put

\[
             R_n(Y)=\operatorname {Res}_X(P,A_n)\in\mathbb Z[Y].     \tag{1.2}
\]

Then `R_n` is nonzero.  A Bezout identity for the Sylvester matrix gives

\[
 R_n(Y)=U_n(X,Y)P(X,Y)+V_n(X,Y)A_n(X,Y),                            \tag{1.3}
\]

and hence

\[
             R_n(g)=V_n(e,g)A_n(e,g).                               \tag{1.4}
\]

This is a valid replacement for the unavailable number-field norm of a
mixed exp--log value: the right side may be estimated analytically, while
the left side is a nonzero integer polynomial evaluated at `log 2`.

The nondivisibility condition is essential.  Functional independence of
`exp z` and `log(1+z)` does not imply it for every member of an auxiliary
sequence after the numerical specialization `z=1`; one needs a selected
minor or a remainder modulo the fixed hypothetical `P`.

## 2. Exact degree and height ledger

Write

\[
 r=\deg_XP,\quad s=\deg_YP,\quad
 a_n=\deg_XA_n,\quad b_n=\deg_YA_n,
\]

and let `L(F)` denote coefficient length.  The Sylvester determinant gives

\[
 \deg R_n\le r b_n+s a_n,                                           \tag{2.1}
\]

and, because `P` is fixed,

\[
 \log L(R_n)
 \le r\log L(A_n)+O_P((a_n+b_n)\log(a_n+b_n)).                      \tag{2.2}
\]

The same cofactor expansion in (1.3), evaluated at the fixed point
`(e,g)`, gives

\[
 \log |V_n(e,g)|
 \le O_P(\log L(A_n)+(a_n+b_n)\log(a_n+b_n)).                       \tag{2.3}
\]

Thus a bound `|A_n(e,g)| <= exp(-S_n)` supplies essentially the same upper
bound for `|R_n(g)|`, apart from the cost in (2.3).

## 3. The available lower bound and its cost

The Nesterenko--Waldschmidt transcendence measure states that, for a fixed
nonzero algebraic `alpha != 1`, every nonzero `Q in Z[Y]` of degree at most
`m` and length at most `L` satisfies

\[
 |Q(\log\alpha)|\ge
 \exp\!\left[-C(\alpha){m^2(\log L+m\log m)\over1+\log m}\right].   \tag{3.1}
\]

Applying this with `alpha=2`, (2.1), and (2.2), and taking
`a_n,b_n=O(d_n)`, yields the necessary asymptotic target

\[
 S_n >
 C_P{d_n^2\bigl(\log L(A_n)+d_n\log d_n\bigr)\over\log d_n}
 +O_P(\log L(A_n)+d_n\log d_n).                                    \tag{3.2}
\]

In particular:

* if `log L(A_n)=O(d_n log d_n)`, the required smallness is of order
  strictly larger than `d_n^3`;
* if `log L(A_n)=O(d_n^2 log d_n)`, the required order is `d_n^4`;
* if a balanced three-index construction has
  `log L(A_n)=O(d_n^3 log d_n)`, the generic requirement rises to `d_n^5`.

Constants matter at the boundary.  These are scale requirements, not a
claim that matching powers alone proves a contradiction.

## 4. Consequence for the current mixed constructions

A two-variable degree-`d` polynomial has only `O(d^2)` coefficients, so a
single-center Hermite--Pade construction normally supplies at most a
quadratic vanishing budget.  That cannot beat the cubic threshold in the
best line of (3.2).  Adding a polynomial-in-`z` index can raise the number
of jet conditions to cubic order, but the generic saturated-kernel height
then also rises; Note 1811 shows that divided derivatives and the
Euler--Stirling change do not remove this cost.

Therefore elimination is a real arithmetic bridge, but not yet a proof.
For it to close the `e,log 2` case, one needs at least one of:

1. an OpenAI-style collision construction giving cubic (or better)
   analytic decay while retaining near-linear coefficient height;
2. a much sharper fixed-number polynomial measure for `log 2` in the
   precise degree/height range produced by the mixed determinant;
3. a resultant with special content or sparsity that lowers its effective
   degree below the generic bound (2.1).

This ledger identifies a sharper target than the earlier request for an
unspecified algebraic norm: produce `A_n` not divisible by the hypothetical
`P` and beat (3.2).

