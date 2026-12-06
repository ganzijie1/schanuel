# The local pointed minor gives a quadratic-order one-center auxiliary polynomial

> **RETRACTED ASSEMBLY (Note 1328).**  Theorem 2.1 below uses the stable
> local cutoff \(J_s=s^2+4s+1\) at the nonstable width \(L=2s+1\).
> The required source shifts extend to
> \(B_s=s^2+3s+1>2L+1\), so those all-height lifts do not lie in the
> declared critical global staircase.  The local pointed minor remains a
> valid block, but it does not produce the polynomial claimed here.

## 1. Fix a critical sequence

Assume for contradiction that

\[
                         \alpha=\log2\,\log3
\]

is algebraic.  Put `K=Q(alpha)`.  For every `s>=1`, choose the last
anchor-visible width

\[
                         L_s=2s+1                              \tag{1.1}
\]

and the all-height radial cutoff

\[
                         J_s=s^2+4s+1.                         \tag{1.2}
\]

Let `V_(s,L_s)` be the actual `K`-polynomial source staircase used by the
endpoint matrix.  Its columns are the polynomials of Note 1284, with the
critical `alpha` dependence and rational anchor functional written exactly
in Note 1296.

## 2. Pointed assembly theorem

The complete old-row matrix consists of all radial coefficient conditions
strictly below the cutoff (1.2), after the invertible Newton, Hermite, and
reflection gauges.  The current endpoint quotient is the clean-page block
at `J_s`.  The following proved inputs apply:

1. Notes 1268 and 1274 give all-height local surjectivity and corrected
   packet lifting;
2. Notes 1304--1305 prove FACE-1 in both reflection signs;
3. Notes 1309--1311 prove the FACE-2 body and exceptional exchange;
4. Note 1314 proves that adjoining the actual rational anchor row raises
   the critical old/current rank for every nonzero specialization of
   `alpha`.

Rank gain of the anchor row is equivalent, by elementary duality, to a
source vector annihilated by every old/current row but not by the anchor.
Normalize that vector at the anchor.  This proves:

### THEOREM 2.1 -- ONE-CENTER POINTED AUXILIARY EXISTENCE

For every `s>=1` there is an actual Laurent polynomial

\[
 P_s\in K[X_1,X_2,Y_1^{\pm1},Y_2^{\pm1}]          \tag{2.1}
\]

in the declared width-`L_s` source staircase such that

\[
 P_s(0,0,1,1)=1                                   \tag{2.2}
\]

and, for

\[
 f_s(t)=P_s(t\log2,t\log3,2^t,3^t),              \tag{2.3}
\]

one has

\[
                         \operatorname{ord}_{t=1}f_s(t)\ge J_s. \tag{2.4}
\]

In particular `f_s` is not identically zero, because `f_s(0)=1`.

The theorem is an existence statement over `K`.  It does not yet assert a
small enough coefficient height.

## 3. Exact type and circle-growth bound

Write `||P_s||_1` for the sum of the absolute values of its coefficients at
the distinguished embedding.  The Laurent frequency box gives

\[
 \tau_s\le L_s(\log2+\log3)=L_s\log6.             \tag{3.1}
\]

The additive degrees are at most `L_s` in each coordinate.  Consequently,
on `|t|=R>=1`,

\[
 \log\lVert f_s\rVert_R
 \le \log\lVert P_s\rVert_1
    +2L_s\log(C_0R)+\tau_sR,                     \tag{3.2}
\]

where `C_0=max(1,log2,log3)` may be replaced by any fixed larger constant.
The number of source monomials can instead be absorbed into
`log||P_s||_1`; it contributes only `O(log L_s)` if max norm is used.

## 4. The exact one-zero Jensen inequality

The disk Blaschke factor for a zero of order `J_s` at `t=1` gives, for
every `R>1`,

\[
 0=\log|f_s(0)|
 \le\log\lVert P_s\rVert_1
   +2L_s\log(C_0R)+\tau_sR-J_s\log R.            \tag{4.1}
\]

Since `J_s/tau_s -> infinity`, choose

\[
                         R_s={J_s\over\tau_s}.     \tag{4.2}
\]

Then

\[
 0\le\log\lVert P_s\rVert_1
   +2L_s\log(C_0J_s/\tau_s)
   +J_s-J_s\log(J_s/\tau_s).                     \tag{4.3}
\]

Here

\[
 J_s\log(J_s/\tau_s)
 =s^2\log s+O(s^2),                               \tag{4.4}
\]

while the additive polynomial term in (4.3) is only `O(s log s)`.

Therefore the following strict coefficient estimate would contradict
(4.3):

\[
 \boxed{
 \log\lVert P_s\rVert_1
 \le(1-\varepsilon)s^2\log s+O(s^2)
 }                                                 \tag{4.5}
\]

for one fixed `epsilon>0` and all sufficiently large `s`.

## 5. The remaining arithmetic gate

Note 1286 proves the correct polynomial scale

\[
                         h(P_s)=O(s^2\log s),      \tag{5.1}
\]

but does not determine a leading constant below one after anchor
normalization.  The proof has now reached a sharp, single quantity:

> **POINTED PRIMITIVE HEIGHT.**  Choose the vector in Theorem 2.1 so that
> its distinguished coefficient norm satisfies (4.5), while every
> conjugate and finite-place denominator is included in the same global
> height ledger.

The huge source/kernel margin at `L_s=2s+1` is potentially decisive.  The
ambient-box dimension is

\[
 C_s=(L_s+1)^2(2L_s+1)^2=64s^4+O(s^3),            \tag{5.2}
\]

The actual predeclared lower staircase \(\Lambda_{L_s}\) omits the
explicit terminal surplus \(\Delta_{L_s}=O(L_s^2)\), whose ledger is
implemented in tools/check-explicit-total-degree-central-staircase.py.
Hence its actual dimension is

\[
 |\Lambda_{L_s}|=C_s-\Delta_{L_s}=64s^4+O(s^3).    \tag{5.2a}
\]

whereas the raw radial row count through `J_s` is

\[
 R_s=J_s(2L_s+J_s)=s^4+O(s^3).                   \tag{5.3}
\]

Thus the constraint/source ratio tends to `1/64`.
This ratio alone does **not** imply a pointed inhomogeneous Siegel bound:
the anchor may see only a badly conditioned quotient direction while all
short kernel vectors lie in its kernel.  Note 1323 isolates the additional
compatible-splitting statement needed to exploit either this ratio or the
explicit RGL lifts.

The next task is therefore PAS from Note 1323 (or a pointed lattice theorem
with an additional nonconcentration hypothesis verified for the actual
divided radial matrix), not merely an unpointed homogeneous Siegel lemma.
