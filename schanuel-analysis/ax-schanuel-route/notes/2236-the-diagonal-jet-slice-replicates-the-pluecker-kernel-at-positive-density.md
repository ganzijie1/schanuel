# Note 2236. The diagonal jet slice replicates the Pluecker kernel at positive density

**Status correction.**  The identities and the positive density for each
fixed weight system are correct.  The density is not uniform in the
separated-weight parameter \(T\): the condition \(h=\lambda\) loses a
power of the source/jet weight ratio.  It therefore cannot supply the
final amplified ledger.  Note 2240 replaces this slice by the full-jet
coordinate-multiplication identity \(B_{H,i}=M_iB_H\), with no such loss.

## 1. Exact center separation in the reference entry

For the matrix (11.2) of arXiv:2611.39117, write a row as
\((c,\lambda,\beta)\) and a column as \((h,\gamma)\). All dependence on
the center is the monomial \(b_c^h\):

\[
 A_{(c,\lambda,\beta),(h,\gamma)}
 =b_c^h C_{(\lambda,\beta),(h,\gamma)},             \tag{1.1}
\]

where \(C\) is independent of \(c\).

There is an especially clean diagonal slice. Set

\[
 h=\lambda,qquad\gamma=\beta.                     \tag{1.2}
\]

To obtain \(u^\beta\) from
\(\prod_i(u_i+\text{local log form})^{\beta_i}\), one must choose every
\(u_i\)-term. The remaining \(t^\lambda\)-coefficient of
\(\prod_j(1+t_j)^{\lambda_j}\) is one. Hence

\[
 A_{(c,\lambda,\beta),(\lambda,\beta)}=b_c^\lambda. \tag{1.3}
\]

For the adjacent frequency column \((\lambda+e_i,\beta)\),

\[
 A_{(c,\lambda,\beta),(\lambda+e_i,\beta)}
 =(\lambda_i+1)b_c^{\lambda+e_i}.                  \tag{1.4}
\]

The extra scalar is independent of the center.

## 2. The same Pluecker ratio on every diagonal jet row

Take an oriented fixed-step edge \((c_0,c_1)\) from Note 2231, so that
\(\sigma(b_{c_1,i})/\sigma(b_{c_0,i})=x_i=a_i^{-|A|}\). Form the two
diagonal products from the two rows and the two columns in (1.3)--(1.4):

\[
 U_i=A_{c_0,(\lambda,\beta)}
     A_{c_1,(\lambda+e_i,\beta)},\qquad
 V_i=A_{c_0,(\lambda+e_i,\beta)}
     A_{c_1,(\lambda,\beta)}.                      \tag{2.1}
\]

The common factor \(\lambda_i+1\) cancels, and therefore

\[
 \boxed{\frac{U_i-V_i}{V_i}=x_i-1.}                \tag{2.2}
\]

Thus the homogeneous logarithm and relation circuits of Notes 2232--2235
can be installed for every admissible pair \((\lambda,\beta)\), not only
for the zero jet.

## 3. Positive-density packing

Fix a small constant \(\varepsilon>0\) after all weights have been
chosen. Restrict to jet indices in the shrunken weighted simplex whose
total row weight is at most \(\varepsilon H\). Equations (1.2)--(1.4)
then lie in the column simplex for all sufficiently small fixed
\(\varepsilon\), with one unit of frequency slack. Weighted lattice-point
asymptotics give a positive proportion

\[
 c(\varepsilon)H^{n+m}+O(H^{n+m-1})                \tag{3.1}
\]

of all local jet types.

Choose a disjoint matching from the fixed-step center chains; (2.1) of
Note 2231 leaves a positive proportion of the \(K\) centers. Choose one
parity class of the \(\lambda\)-lattice so that adjacent frequency pairs
do not overlap. These two bounded losses leave

\[
 c_*M_H+o(M_H),\qquad c_*>0,                        \tag{3.2}
\]

disjoint diagonal Pluecker packets.

The exact value of \(c_*\) depends on the declared weights and on the
matching convention. Its positivity is enough for the exponent; SPCG
still requires its explicit value for the final constant ledger.

## 4. Consequence for the occupancy gate

The relation coordinate is no longer a finite border whose contribution
vanishes as \(H\to\infty\). Each packet has fixed circuit size after
\(\mathbf N\) is chosen, and (3.2) supplies linearly many disjoint copies.
At every embedding the adapted tuple direction may differ, but the same
diagonal identities hold after the embedding-dependent matching.

For a fixed weight system this closes the qualitative density model of
PVOC/SPCG, but not its uniform parameter ledger. The remaining
tasks are:

1. give one square compound/circuit completion containing all disjoint
   packets and a nonzero reference complement;
2. compute its exact determinant-line/Smith content;
3. compare the explicit density-weighted relation gain with the reference
   collision and arithmetic costs.

## 5. Verification

Run `python tools/check-note2236-diagonal-jet-pluecker.py`.
