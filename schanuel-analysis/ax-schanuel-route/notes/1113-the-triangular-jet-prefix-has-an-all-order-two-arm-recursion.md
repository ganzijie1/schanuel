# The triangular jet prefix has an all-order two-arm recursion

Status: the source pivots observed in Note 1111 satisfy a closed all-order
recursion forced by the diagonal-plus-two-arms chart.  The formal `Q/Z`
triangle has the same first `n` associated symbols, and every proposed
diagonal coefficient is exactly one.  Therefore the full triangular-jet
prefix theorem is reduced to one precise no-backflow rank-profile statement.
That statement is verified in the stable chart range through `s=5` at a good
prime and for the first defective shells at a second prime.  The smallest
chart `(s,n)=(2,2)` is exceptional: its second pivot is `(1,2,2,0)` rather
than the stable diagonal pivot, so it must be retained as a finite base case.
A uniform proof of the stable finite-window zero pattern is still missing.

This note does not use the failed boundary-coordinate PCL chart.

## 1. Closed source-pivot board

Write a normalized source label as `(u,a,r,v)`.  For shell distance `n`, put

\[
 c_n=\left\lfloor{n+3\over2}\right\rfloor.                 \tag{1}
\]

Define the ordered pivot list `Pi_n` as follows:

\[
 (1,c_n,0,0),(1,c_n-1,0,0),\ldots,(1,1,0,0),               \tag{2}
\]

followed, for `1<=v<=floor(n/2)`, by

\[
 (1,1,0,v),                                                 \tag{3}
\]

and also

\[
 (1,0,0,v)\quad\hbox{if }2v+1\le n.                        \tag{4}
\]

The length is

\[
 c_n+\left\lfloor n/2\right\rfloor
     +\left\lfloor(n-1)/2\right\rfloor
 =n+\left\lceil n/2\right\rceil.                          \tag{5}
\]

Thus it has exactly the shell dimension.

The recursion is particularly transparent.  If `n=2k`, then

\[
 \Pi_{2k+1}=(1,k+2,0,0),\ \Pi_{2k},\ (1,0,0,k).            \tag{6}
\]

If `n=2k+1`, then

\[
 \Pi_{2k+2}=\Pi_{2k+1},\ (1,1,0,k+1).                     \tag{7}
\]

Equations (6)--(7) are exactly the alternating Taylor-parity rule: an odd
extension opens a new diagonal cell and completes the preceding arm pair;
an even extension opens the first cell of the next arm pair.

## 2. The triangle is the first `n` cells

Let `delta_(s,n)` be the page-jump map of Note 1111,

\[
 \delta_{s,n}([\lambda])=
 \lambda(\widehat C_{m+1}-\widehat C_m),\qquad m=s-n,       \tag{8}
\]

where hats denote exact source normalization.  Give its target the declared
decreasing-`a` source filtration.  Away from the finite chart-boundary base
cases, the triangular-jet-prefix statement is

\[
 \boxed{
 \operatorname {piv}(\operatorname {im}\delta_{s,n})=Pi_n,
 \qquad
 T^{Q/Z}_{s,n}=\delta_{s,n}^{-1}
 \operatorname {span}(R_1,\ldots,R_n),}                    \tag{9}
\]

where `R_i` is the canonical pivot row at the `i`-th label of `Pi_n`.

The first equality gives the whole shell.  The second says that the first
`n` cells are the formal `Q/Z` triangle; the remaining `ceil(n/2)` cells
are the half suffix.  In particular, the triangle prefix itself obeys

\[
\begin{aligned}
 T_{2k+1}^{\rm in}&=(1,k+2,0,0),\ T_{2k}^{\rm in},\\
 T_{2k+2}^{\rm in}&=T_{2k+1}^{\rm in},\
   \text{the next unused arm cell}.
\end{aligned}                                               \tag{10}
\]

This is the requested replacement for an old-boundary-coordinate formula.

## 3. Parts that follow directly from the coefficient formula

For a diagonal chart kind `(a,0,v)`, specialize the exact coefficient
formula of `check-general-stable-boundary-symbol.py` to source degree `v`
and deficit `a+2v`.  Its constraints force

\[
 \alpha=0,\qquad \ell=v,\qquad \beta=0.                    \tag{11}
\]

There is one term, and

