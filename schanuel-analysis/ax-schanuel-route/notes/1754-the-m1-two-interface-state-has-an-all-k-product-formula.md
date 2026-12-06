# Note 1754. The `m=1` two-interface state has an all-`k` product formula

## 1. Verdict

The two-interface phenomenon of Notes 1748 and 1752 is uniform for every
number of consecutive `m=1` matrix-Christoffel eliminations.  After `k`
paired eliminations, the terminal packet

\[
 (I_0,I_1,p_{2k},p_{2k+1})
\]

has coefficient rank three for every real `b>1` and irrational real
`alpha`.  Its repaired maximal minor contains only the orbit degeneracies
`b=0,1` and the expected node-collision factors.

The one-interface choice has exactly one additional positive root,

\[
 \boxed{b_k=3+{1\over k}}.                    \tag{1.1}
\]

Thus the observed sequence `4,7/2` continues as

\[
 4,{7\over2},{10\over3},{13\over4},\ldots,    \tag{1.2}
\]

and tends to `3`.  The fourth- and fifth-block values are respectively
`10/3` and `13/4`.  The second interface removes this factor identically,
not just in the first few packets.

This closes the local rank part of the `m=1` interface recursion.  It does
not control coefficient height, prove legal placement of every required
grid label in one global economic construction, or treat `m>1`.

## 2. Closed canonical transforms

Let `v_i=(1,b^i)^t`.  Put `S_0=I` and

\[
 S_k(x)=Q_k(x)S_{k-1}(x).                     \tag{2.1}
\]

Immediately before the `k`-th elimination, at nodes `2k-2,2k-1`, the
effective weights are

\[
 w_{2k-2}=(-1)^{k-1}b^{k-1},\qquad
 w_{2k-1}=w_{2k-2}
 {kb+k-1\over (k-1)b+k}.                      \tag{2.2}
\]

Their canonical monic degree-one annihilator is

\[
 Q_k(x)={1\over b-1}
 \begin{pmatrix}
 (b-1)x-(k-1)b+3k-2&
 {(-1)^k((k-1)b+k)\over b^{k-1}}\\
 (-1)^{k+1}b^{k-1}(kb+k-1)&
 (b-1)x-(3k-2)b+k-1
 \end{pmatrix}.                               \tag{2.3}
\]

Direct calculation gives

\[
 \det Q_k=(x-2k+2)(x-2k+1),\qquad
 Q_k(2k-j)(1,w_{2k-j})^t=0\quad(j=1,2).       \tag{2.4}
\]

Consequently

\[
 \det S_k(x)=\prod_{i=0}^{2k-1}(x-i),\qquad
 S_k(i)v_i=0\quad(0\leq i<2k).                \tag{2.5}
\]

The first two surviving bottom columns have the exact evaluations

\[
 \begin{aligned}
 S_k(2k)v_{2k}
 &=k!(b-1)^k\binom{(-1)^k}{b^k},\\
 S_k(2k+1)v_{2k+1}
 &=k!(b-1)^k
 \binom{(-1)^k(kb+k+1)}{b^k((k+1)b+k)}.
 \end{aligned}                                 \tag{2.6}
\]

Equations (2.2)-(2.6) follow by elementary induction from (2.3).  One may
also obtain (2.6) as the first two interpolation errors of the unique
type-`(k,k-1)` consecutive-node Pade pair.  In particular (2.6) at `k-1`
is exactly (2.2), so the recursion closes.

## 3. The top Casoratian

Write the top row of `S_k` as `(A_k,B_k)`.  The identity needed for every
later interface calculation is

\[
 \boxed{
 b^{2k}\{bA_k(z)B_k(z+1)-B_k(z)A_k(z+1)\}
 =(-1)^k k b^{k+1}\prod_{i=0}^{2k-2}(z-i).}    \tag{3.1}
\]

There is a short root-and-leading-coefficient proof.  At every
`i=0,...,2k-2`, both consecutive columns are annihilated, so
`A_k(i)=-b^iB_k(i)` and `A_k(i+1)=-b^{i+1}B_k(i+1)`; hence the left side
vanishes.  Its degree is at most `2k-1`.  Since `A_k` is monic of degree
`k`, only the leading coefficient of `B_k` remains.  The off-diagonal
leaders telescope:

\[
 [x^{k-1}]B_k
 =\sum_{j=1}^k{(-1)^j((j-1)b+j)\over b^{j-1}(b-1)}
 ={(-1)^k k\over b^{k-1}(b-1)}.               \tag{3.2}
\]

This gives the leading coefficient in (3.1) and proves the identity.

## 4. One universal wedge determinant

Set `n=2k`, `x_0=n+alpha`, `x_1=n+1+alpha`, and form the two high columns

\[
 H_h=C_k(x_h,b^{n+h}\Theta),\qquad h=0,1,      \tag{4.1}
\]

where, if `(sigma_0,sigma_1)^t=S_k(x)(1,y)^t`,

\[
 C_k(x,y)=(\sigma_0,x\sigma_0,\sigma_1)^t.    \tag{4.2}
\]

Write `W=H_0\times H_1=(W_0,W_1,W_2)`.  For arbitrary affine forms

