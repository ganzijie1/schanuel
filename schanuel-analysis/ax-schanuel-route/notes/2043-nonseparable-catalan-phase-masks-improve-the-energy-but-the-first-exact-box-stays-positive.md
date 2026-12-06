# Note 2043. Nonseparable Catalan phase masks improve the energy, but the first exact box stays positive

## 1. The direct target is MKAS, not a weight return

Put (s=e+\pi).  After exact columnwise beta-denominator clearing, write

\[
 F_n(S)=\det Z_n(S)\in\mathbf Z[S],\qquad
 f_n=F_n/\operatorname {cont}F_n\in\mathbf Z[S],
 \quad E_n={1\over n^2}\log|f_n(s)|.                  \tag{1.1}
\]

The **MKAS gate** is an infinite sequence on which (f_n(s)\ne0),
(\deg f_n=O(n)), and

\[
                   \log|f_n(s)|\le-c n^2+o(n^2)       \tag{1.2}
\]

for some (c>0).  If (s=a/b) in lowest terms, then
(b^{\deg f_n}f_n(a/b)) is a nonzero integer.  Its lower bound costs only
(O(n)), contradicting (1.2).  Thus direct irrationality of (e+\pi)
needs MKAS alone; Note 2042's returns at ((2e,2\pi)), ((3e,3\pi)) are
irrelevant to this implication.  Formula (1.1) charges raw size plus the
exact denominator cost minus the complete content: it is the primitive/net
energy, not a partial ledger.

## 2. A deformation beyond Note 2002

Note 2002 exhausted 470,448 small packets with one global channel sign.
We now allow an entrywise feature mask

\[
 C_{rk}(S)=\sum_{m\in M}\Lambda_S(P_rx^m)V_{mk}
 +\sum_{m\in M}\epsilon_{rm}\Lambda_S(D_rx^m)W_{mk},
 \qquad \epsilon_{rm}\in\{\pm1\}.                    \tag{2.1}
\]

This is strictly broader than a separable row sign times feature sign.  It
retains the exact mixed functional and integerization, and replaces the
second Cauchy kernel by the row-dependent polynomial
(K_r(z)=\sum_m\epsilon_{rm}z^m).  Arbitrary masks can break the reflection
proof of the universal (2^{g^2}) divisor, so finite orders below use the
complete exact content.  An all-order candidate must prove a new content
theorem.

## 3. Exact finite no-go for every mask at orders three and four

For Note 2002's (n=3) optimum, all (2^9=512) masks were enumerated.
After removing zero, constant, and one-term determinants, 448 remain.  Every
one satisfies the rigorously certified inequality (|f_3(e+\pi)|>1).  The
optimum is unchanged:

\[
 f_3(S)=840-356S+S^2+6S^3,quad
 \operatorname {cont}F_3=12,quad E_3=0.16648663296209615\ldots . \tag{3.1}
\]

For the (n=4) optimum, all (2^{16}=65,536) masks were enumerated;
61,440 are nondegenerate, and every one again has (|f_4(e+\pi)|>1).
Nonseparable mixing nevertheless gives a genuine improvement.  The best
row-major mask is

\[
(-,-,-,-; -,-,-,-; -, +,-,-; +,-,+,-),             \tag{3.2}
\]

and gives

\[
\begin{aligned}
 f_4(S)&=840-100359S+90205S^2-25834S^3+2277S^4,\\
 \operatorname {cont}F_4&=288,qquad
 E_4=0.5043647601671664\ldots .                        \tag{3.3}
\end{aligned}
\]

These no-go inequalities are exact, not numerical guesses.  The checker
encloses (e) by rational factorial-series bounds, encloses
(\pi=16\arctan(1/5)-4\arctan(1/239)) by alternating rational bounds, and
evaluates every primitive polynomial with rational interval arithmetic.

## 4. Larger reconnaissance

At (n=5), a fixed-seed search of 25,000 arbitrary masks followed by the
Hamming-radius-two neighbourhood of the incumbent found

\[
\begin{aligned}
 f_5(S)={}&-34514721216+63147947688S-44573621460S^2\\
          &+15171938521S^3-2480717031S^4+154459494S^5,\\
 \operatorname {cont}F_5={}&16,qquad
 E_5=0.5838652492998158\ldots .                        \tag{4.1}
\end{aligned}
\]

The mask is

\[
(-,+,+,+,-; +,-,+,+,-; -,-,-,-,+; -,-,-,+,-;
 -,-,+,-,-).                                           \tag{4.2}
\]

This improves the old global-sign record (0.70618\ldots), but remains
positive.  It is random reconnaissance, not an exhaustive no-go.

We also tested (L\in\{n+1,2n,3n\}), beta parameters growing on the
(n/3,2n/3,n) scales, and nine row/feature phase patterns for
(3\le n\le8): 46,656 exact determinant constructions.  No negative
numerical primitive energy appeared.  The best new proportional-redundancy
record is

\[
 (n,g,h,C,L;(b_1,q_1),(b_2,q_2))
 =(5,2,0,3,6;(0,1),(1,1)),                            \tag{4.3}
\]

with feature-(\bmod4) mask,

\[
 f(S)=1589184+3949956S-9557394S^2+6392415S^3
      -1755098S^4+173326S^5,quad E=0.74098336\ldots . \tag{4.4}
\]

This wider grid is finite reconnaissance only; the exact no-go theorem is
the exhaustive boundary in Section 3.

## 5. Next deformation

The next candidate should be an **all-order nonseparable phase law**, not
independently optimized finite masks:

\[
 \epsilon^{(n)}_{rm}\approx
 \operatorname {sgn}\Phi\!\left({r-g\over n},{m\over n}\right), \tag{5.1}
\]

with (L-n\asymp n) and beta ratios proportional to (n), so its zero
interfaces track both saddle variables of Note 2000.  A viable family must
simultaneously prove (i) negative limiting primitive energy after exact
denominator and content accounting, (ii) nonvanishing on an infinite
subsequence, and (iii) a mask-compatible all-order prime/content theorem.
None is proved here.  The result is a strict finite no-go plus a sharper
next deformation, not a proof that (e+\pi) is irrational.

Run

```text
python tools/check-note2043-signed-catalan-phase-masks.py
python tools/scan-note2043-signed-catalan-energy.py --min-n 3 --max-n 8
```
