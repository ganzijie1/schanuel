# Note 1686. The economical Pluecker chart reduces the missing bridge to one low-height linear-form inequality

## 1. Result of the audit

Keep the notation of Note 1684.  Thus

\[
 N=ST,\qquad M=\lceil(1+\delta)N\rceil,
 \qquad \beta_{ij}=i+j\alpha,
\tag{1.1}
\]

with an inessential truncation of the square packet to exactly $M$
columns.  The positive Schur ratios do transfer to the economical packet at
the level of exact Pluecker coordinates.  They do **not** by themselves give
a lower bound for the value of a large-kernel Siegel vector.  After choosing
one nonzero economical base minor, the remaining obstruction is exactly one
linear form in the $M-N$ free coordinates of that vector.

More precisely, the required input is the height-sensitive inequality

\[
 -\log {\left|\sum_{e\notin B}u_e(\theta)R_e^B(\theta)\right|_\sigma
       \over
       \max_{e\notin B}|u_e(\theta)|_\sigma\,
       \max_{e\notin B}|R_e^B(\theta)|_\sigma}
 \le C_0\{B+q^2\log(q+2)\}
      +C'SL\log(T+2)+O_S(T),
\tag{1.2}
\]

whenever the numerator is nonzero.  Here $u_e(\Theta)$ are the free
coordinates of the polynomial Siegel vector, $B$ and $q$ bound their
coefficient height and degree, $L=s-T<\delta T+O_S(1)$, and
$R_e^B$ is the normalized Ferrers-edge Pluecker coordinate defined below.
The constants $C_0,C'$ in the leading terms must be independent of $S$.

With the large-kernel Siegel estimate

\[
 B\le {C\over\delta}T\log(T+2)+O_S(T),
\tag{1.3}
\]

inequality (1.2) has exactly the target main cost

\[
 {C_0C\over\delta}T\log T+C'SL\log T+O_S(T).
\tag{1.4}
\]

This note proves the linear-algebra reduction to (1.2), including all base
deletions.  It does not prove (1.2).  That inequality is a
relation-sensitive transcendence estimate, not a consequence of total
positivity, Neville elimination, or matroid basis exchange.

## 2. The integer columns must stay inside the polynomial pivot

Let

\[
 f_N(\beta)=\prod_{p=0}^{N-1}(\beta-p).
\tag{2.1}
\]

The economical packet contains the $r$ columns

\[
 \beta_{i0}=i,\qquad 0\le i<r.
\tag{2.2}
\]

For $r<N$, all of them are zeros of $f_N$.  Since $\alpha$ is
irrational, no column with $j>0$ is an integer.  Consequently the formula
which projectively divides a nonpolynomial column by $f_N(\beta)$ cannot be
applied coordinatewise to the whole economical packet.  The apparent poles
at (2.2) are removable only after those columns are retained as common
polynomial-pivot columns.

This has a clean exact formulation.  Let $A$ be the $N$-row initial
Hermite matrix, let

\[
 P=\{0,1,\ldots,N-1\},\qquad H=A_P,
 \qquad C=H^{-1}A.
\tag{2.3}
\]

The columns $C_p$, $p\in P$, are the standard basis.  If an economical
base $B$ of size $N$ is written

\[
 B=C_0\sqcup E,\qquad C_0=B\cap P,
 \qquad Q=P\setminus C_0,
\tag{2.4}
\]

then expansion along the common identity columns gives

\[
 {\det A_B\over\det H}
   =\varepsilon(B,P)\det C_{Q,E},
 \qquad \varepsilon(B,P)\in\{\pm1\}.
\tag{2.5}
\]

Thus the polynomial-pivot normalization does reach every economical base,
but through a complementary minor of size $N-|C_0|$, not through the
product of $N$ scalar reciprocals $1/f_N(\beta)$.  In the square packet
one usually has $|C_0|=r\asymp\sqrt N$, so this complementary minor still
has order $N-r\asymp N$.  The fixed-size first-layer determinant of Note
1679 does not estimate it.

Strict total positivity gives the sign and nonvanishing of (2.5), after the
usual ordered row and column signs.  A Neville factorization expresses it as
a product of positive pivots and multipliers.  Without a quantitative
telescope, however, multiplying the individual bounds over $N-r$ stages
recovers a quadratic-size ledger.  Formula (2.5) is therefore the correct
base-change identity, not yet the desired height bound.

