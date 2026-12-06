# Note 1752. The two-interface state survives the three-block `m=1` packet

## 1. Verdict

The second top interface retained in Note 1748 is legal at the level of
Hermite column resources and remains sufficient in the next minimal packet.
There is no extra-column tax for retaining two cofactors: they are two
coordinates of one and the same high-column wedge, not two new source
columns.

For three consecutive `m=1` blocks, the exact coefficient packet

\[
 (I_0,I_1,p_4,p_5)\subset {\bf Q}(\alpha,b)[\Theta]_{\leq2}
\]

has rank three for every real `b>1` and irrational real `alpha`.  In fact
the maximal minor using the second interface is

\[
 \boxed{8b^{14}(b-1)^{12}
 (\alpha+1)(\alpha+2)^3(\alpha+3)^3
 (\alpha+4)^3(\alpha+5).}                 \tag{1.1}
\]

The first interface alone again develops a genuine positive exception,
now at `b=7/2`.  Thus the calculation supports a two-interface state, but
does not prove its uniform iteration for arbitrarily many blocks.

## 2. Exact column-resource ledger

Write

\[
 h_T=(1,x,\ldots,x^T;y,yx,\ldots,yx^{T-1}),
 \qquad \dim h_T=2T+1.                       \tag{2.1}
\]

Suppose `T=sm`.  Each of the first `s-1` paired Schur eliminations uses
`2m` pivot columns and lowers `h_T` to `h_{T-m}`.  The terminal `h_m`
determinant uses `2m+1` columns.  Hence every square determinant uses

\[
 2m(s-1)+(2m+1)=2sm+1=2T+1.                \tag{2.2}
\]

Therefore its compatibility condition with the economic `r^2`-column
universe is exactly the original condition

\[
 2T+1\leq r^2.                              \tag{2.3}
\]

There is no additional `s-1` term.  The reason is important.  If terminal
high columns are `H_0,\ldots,H_{2m-1}`, an interface is a coordinate of
their exterior product.  Keeping two interface coordinates means reading
two Pluecker coordinates of the same exterior vector.  It does not reserve
two further Hermite columns.

This statement concerns physical columns in each square determinant.  A
family of alternative charts may use several alternative low columns in
its union, and coefficient-height control is separate.  Equation (2.2)
therefore removes the resource objection only; it is not a global chart
selection theorem.

For the present three-block packet, the first two pivot pairs consume four
columns.  Each terminal determinant uses the common high pair and one low
alternative, hence three more columns: `4+3=7=2T+1` for `T=3`.  Both
`I_0` and `I_1` come from that same common high pair.

## 3. The second matrix-Christoffel step

The first bottom pivots `(0,1),(1,b)` give

\[
 Q_1(x)=\begin{pmatrix}
 x+1/(b-1)&-1/(b-1)\\
 b/(b-1)&x-b/(b-1)
 \end{pmatrix}.                                \tag{3.1}
\]

At the next bottom nodes `2,3`, the effective weights after `Q_1` are

\[
 w_2=-b,\qquad
 w_3=-{b(2b+1)\over b+2}.                      \tag{3.2}
\]

The canonical monic degree-one annihilator of `(2,w_2),(3,w_3)` is

\[
 Q_2(x)=\begin{pmatrix}
 {bx-b-x+4\over b-1}&{b+2\over b(b-1)}\\
 -{b(2b+1)\over b-1}&{bx-4b-x+1\over b-1}
 \end{pmatrix}.                                \tag{3.3}
\]

Put `S_2(x)=Q_2(x)Q_1(x)`.  Direct substitution gives

\[
 S_2(i)(1,b^i)^t=0,\qquad i=2,3,               \tag{3.4}
\]

so this is the literal second Schur quotient, not an independently chosen
model.

For an unused orbit column set

\[
 (\sigma_0,\sigma_1)^t
   =S_2(x)(1,y)^t,
 \qquad C(x,y)=(\sigma_0,x\sigma_0,\sigma_1)^t. \tag{3.5}
\]

This is the remaining `h_1` row basis.

## 4. The terminal packet

Take

\[
 H_4=C(4+\alpha,b^4\Theta),\qquad
 H_5=C(5+\alpha,b^5\Theta),\qquad W=H_4\times H_5. \tag{4.1}
\]

The two top interfaces and two low contractions, with denominator-clearing
normalizations, are

\[
 \begin{aligned}
 I_0&=(b-1)^4W_0,& I_1&=(b-1)^3W_1,\\
 p_4&=(b-1)^2W\cdot C(4,b^4),&
 p_5&=(b-1)^2W\cdot C(5,b^5).
 \end{aligned}                                  \tag{4.2}
\]

All four are polynomials of degree at most two in `Theta`.  Writing a
triple `(F,G,H)` for the determinant of its three coefficient vectors,
exact factorization gives, with

\[
 A=b^{14}(\alpha+1)(\alpha+2)^3(\alpha+3)^3
 (\alpha+4)^3(\alpha+5)(b-1)^{11},             \tag{4.3}
\]

the complete maximal-minor list

\[
 \begin{array}{c|c}
 \text{columns}&\text{determinant}\\ \hline
 I_0,I_1,p_4&-4A\\
 I_0,I_1,p_5&-4A(3b+2)\\
 I_0,p_4,p_5&-8A(b-1)(2b-7)\\
 I_1,p_4,p_5& 8A(b-1).
 \end{array}                                    \tag{4.4}
\]

For irrational real `alpha`, none of the displayed alpha factors vanishes.
Thus the last minor proves (1.1) for every `b>1`.

The single-interface failure at `b=7/2` is exact:

\[
 \boxed{I_0={5\over2}p_4-{1\over5}p_5.}        \tag{4.5}
\]

So the new exceptional factor is not a normalization artefact.  Just as
at `b=4` one step earlier, `I_1` removes it without consuming a new source
column.

## 5. An iterable two-interface state

For the `m=1` recursion, a precise state after `k` eliminations is:

1. the composed polynomial matrix
   `S_k(x)=Q_k(x)\cdots Q_1(x)`;
2. the quotient column
   `C_k(x,y)=(\sigma_0,x\sigma_0,\sigma_1)^t`, where
   `(\sigma_0,\sigma_1)^t=S_k(x)(1,y)^t`;
3. for the next common high pair, the two cofactor coordinates
   `(I_0,I_1)` dual to the rows `sigma_0,x sigma_0`;
4. the acceptance condition that the coefficient matrix consisting of
   `(I_0,I_1)` and the next low contractions has row rank three.

The transition computes the next effective weights from `S_k`, forms their
canonical `Q_{k+1}`, and replaces `S_k` by `Q_{k+1}S_k`.  This definition
is algebraically iterable and has constant interface dimension two.  Notes
1748 and 1752 prove its acceptance condition only for the first two
nontrivial local transitions.  Uniform rank, legal placement of all packet
labels inside the fixed economic grid, and additive height remain open.

For general `m`, the column ledger (2.2) is valid, but this note does not
claim that two cofactor coordinates suffice: the terminal quotient has
`2m+1` rows and may require a larger boundary state.

## 6. Checker

`tools/check-three-block-two-interface-state.py` reconstructs `Q_1,Q_2`,
checks the annihilation identities, constructs the four polynomials from
the literal cross product and contractions, factors all four maximal
minors, verifies (4.5), and audits (2.2) over finite ranges.  No global
Schanuel consequence is claimed.
