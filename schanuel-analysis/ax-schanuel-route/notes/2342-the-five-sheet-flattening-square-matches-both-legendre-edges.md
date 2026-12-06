# The five-sheet flattening square matches both Legendre edges

Note 2341 identified the two Legendre monodromy edges abstractly.  The
five-sheet identity already contains their exact scalar comparison map.

Put
\[
 a=\log2=2\eta_3,\qquad b=\log3=2\eta_2.             \tag{1}
\]
For the four non-cusp sheets, the real flattening log pairs and weights are
\[
\begin{array}{c|c|c|c}
z&w_z&\log z&\log(1-z)\\ \hline
1/3&1&-b&a-b\\
2/3&-1&a-b&-b\\
-1/2&2&-a&b-a\\
1/2&-2&-a&-a.
\end{array}                                        \tag{2}
\]
Their total Rogers correction is exactly
\[
 C(a,b)={1\over2}\sum_z w_z\log z\log(1-z)=-ab.    \tag{3}
\]

## 1. Both edge maps are already present

Let `tau_a` and `tau_b` shift `a` and `b` by `T=2 pi i`.  Then
\[
 (\tau_a-1)C=-Tb=-2T\eta_2,
 \qquad
 (\tau_b-1)C=-Ta=-2T\eta_3.                         \tag{4}
\]
After the common normalization by `T`, these are precisely the two
off-diagonal Legendre entries in Note 2341.  The apparent exchange of the
indices is forced by the product rule: shifting one logarithm leaves the
other logarithm as the edge coefficient.

The mixed boundary is
\[
 (\tau_a-1)(\tau_b-1)C=-T^2.                        \tag{5}
\]
The cusp sheet of weight `2` contributes `+T^2`, as computed in Note 2331,
so the full five-sheet flattened packet closes:
\[
 -T^2+T^2=0.                                        \tag{6}
\]

## 2. The comparison square is now fixed on coefficients

The coefficient-level map between the two cubical complexes is
\[
\begin{array}{c|c}
\text{Legendre coefficient}&\text{flattening deck coefficient}/T^j\\ \hline
-2\eta_2&-2\eta_2\\
-2\eta_3&-2\eta_3\\
4\eta_3\eta_2=ab&-ab,
\end{array}                                        \tag{7}
\]
where the minus sign in top degree is the orientation in (3).  Thus neither
edge matching nor the Tate-square sign remains a free choice.

What is still unproved is the **finite Hermite-level lift**: the scalar map
(7) must be lifted from period coefficients to the actual coefficient-row
lattices of the CDT Hadamard germs and the five flattened dilogarithm germs.
The lift must commute with truncation and with the two alternating edge
maps.  This is now a sharply specified chain-map problem, rather than an
unspecified search for an auxiliary determinant.

The next calculation should build its first truncated matrices and compute
their Smith/Fitting data over `Z[1/6]`, keeping the even Legendre `2^n` cost
visible.

Checker: `tools/check-note2342-five-sheet-edge-compatibility.py`.