## 3. One Pluecker chart handles every column deletion

Let $F$ be any field, let $A\in F^{N\times M}$ have rank $N$, and fix
an ordered base $B$ with

\[
 p_B=\det A_B\ne0,\qquad E=\{1,\ldots,M\}\setminus B.
\tag{3.1}
\]

For $e\in E$, define the fundamental circuit $z^{(e)}\in\ker A$ by

\[
 z_e^{(e)}=1,\qquad z_{e'}^{(e)}=0\ (e'\in E\setminus\{e\}),
 \qquad z_B^{(e)}=-A_B^{-1}A_e.
\tag{3.2}
\]

Cramer's rule writes every entry of $z_B^{(e)}$ as a signed adjacent-base
Pluecker ratio

\[
 (z_B^{(e)})_b
 =\pm {p_{B-b+e}\over p_B}.
\tag{3.3}
\]

Every kernel vector has the unique chart expansion

\[
 c=\sum_{e\in E}u_ez^{(e)},\qquad u_e=c_e.
\tag{3.4}
\]

This is the promised simultaneous treatment of all column deletions: no
separate cofactor construction is required.  If

\[
 \rho_B=\max_{b\in B,e\in E}
       \left|{p_{B-b+e}\over p_B}\right|_\sigma,
 \qquad d=M-N,
\tag{3.5}
\]

then (3.2)--(3.4) give the exact norm comparison

\[
 \|u\|_{\sigma,\infty}\le\|c\|_{\sigma,\infty}
 \le \max(1,d\rho_B)\|u\|_{\sigma,\infty}.
\tag{3.6}
\]

Consequently a bound for economical adjacent-base ratios costs only

\[
 \log^+(d\rho_B)
\tag{3.7}
\]

in passing between the selected coefficient norm and the free-coordinate
norm.  This part is genuinely projective and common polynomial content
cancels.

Now append a Ferrers row $v$.  Put

\[
 R_e^B=vz^{(e)}
 =v_e-v_BA_B^{-1}A_e
 ={\det\begin{pmatrix}A_B&A_e\\v_B&v_e\end{pmatrix}
    \over\det A_B},
\tag{3.8}
\]

with the displayed column order fixing the sign.  Equations (3.4) and (3.8)
give the key identity

\[
 vc=\sum_{e\in E}u_eR_e^B.
\tag{3.9}
\]

The positive Cauchy/Schur analysis estimates the individual $R_e^B$ and
their ratios along suitable Ferrers edges.  It does not estimate the sum in
(3.9) for an arbitrary Siegel vector.

## 4. Why total positivity and basis exchange stop at (3.9)

Suppose all ordered maximal minors of $A$ are positive.  Then (3.3) has a
controlled alternating sign pattern, and the edge coordinates (3.8) have the
corresponding oriented-matroid signs.  The coefficients $u_e$ in (3.9),
however, are not sign constrained.  Siegel's lemma gives small height; it
does not place $u$ in one positive orthant.  Hence positive summands can
cancel after the circuit signs are included.

The smallest exact example already occurs for

\[
 A=\begin{pmatrix}1&1&1&1\\1&2&3&4\end{pmatrix}.
\tag{4.1}
\]

Every ordered $2$-minor is positive.  Relative to the first two columns,
the two fundamental circuits are

\[
 z^{(3)}=(1,-2,1,0),\qquad
 z^{(4)}=(2,-3,0,1).
\tag{4.2}
\]

For the next Vandermonde row $v_2=(1,4,9,16)$,

\[
 R_3=2,\qquad R_4=6,
\tag{4.3}
\]

but

\[
 3z^{(3)}-z^{(4)}=(1,-3,3,-1)
\tag{4.4}
\]

annihilates $v_2$ exactly.  Its first surviving Vandermonde row is the
cubic row.  Thus strict total positivity does not prevent the first
surviving edge from moving.

Height dependence is also quantitatively necessary.  For $Q\ge2$, set

\[
 c_Q=3Qz^{(3)}-(Q-1)z^{(4)}.
\tag{4.5}
\]

