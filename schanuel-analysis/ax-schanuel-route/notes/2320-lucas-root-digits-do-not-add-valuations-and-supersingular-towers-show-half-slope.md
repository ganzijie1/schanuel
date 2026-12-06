# Lucas root digits do not add valuations, and supersingular towers show half-slope

Note 2319 determines divisibility modulo `p`, but the naive valuation lift is
false.  If `z_p(n)` counts the base-`p` digits of `n` belonging to `Z_B(p)`,
neither equality nor the lower bound
\[
 v_p(Q_n(B))\ge z_p(n)                                \tag{1}
\]
holds in general.  Exact counterexamples are
\[
\begin{array}{c|c|c|c}
(B,p,n)&\text{base-}p\text{ digits}&z_p(n)&v_p(Q_n(B))\\\hline
(2,3,4)&11&2&1\\
(2,7,24)&33&2&1\\
(2,11,60)&55&2&1\\
(2,23,264)&11,11&2&1\\
(3,23,264)&11,11&2&1.
\end{array}                                           \tag{2}
\]
Thus Lucas factorization cannot be iterated independently through digits;
the Frobenius layers interact.

There is, however, a coherent replacement on the repeated middle-digit
tower
\[
 n_s={p^s-1\over2}.                                   \tag{3}
\]
For the supersingular `j=1728` specialization `B=2`, exact computations give
\[
 v_p(Q_{n_s}(2))=\left\lceil{s\over2}\right\rceil     \tag{4}
\]
for `p=3`, `s<=5`; `p=7`, `s<=4`; and `p=11`, `s<=3`.
The simultaneous supersingular specialization `(B,p)=(3,23)` agrees through
`s=2`.

The half-slope in (4) is the expected signature of a supersingular elliptic
Frobenius crystal: its Newton slopes are `1/2,1/2`.  This is evidence for a
Dwork-crystal valuation bound, not yet a proof of one.  It also works in the
wrong direction for the desired Catalan content: repeated root digits produce
only half as much valuation as digitwise multiplication predicts.

The arithmetic task can now be stated sharply.  Prove a uniform upper bound
on `v_p(Q_n(B))` in terms of the Frobenius slopes and the number of base-`p`
digits, then sum the simultaneous bounds for `B=2,3`.  Such a theorem would
upgrade Note 2318 from a 160-level audit to an all-order exclusion of the
Ferrers--Gram zero producer.

Checker: `tools/check-note2320-supersingular-half-slope.py`.