\[
 u_0=a+A\Theta,\ v_0=c+C\Theta,\quad
 u_1=d+D\Theta,\ v_1=e+E\Theta,               \tag{4.3}
\]

the three coefficient vectors of

\[
 W_0=x_0u_0v_1-x_1v_0u_1,\quad
 W_1=v_0u_1-u_0v_1,\quad
 W_2=u_0u_1                                  \tag{4.4}
\]

have determinant

\[
 - (aC-Ac)(aD-Ad)(dE-De).                     \tag{4.5}
\]

The first and third factors are `b^n det S_k(x_0)` and
`b^{n+1} det S_k(x_1)`.  The middle factor is (3.1) evaluated at `x_0`.
Combining (2.5) and (3.1) gives

\[
 \det[W_0,W_1,W_2]
 =(-1)^{k+1}k b^{5k+2}\mathcal A_k(\alpha),   \tag{4.6}
\]

where

\[
 \mathcal A_k(\alpha)
 = (\alpha+1)(\alpha+2k+1)
   \prod_{j=2}^{2k}(\alpha+j)^3.              \tag{4.7}
\]

Thus the high wedge itself has only consecutive-node collision factors.

## 5. All four maximal minors

Let the two low columns be

\[
 L_0=C_k(2k,b^{2k}),\qquad
 L_1=C_k(2k+1,b^{2k+1}),                       \tag{5.1}
\]

and set

\[
 p_0=W\cdot L_0,\qquad p_1=W\cdot L_1.       \tag{5.2}
\]

No denominator-clearing normalization is used in this section.  If
`s_k=k!(b-1)^k`, equation (2.6) says

\[
 \begin{array}{c|cc}
 &\sigma_0&\sigma_1\\ \hline
 L_0&s_k(-1)^k&s_kb^k\\
 L_1&s_k(-1)^k(kb+k+1)&s_kb^k((k+1)b+k).
 \end{array}                                    \tag{5.3}
\]

Since `p_h` is a linear combination of `W_0,W_1,W_2`, (4.6) and one
`3 by 3` coefficient change give the complete list:

\[
 \begin{aligned}
 \det[I_0,I_1,p_0]
 &=(-1)^{k+1}kk!b^{6k+2}(b-1)^k\mathcal A_k,\\
 \det[I_0,I_1,p_1]
 &=(-1)^{k+1}kk!b^{6k+2}(b-1)^k
   ((k+1)b+k)\mathcal A_k,\\
 \det[I_0,p_0,p_1]
 &=-k(k!)^2b^{6k+2}(b-1)^{2k}
   (kb-3k-1)\mathcal A_k,\\
 \det[I_1,p_0,p_1]
 &= k(k!)^2b^{6k+2}(b-1)^{2k+1}\mathcal A_k.
 \end{aligned}                                  \tag{5.4}
\]

Here `I_0=W_0,I_1=W_1`; multiplying individual columns by the harmless
denominator-clearing factors used in Notes 1748 and 1752 changes only
displayed powers of `b` and `b-1`.

The third line has the unique extra root `(3k+1)/k`, proving (1.1).  The
fourth line has no extra root.  Because irrational real `alpha` cannot be
one of the negative integers in (4.7), the repaired packet has rank three
for every `b>1`.

For clarity, the newly requested fourth block is `k=3`.  If
`A_3=(alpha+1)(alpha+7) product_(j=2)^6(alpha+j)^3`, its two decisive
unnormalized minors are

\[
 \det[I_0,p_6,p_7]
 =-108b^{20}(b-1)^6(3b-10)A_3,
 \qquad
 \det[I_1,p_6,p_7]
 =108b^{20}(b-1)^7A_3.                         \tag{5.5}
\]

For the fifth block, `k=4`, put
`A_4=(alpha+1)(alpha+9) product_(j=2)^8(alpha+j)^3`.  Then

\[
 \det[I_0,p_8,p_9]
 =-2304b^{26}(b-1)^8(4b-13)A_4,
 \qquad
 \det[I_1,p_8,p_9]
 =2304b^{26}(b-1)^9A_4.                        \tag{5.6}
\]

Thus the second interface is still sufficient in both explicitly requested
packets, while the first interfaces fail at `10/3` and `13/4`.

## 6. What is and is not closed

For `m=1`, the local interface-dimension question is now closed: two
cofactor coordinates suffice at every depth, and Note 1752's physical
column ledger shows that they add no source-column cost.

Three separate global issues remain:

1. fitting the whole family of alternative packet labels into the one
   prescribed economic grid rather than considering each square chart;
2. controlling the coefficient height of `S_k` and of the required
   chart certificates at economic depth;
3. finding the correct boundary-state dimension and analogue of (3.1)
   for blocks `m>1`.

Therefore (5.4) is not a Schanuel proof and is not extrapolated beyond its
literal `m=1` matrix-Christoffel recursion.

## 7. Checker

`tools/check-all-k-two-interface-state.py` reconstructs the canonical
transforms, verifies (2.2)-(3.1) exactly through `k=6`, proves the generic
wedge identity (4.5), and checks the algebraic all-`k` reduction (5.4)
through `k=8`.  In particular it explicitly includes the fourth- and
fifth-block anchors `10/3,13/4`.