\[
 [t^vw^{a+2v}]f_{a,0,v}
 ={v!S(v,v)\over v!}=1.                                   \tag{12}
\]

Therefore every cell in (2)--(4) has unit local diagonal coefficient, in
every characteristic exceeding the finite truncation.  Cancellation cannot
come from the local chart coefficient.

There is also an exact first-column vanishing.  For `u=0`,

\[
 ((e^t-1)/t)^u=1,                                          \tag{13}
\]

so both the raw boundary block and its normalization are independent of the
Stirling level.  Hence

\[
 (\widehat C_{m+1}-\widehat C_m)_{u=0}=0.                  \tag{14}
\]

The first possible page-jump pivot is consequently `u=1`, exactly as in
`Pi_n`.

Finally, Notes 1080 and 1087 identify the formal `Q/Z` shell symbols with
the diagonal cells followed by the paired arms.  Taylor parity sends the
two arm deficits `2v,2v+1` to one successive pair.  Equations (6)--(7) then
show that its degree-`n` outer triangle consists of the first `n` labels of
`Pi_n`.  Thus the associated-graded version of the second equality in (9)
is proved.

## 4. The exact remaining no-backflow statement

Order all source columns as in Note 1111.  For a prefix ending at a source
label `p`, let

\[
 r_{s,n}(p)=\operatorname {rank}
 \left(\operatorname {im}\delta_{s,n}\big|_{\le p}\right). \tag{15}
\]

The remaining assertion is

> **Jet no-backflow `JNB(s,n)`.**  The jumps of (15) are exactly one at the
> labels of `Pi_n` and zero at every earlier/intermediate source label.

This is equivalent to the first equality in (9).  Because (12) proves all
candidate diagonal entries nonzero, `JNB` is only a structural-zero claim:
lower boundary corrections must not enter an already completed source-jet
prefix.

Conditional on `JNB`, the formal packet and the RREF prefix have the same
`n` distinct unit initial symbols.  Both have dimension `n` by the formal
independence theorem of Note 1087.  Filtered triangular elimination then
gives

\[
 \boxed{T^{Q/Z}_{s,n}=T^{\rm jet}_{s,n}.}                  \tag{16}
\]

So (16) needs no determinant estimate beyond `JNB`; all nonzero diagonal
factors have already been computed in (12).

## 5. Finite evidence and counterexample checks

The exact modular page-jump computation gives the following pivot lists:

\[
\begin{array}{c|l}
n&\Pi_n\\ \hline
1&(1,2,0,0),(1,1,0,0)\\
2&\Pi_1,(1,1,0,1)\\
3&(1,3,0,0),(1,2,0,0),(1,1,0,0),(1,1,0,1),(1,0,0,1)\\
4&\Pi_3,(1,1,0,2)\\
5&(1,4,0,0),\Pi_4,(1,0,0,2).
\end{array}                                                  \tag{17}
\]

Every shell on page `s=5`, and every shell on page `s=3`, agrees with
(1)--(4) modulo `1000003`.  The defective cases `(4,4)` and `(5,5)` agree
also modulo `1000033`.  No counterexample to stable `JNB` occurs in this
range.  The unrestricted pivot formula does have the smallest-page exception

\[
 \operatorname {piv}(\operatorname {im}\delta_{2,2})
 =((1,2,0,0),(1,2,2,0),(1,1,0,0)).
\]

This is a saturated-chart boundary effect.  It does not affect the proposed
stable recursion, but it disproves any statement of (9) without explicit
finite base cases.

There is, however, a counterexample to the tempting stronger rule
"triangle equals all `v=0` pivots": at `n=4`, the fourth triangular pivot is

\[
 (1,1,0,1).                                                  \tag{18}
\]

Thus crossing Hermite blocks is essential.  Likewise, the old boundary
coordinate rule fails at `n=5`; Note 1111 shows that `(42,5)` is a tail of
the first triangular pivot row.  Neither failure contradicts (9).

## 6. Verification

The inexpensive all-order local audit is

```text
python tools/check-triangular-jet-prefix-recurrence.py --maximum 20
```

It verifies (5)--(7) and the unit coefficient (12) at two primes.  The
actual page-jump audit is

```text
python tools/check-actual-triangular-jet-modp.py
```

That checker now asserts the full pivot formula (1)--(4), constructs the
first `n` actual relation rows, and checks the half-suffix cardinality.