Then $v_2c_Q=6$, while $\|c_Q\|_\infty\gg Q$.  Therefore

\[
 -\log {|v_2c_Q|\over\|c_Q\|_\infty}
 \ge \log Q-O(1).
\tag{4.6}
\]

Any valid projective lower bound must pay at least linearly in logarithmic
coefficient height.  Pluecker relations or Neville multipliers alone cannot
supply this term.

The three-term Pluecker exchange relation does not change the conclusion.
It compares products of base minors and is subtraction-free only after an
orientation-dependent rearrangement.  It controls the chart coefficients
in (3.3), not the signed linear form (3.9).  Likewise, a path through the
basis-exchange graph can compare individual minors, but a naive path has
order $N(M-N)$ edges and gives no cancellation theorem for the $u_e$.

## 5. Where the large-kernel height enters

For $d=M-N\asymp\delta N$, the polynomial Siegel construction is expected
to give a nonzero $c(\Theta)$ with the bound (1.3).  Passing to

\[
 u(\Theta)=c_E(\Theta)
\tag{5.1}
\]

does not increase coefficient height or degree: it is a coordinate
projection.  At the selected embedding, (3.6) accounts for the possible
loss between $\|u(\theta)\|_\infty$ and
$\|c(\theta)\|_\infty$.  Hence the analytic base-change problem and the
arithmetic cancellation problem separate exactly as follows:

1. bound $\log^+(d\rho_B)$ and the individual edge spread of the
   $R_e^B$ by $C'SL\log T+O_S(T)$;
2. prove (1.2) for polynomial tuples $u$ of coefficient height $B$ and
   degree $q$.

The conditional compact-mass reduction of Note 1685 isolates part of the
first item for the distinct-node analytic ensemble, but its hard-edge tail
target is not yet proved and its hypotheses have not been transferred to all
required bases.  It does not address the second item.  At the alleged
relation, $u_e(\theta)$ are evaluations of low-height polynomials at a
transcendental number, so ordinary number-field Liouville inequalities do
not apply.

One cannot choose a new $u$ after seeing the edge merely to make all terms
of (3.9) have the same sign.  Such a choice must still satisfy the global
polynomial construction, denominator, degree, and height constraints.  A
sign-compatible complex kernel vector exists in some charts, but there is no
proved low-height arithmetic selection theorem for it.

## 6. The minimal remaining theorem

The arithmetic/linear-algebra gap of Note 1684 can now be stated without a
reference to raw cofactors.

> **Economical low-height Pluecker linear-form lemma.**  For every required
> economical base $B$, every first surviving Ferrers row of common depth
> $T\le s<T+\delta T+O_S(1)$, and every nonzero polynomial tuple
> $u=(u_e)_{e\notin B}$ arising from the large-kernel Siegel construction,
> the nonzero linear form (3.9) satisfies (1.2), while (3.5) satisfies
> \[
> \log^+(d\rho_B)\le C'SL\log(T+2)+O_S(T),
> \tag{6.1}
> \]
> with $C_0,C'$ independent of $S,\delta,T$.

This is the smallest height-sensitive basis-exchange statement that would
finish the bridge.  It is weaker than separately bounding primitive
polynomial gcds of every cofactor tuple, because common content never enters
(3.6) or (3.9).  It is stronger than a positive-minor theorem, because it
controls cancellation by the actual low-height Siegel coordinates.

If this lemma is granted, substituting (1.3) and $L<\delta T+O_S(1)$
recovers the conditional ledger of Note 1684:

\[
 -\log {|vc|_\sigma\over\|c\|_{\sigma,\infty}}
 \le {C_0C\over\delta}T\log T
      +C'S\delta T\log T+O_S(T).
\tag{6.2}
\]

One may then first choose $\delta$ so that $C'\delta$ is small and next
choose $S\gg C_0C/\delta$.  Without (1.2), this final comparison is still
conditional.  In particular, neither the anchored Gel'fond statement nor
Schanuel's conjecture is proved.

`tools/check-economical-plucker-height-gap.py` verifies (2.5), the
fundamental-circuit reconstruction (3.2)--(3.4), the residual identity
(3.9), strict total positivity of (4.1), the exact cancellation (4.4), and
the unavoidable height loss (4.5)--(4.6).
