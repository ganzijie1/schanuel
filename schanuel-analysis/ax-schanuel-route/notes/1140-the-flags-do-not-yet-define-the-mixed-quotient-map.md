# The flags do not yet define the mixed quotient map

## 1. Correction to Note 1139

Put

\[
 K_s=\ker T_B(D),\qquad P_s=\bigoplus_{v=0}^s\ker T_B(D)|_v.
\]

The two sets `L_s,R_s` in Note 1139, their local unimodular pairing, and
the identity

\[
 |L_s\times R_s|=\dim(K_s/P_s)=s^2(s+1)^2
\]

do **not** by themselves construct a map

\[
 L_s\otimes R_s\longrightarrow K_s/P_s.                \tag{1}
\]

In particular, Note 1139 has not proved that the `N_s^2` flag pairs give
independent or spanning mixed classes.  Its statements about a
cell-to-generator identification must be read as a candidate labelling,
not as a theorem.

## 2. An actual finite map for `s=1,2`

There is nevertheless a canonical exact-elimination map at every fixed
finite page.  Order source columns first by slope `u-a-v` and then by the
existing `(u;a,r,v)` order.
For any rational matrix, use its reduced row echelon form and choose the
kernel basis whose leading free columns occur in increasing order.  Let

* `p_1,...,p_D` be the concatenated ordered bases of the single-`v`
  kernels;
* `k_1,...,k_F` be the ordered basis of the complete kernel;
* `c_1,...,c_M` be those `k_i` selected as pivot columns when the columns
  of `[p_1 ... p_D | k_1 ... k_F]` are reduced from left to right.

Then the classes `[c_j]` are, by construction, a basis of `K_s/P_s`.
Ordering the flag board lexicographically gives the honest finite map

\[
 \boxed{\Phi_s(\ell_j,\rho_j)=[c_j].}                  \tag{2}
\]

This map is not claimed to be the map naturally induced by the
Stirling--binomial connection of Note 1139.  It is a rigorous finite
witness that every labelled cell can be assigned an actual representative.

Exact computation gives

\[
 \operatorname{rank}_{\mathbb Q}\Phi_1=4,
 \qquad
\operatorname{rank}_{\mathbb Q}\Phi_2=36.             \tag{3}
\]

The resulting maximal-slope signatures are

\[
 \Phi_1:\quad 1,2,1\quad(\lambda=0,1,2),
\]

and

\[
 \Phi_2:\quad 8,8,7,6,4,2,1
 \quad(\lambda=2,3,4,5,6,7,8).                         \tag{4}
\]

Thus the actual representatives recover the filtered quotient signatures
of Note 1138, not merely the unfiltered ranks.

Moreover `[P_s\ C_s]` has rank `dim(P_s)+M_s`, while `T_B(D)C_s=0`.
Thus the displayed representatives are simultaneously independent modulo
the pure kernels and spanning in the mixed quotient.  For `s=1`, the
four ordered representatives span the same quotient as the four explicit
hand-written vectors `G_0,...,G_3` of Note 1138.

The checker also prints, for every representative, its maximal slope and
first nonzero wall position.  These are genuine leading signatures of
the representatives in (2), rather than dimension counts.

## 3. The exact missing all-page lemma

What remains is not another dimension calculation.  One must define from
the connection coefficients

\[
\Gamma^{(j)}_{d;(a,r,v)}
 ={v!S(v+j,v)\over(v+j)!}
 \sum_{i=0}^r\binom ri2^{r-i}
 b_a(d-a-r-i-2v-2j)                                   \tag{5}
\]

a recursive lift `C_{\ell,\rho}` for every
`(\ell,\rho)\in L_s\times R_s`, and prove:

1. `T_B(D)C_{\ell,\rho}=0` after all excess corrections;
2. its projected leading flag entry is the cell `(\ell,\rho)` with a
   nonzero diagonal coefficient;
3. all other projected entries are earlier in one fixed Ferrers order;
4. the recursion respects the two radial boundaries, so no correction
   leaves the finite source range.

Equivalently, the projected connection matrix must have a unitriangular
`N_s^2` minor after the local blocks `H_{q,r}` are inverted.  This is the
precise **Stirling--binomial Ferrers lifting lemma** still missing.  Its
proof would identify the computational map (2), up to a triangular basis
change, with a closed formula and establish the true flag-induced map for
all `s`.

## 4. Verification

Run

```text
python tools/check-d2-mixed-board-quotient-map.py 1 2
```

All kernels, quotient ranks, representative relations, and wall
coefficients are computed exactly over `Q`.
