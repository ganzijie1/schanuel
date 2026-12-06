# The critical page has quadratic radial order

> **RETRACTED (Note 1328).**  This note incorrectly transferred the local
> all-height source-wall cutoff \(J_s\) to the nonstable global width
> \(L=2s+1\).  Stable embedding requires
> \(2L+1\ge B_s=s^2+3s+1\), so a critical page at \(L=\Theta(s)\)
> has actual row degree \(2L+1+s=O(L)\), as in Note 1315.
> None of the claimed one-page quadratic-order consequences below may be
> used.  Quadratic order can only come from the complete global sequence
> of pages through \(T=\Theta(L^2)\).

## 1. Correction of the endpoint-coordinate confusion

Three different degree parameters occur in the endpoint calculation:

1. the global box width `L`;
2. the clean-page/Hermite height `s`;
3. an internal Taylor degree in the normalized endpoint Schur block.

Notes 1289 and 1294 use

\[
                         Q=2L+1+s                            \tag{1.1}
\]

for item 3.  Note 1315 incorrectly treated `Q+1` as the vanishing order of
the original scalar auxiliary function.

The original all-height construction instead uses, in the notation of
Notes 1071, 1122, and 1282,

\[
 D_s=2s+1,\qquad B_s=s^2+3s+1,
 \qquad J_s=B_s+s=s^2+4s+1.                    \tag{1.2}
\]

The source relations entering the endpoint problem already vanish in all
original radial rows below `J_s`; the endpoint Schur block records the
remaining normalized boundary comparison at that cutoff.  Therefore the
relevant scalar zero order is `J_s`, not `Q+1`.

## 2. Critical width has the desired quadratic surplus

The anchor-visible regime proved in Notes 1288--1314 is

\[
 \left\lceil{s+2\over2}\right\rceil\le L\le2s+1. \tag{2.1}
\]

Thus `L=Theta(s)` along any fixed-ratio critical sequence, and (1.2) gives

\[
                         \boxed{J_s=\Theta(L^2).} \tag{2.2}
\]

The exponential type of the pulled-back box remains `tau=O(L)`.  Hence

\[
 {J_s\over\tau}=\Theta(L),
 \qquad
 J_s\log(J_s/\tau)=\Theta(L^2\log L).             \tag{2.3}

This is exactly the scale needed for a one-center Jensen argument.  The
local anchor theorem is therefore not merely a linear-order block: it is
the pointed boundary theorem at a quadratic radial cutoff.

## 3. Correct remaining one-center tasks

For `alpha=log(2)log(3)`, a one-center proof now requires:

1. **global pointed assembly:** show that the all-height corrected source
   relation whose endpoint quotient is closed by Notes 1304--1314 is an
   actual polynomial `P_s` satisfying
   \[
   \operatorname{ord}_{t=1}P_s(t\log2,t\log3,2^t,3^t)\ge J_s,
   \qquad P_s(0,0,1,1)=1;
   \]
2. **sharp inhomogeneous Siegel height:** construct that normalized vector
   with
   \[
                         h(P_s)<(1-\epsilon)
                         J_s\log(J_s/\tau_s)       \tag{3.1}
   \]
   for one fixed `epsilon>0`, including all denominator and conjugate
   costs;
3. **entire growth:** apply the exact one-zero disk inequality with the
   polynomial and exponential type terms retained.

The generalized Bernoulli collection in Note 1286 already gives local
corrected-lift height `O(s^2 log s)`, the same scale as (2.3).  What remains
is a leading-constant comparison, not a lost polynomial power.

## 4. Role of multicenter CKB

The center-Krylov theorem of Note 1320 remains a valid and useful stronger
target, especially for general Schanuel defects.  It is not necessary for
the first `log(2)log(3)` contradiction if the one-center constant in (3.1)
can be made strict.  The proof should therefore pursue the one-center
height ledger first and retain CKB as the fallback/global propagation
theorem.

## 5. Formal check retained with corrected meaning

`lean_checks/CriticalAnchorJensenLedgerCheck.lean` correctly proves the
internal inequality

\[
 Q+1=2L+s+2\le4L
\]

under the clean-page bound.  Its module comment and theorem names now
explicitly call this the endpoint-internal order; it is not a statement
about `J_s`.
