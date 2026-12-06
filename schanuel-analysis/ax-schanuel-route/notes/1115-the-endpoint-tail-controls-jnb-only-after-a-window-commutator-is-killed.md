# The endpoint tail controls JNB only after a window commutator is killed

Status: the endpoint-tail formula of Note 1114 is corrected for the actual
source-degree window used by `page_data`.  There is an additional finite
commutator because the wall-row column cutoff does not commute with source
normalization.  This commutator is nonzero as a matrix, but its page jump is
annihilated by the actual relation shell in every audited case through page
four.  Conditional on this smaller annihilation lemma, JNB is exactly the
rank profile of the endpoint tail.  Independently, the entire `u=0` source
prefix is proved zero, so no pivot can occur before `u=1`.

The small chart `(s,n)=(2,2)` is a genuine finite exception and is recorded
separately.

## 1. The missing column mask

For a wall row of source degree `q`, the actual matrix keeps only source
nodes

\[
 u\ge q-B+1.                                                \tag{1}
\]

Let `P_q` be the diagonal projection to these columns.  Note 1114 used the
unmasked full row

\[
 A_m^{\rm full}=A_0^{\rm full}Q_m+R_m.                     \tag{2}
\]

The actual row is

\[
 A_m^{\rm win}=A_m^{\rm full}P_q.                          \tag{3}
\]

Since `A_0^win=A_0^full P_q`, equations (2)--(3) give

\[
\boxed{
 A_m^{\rm win}
 =A_0^{\rm win}Q_m+R_mP_q
 +A_0^{\rm full}(Q_mP_q-P_qQ_m).}                          \tag{4}
\]

Thus the normalized wall row is

\[
\boxed{
 \widehat A_m^{\rm win}=A_0^{\rm win}
 +\bigl(R_mP_q+\Gamma_m(q)\bigr)Q_m^{-1},}                 \tag{5}
\]

where

\[
 \Gamma_m(q)=A_0^{\rm full}(Q_mP_q-P_qQ_m).                \tag{6}
\]

The endpoint term in Note 1114 is the first summand inside parentheses.
The second is a window commutator and cannot be omitted entry by entry.

For example, at `(s,n)=(2,2)` modulo `1000003`, one actual normalized-jump
entry is `500001` while the uncorrected endpoint expression gives zero.
The same phenomenon occurs on larger bottom pages.  Therefore Note 1114's
entrywise identity applies to the full auxiliary rows, not directly to the
masked wall matrix.

## 2. Exact inverse recurrence

Put

\[
 H_m=Q_m^{-1}.
\]

Because

\[
 (Q_m)_{i,i-h}=b_h(i-h),\qquad0\le h\le m,                 \tag{7}
\]

its entries obey the finite recurrence

\[
\boxed{
 H_m(i,u)=
 -\sum_{h=1}^{\min(m,i-u)}b_h(i-h)H_m(i-h,u),quad i>u,}   \tag{8}
\]

with `H_m(u,u)=1`.  Hence the normalized endpoint contribution is the
finite sum

\[
 E_m(q,d;u)=
 \sum_{i=B-m}^{B-1}(R_mP_q)_{q,d;i}H_m(i,u).               \tag{9}
\]

Equations (8)--(9) are the promised truncated Stirling/Toeplitz form.  They
involve at most `m` endpoint nodes and local coefficient degrees at most
`s`.

## 3. The quotient commutator lemma

Let

\[
 \Delta\Gamma_m=Gamma_{m+1}Q_{m+1}^{-1}
                 -\Gamma_mQ_m^{-1}.                        \tag{10}
\]

The computations reveal the sharper statement

> **Window-commutator annihilation `WCA(s,n)`.**  For every shell class
> `[lambda] in K_m/K_(m+1)`,
> \[
> \lambda\Delta\Gamma_m=0.                                 \tag{11}
> \]

This is weaker than saying the commutator matrix vanishes.  In fact that
matrix is visibly nonzero.  It says precisely that the omitted local-degree
columns are old/lower corrections after passage to the true relation shell.

There is one unconditional row range.  At `q=B`, `P_q` removes only `u=0`.
But

\[
 b_h(0)=0\quad(h>0),                                       \tag{12}
\]

so `Q_m` fixes the `u=0` summand and commutes with `P_q`.  Therefore

\[
 \Gamma_m(B)=0                                             \tag{13}
\]

for every `m`.  The lowest old wall layer already has the pure endpoint-tail
formula without taking a quotient.

For higher wall layers, (11) is the remaining exact cancellation lemma.  It
has been verified for all shells on page three and for `(4,3),(4,4)` at the
audited primes.

## 4. Reduction of JNB to endpoint-tail prefix ranks

Assume `WCA(s,n)`.  Combining (5), (10), and (11) gives on the shell

\[
\boxed{
 \delta_{s,n}([\lambda])=
 \lambda(E_{m+1}-E_m).}                                    \tag{14}
\]

Thus for a source prefix `<=p`,

\[
 r_{s,n}(p)=\operatorname {rank}
 \left((K_m/K_{m+1})(E_{m+1}-E_m)\big|_{\le p}\right).     \tag{15}
\]

This is an exact finite Toeplitz rank identity.  JNB says that (15) jumps by
one exactly at the labels of `Pi_n` from Note 1113.

One side of the zero pattern is unconditional.  The actual wall mask (1)
removes `u=0` for every boundary row `q>=B`; equivalently, in (8),
`H_m(i,0)=0` for every endpoint node `i>0`.  Hence

\[
\boxed{r_{s,n}(p)=0\quad\hbox{for every source prefix before }u=1.} \tag{16}
\]

So there are no pre-candidate pivots in source position.  What remains is
the finer rank profile among the chart kinds at `u=1`.  Note 1113 proves
their candidate local diagonal coefficients are one; the still-unproved
part is that the shell combination in (15) cannot cancel those units or
create an intermediate chart-kind jump.

## 5. The page-two chart exception

The stable two-arm list does not describe `(s,n)=(2,2)`.  Its actual source
pivots are

\[
\boxed{
 (1,2,0,0),\ (1,2,2,0),\ (1,1,0,0).}                     \tag{17}
\]

The middle pivot belongs to the finite saturated-chart boundary and has
`r=2`, rather than the stable arm label `(1,1,0,1)`.  This is not a failure
of rank: the shell dimension is still three and every jump is one.  It must
be retained as a finite base case in any induction proving JNB.

Both primes `1000003` and `1000033` give (17).  For `s>=3`, all audited
shells use the stable list `Pi_n`.

## 6. Verification

Run

```text
python tools/check-tail-jnb-rank-profile.py
```

The checker constructs `H_m` from (8), constructs the endpoint and
commutator terms of (5) separately, and verifies:

1. their sum equals the actual normalized page jump;
2. the commutator matrix is generally nonzero but its shell image has rank
   zero;
3. the endpoint term alone gives the actual shell source image;
4. the prefix before `u=1` has rank zero;
5. every candidate pivot has rank jump one, including the exceptional list
   (17).
