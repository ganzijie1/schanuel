# Higher odd Frobenius levels are subquadratic and cannot improve the one-over-24 constant

Note 2333 leaves open the possibility of discarding every even level and
stacking only the odd powers `p,p^3,p^5,...`.  This does not improve the
leading content energy.

At level `s`, the sign block has optimistic dimension
\[
 b_{(p^s-1)/2}={p^s\over12}+O(1).                   \tag{1}
\]
Under an order cutoff `p^s<=2N`, its total logarithmic contribution is at
most
\[
 C_s(N)\ll\sum_{p\le(2N)^{1/s}}p^s\log p.           \tag{2}
\]
The prime number theorem gives
\[
 C_s(N)=O(N^{1+1/s}).                                \tag{3}
\]
Consequently
\[
 C_3(N)=O(N^{4/3}),\qquad
 C_5(N)=O(N^{6/5}),                                  \tag{4}
\]
and the sum of all odd levels `s>=3` is `o(N^2)`.

Only `s=1` contributes to the quadratic constant, already computed as
\[
 C_1(N)\sim {N^2\over24}.                            \tag{5}
\]
Exact enumeration through `N=300000` confirms that the normalized
higher-odd contribution rapidly tends to zero.

Therefore no stack of extension-field Hasse levels can raise the
`1/24` coefficient.  A useful multilevel construction must instead create
repeated Hermite/Fitting multiplicity **inside the first `F_p` layer**:
several independent jets or residue blocks for the same prime, all coupled
to the flattening four-corner packet of Note 2331.

This closes the direct `p^s` theta-tower proposal and leaves a sharper
target: same-prime osculation without square-basis neutrality.

Scanner: `tools/scan-note2334-odd-level-energy.py`.

