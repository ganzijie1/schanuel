# Note 1542. Grid-spacing Rees degeneration is diagonal and does not prove prefix predictability

## 1. Exact scaling identity

Replace every triangular node \((k,s)\) by \((\epsilon k,\epsilon s)\),
with \(\epsilon\ne0\), and retain ordinary \(K\)-derivative jet
coordinates.  The evaluation matrix is

\[
 B_\epsilon((q,v),(s,k,i))
 =\epsilon^{q+v-i}B_1((q,v),(s,k,i)).                 \tag{1.1}
\]

Thus, with diagonal matrices indexed by monomial weight and jet order,

\[
 \boxed{B_\epsilon=D_{q+v}(\epsilon)B_1D_{-i}(\epsilon).}          \tag{1.2}
\]

If \(P_r^{(\epsilon)}\) represents the universal compatible derivative
jet \(U_r\), then equivalently

\[
 P_r^{(\epsilon)}(K,S)
 =\epsilon^rP_r^{(1)}(K/\epsilon,S/\epsilon),          \tag{1.3}
\]

and hence

\[
 [K^qS^v]P_r^{(\epsilon)}
 =\epsilon^{r-q-v}[K^qS^v]P_r^{(1)}.                  \tag{1.4}
\]

For rows \(r_1,\ldots,r_m\) and columns
\((q_1,v_1),\ldots,(q_m,v_m)\), every minor therefore satisfies

\[
 \det M_\epsilon
 =\epsilon^{\sum_a r_a-\sum_b(q_b+v_b)}\det M_1.      \tag{1.5}
\]

After the only Rees row/column normalization which makes this minor
regular, its special-fibre value is exactly the old determinant.  Thus
the spacing degeneration preserves the Forney spectrum, but it does not
turn its nonvanishing into a simpler determinant.

## 2. Why the naive leading-position argument is circular

For a single row, multiplying (1.3) by
\(\epsilon^{d-r}\), where \(d\) is its degree, gives at \(\epsilon=0\)
the highest homogeneous part of \(P_r^{(1)}\).  For several rows this is
a predictable-degree/Popov limit only if their shifted leading forms are
already independent.  That independence is precisely what the desired
Forney lower bound is meant to establish.

It fails for the raw compatible-jet prefix.  At \(D=8\), the raw degrees
of \(U_1,\ldots,U_5\) are

\[
 (25,24,25,24,25),                                    \tag{2.1}
\]

whereas the exact prefix Forney spectrum is

\[
 (23,24,24,24,25).                                    \tag{2.2}
\]

So equal-degree leading parts cancel twice.  This is not merely a defect
of the full \(H^0\).  In the prefix prescribed by the corrected cutoff at
\(D=20\), namely \(W_{20,5}\), the raw degrees and Forney spectrum are

\[
 (121,120,121,120,121),
 \qquad(119,120,120,120,121).                          \tag{2.3}
\]

The cancellation occurs inside the actual selected prefix.  It remains
harmless for the desired bound because \(119>T=112\), but it rules out a
proof which simply assigns distinct raw leading positions to the \(U_r\).

## 3. Relation to the nonstrict special fibre

The extra associated-graded cycles of Note 1537 are not confined to an
irrelevant complement in a way that restores raw prefix strictness:
(2.2)--(2.3) show genuine prefix leading cancellations.  On the other
hand, these examples do not disprove strictness at the much lower cutoff
\(T=\tau-O(D^{2/3})\).  They distinguish two assertions:

1. **raw-row Popov strictness**, which is false;
2. **tail injectivity**
   \(W_{D,R}\cap F_{<T}=0\), which remains viable and is all that is needed.

## 4. The smallest useful all-D intermediate theorem

Let

\[
 A_{D,h,R}=([K^qS^v]P_r)_
 {1\le r\le R,\ q+v\ge\tau_D-h}.                      \tag{4.1}
\]

The exact minimal statement is

\[
 \boxed{\operatorname {rank}A_{D,h,R}=R,\qquad
 h=\lceil D^{2/3}\rceil+1,
 \quad R=\left\lfloor{\tau_D-h-1\over D+1}\right\rfloor.}       \tag{4.2}
\]

In approximation-basis language, form the simultaneous Hermite--Pade
problem

\[
 P(k+z,s)\equiv f(z)\pmod {z^{D-s+1}},qquad
 f(z)=\sum_{r=1}^Ra_rz^r/r!.                          \tag{4.3}

Then (4.2) says that every nonzero approximant with this restricted
\(f\)-component has shifted degree at least \(\tau_D-h\).  A sufficient
block-Popov theorem is that the lexicographically ordered high Ferrers
columns of (4.1) contain an \(R\)-step leading-position staircase.  This
is a concrete leading-position assertion, weaker than raw-row strictness
and exactly strong enough for the cutoff.

The grid-spacing deformation does not prove that staircase: by (1.5),
every proposed staircase determinant is nonzero on the confluent special
fibre if and only if it was already nonzero at spacing one.  A further
structure theorem for the coupled Newton blocks is still required.

`tools/check-grid-spacing-rees-prefix-no-go.py` checks (1.1), the minor
scaling law, the exact \(D=8\) cancellation, and the actual \(D=20\)
prefix cancellation and cutoff.
