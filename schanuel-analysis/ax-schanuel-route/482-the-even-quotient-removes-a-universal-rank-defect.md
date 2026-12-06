# The even quotient removes a universal rank defect

## Status

`THEOREM` for the Hasse-evaluation criterion and the full-torsion rank
defect.  `REDUCTION` of the primitive-component rank problem to an integral
spanning statement on `P^1`.  `TARGET` for that spanning statement.

## 1. Evaluation on an elliptic curve

Let `R` be a DVR, let `E/R` be a smooth elliptic curve, let `L` have relative
degree `n`, and let

\[
 D=\sum_s m_s[P_s]
\]

be a relative effective Cartier divisor of degree `n`, with distinct support
on the special fibre.  Define jets intrinsically by the principal-parts
quotient

\[
 \mathcal O_D=\bigoplus_s R[[t_s]]/(t_s^{m_s}).                    \tag{1.1}
\]

These are Hasse/divided jets; no factorial is present even when `m_s` is at
least the residue characteristic.  The exact sequence

\[
 0\longrightarrow L(-D)\longrightarrow L\longrightarrow L|_D
 \longrightarrow0                                                   \tag{1.2}
\]

shows that the equal-rank evaluation map

\[
 \operatorname{ev}_D:H^0(E,L)\longrightarrow H^0(D,L|_D)          \tag{1.3}
\]

has nonzero determinant on the special fibre if and only if

\[
 L_k(-D_k)\not\simeq\mathcal O_{E_k}.                              \tag{1.4}
\]

Indeed, a degree-zero line bundle on an elliptic curve has a section exactly
when it is trivial.  In Picard group coordinates, if `L` corresponds to
`lambda`, condition (1.4) is

\[
 \lambda\neq\sum_s m_sP_s.                                        \tag{1.5}
\]

This is an exact good-prime Fitting criterion, not merely a complex
nonvanishing test.

## 2. A universal rank-defect counterexample

Let `D_Q` be the sum of all points of exact order `Q>2`.  Inversion pairs all
these points without fixed points, hence

\[
 \sum_{\operatorname{ord}(P)=Q}P=O,
 \qquad
 \mathcal O(D_Q)\simeq\mathcal O(J_2(Q)[O]).                       \tag{2.1}
\]

Therefore the apparently natural choice

\[
 L=\mathcal O(J_2(Q)[O])                                           \tag{2.2}
\]

makes `L(-D_Q)` trivial.  The full symmetric evaluation determinant is zero
for every `Q`, with a one-dimensional kernel and cokernel.  Thus a complete
primitive packet on `E` cannot be justified by distinctness of torsion
points or by the ordinary Frobenius product alone.  It must be twisted, have
a node altered, or pass to the even quotient.

## 3. The even quotient has no rank obstruction

Let

\[
 \pi:E\longrightarrow E/\{\pm1\}\simeq\mathbf P^1.                \tag{3.1}
\]

For residue characteristic not dividing `2Q`, the primitive `+-` orbits give

\[
 N=J_2(Q)/2                                                        \tag{3.2}
\]

distinct points on `P^1`.  More generally, for every confluent divisor
`Dbar` of degree `N`, the sequence

\[
 0\to\mathcal O_{\mathbf P^1}(-1)
 \to\mathcal O_{\mathbf P^1}(N-1)
 \to\mathcal O_{\mathbf P^1}(N-1)|_{\bar D}\to0                  \tag{3.3}
\]

and `H^0(O(-1))=H^1(O(-1))=0` prove that Hasse evaluation is an isomorphism.
For simple nodes its determinant is the usual nonzero Vandermonde product.

This does **not** make the step-six family the complete space in (3.3).
An even coefficient of weight `k` has pole degree `k/2` in the quotient
coordinate.  After a common twist, the relevant degrees are

\[
 K/2,K/2+3,\ldots,K/2+3(N-1),                                     \tag{3.4}
\]

not `0,1,...,N-1`.  Thus the family is a sparse subspace of a larger
`H^0(P^1,O(d))`; (3.3) only supplies the canonical coordinate-algebra
benchmark.  The spectral rank gate is reduced to the following precise
integral statement.

### TARGET 3.1 (integral step-six completeness)

On each primitive parity sheet, prove that the residues of the normalized
even Eisenstein--Kronecker functions of weights

\[
 K,K+6,\ldots,K+6(N-1)                                             \tag{3.5}
\]

form an integral basis of the node coordinate algebra

\[
 H^0(\bar D,\mathcal O_{\bar D}),                                  \tag{3.6}
\]

away from primes dividing `2Q` and the fixed discriminant.  Equivalently,
reduce the sparse functions modulo the primitive-node polynomial and require
their coefficient matrix in `1,x,...,x^(N-1)` to have unit determinant.  If
this holds, (3.3) identifies the resulting evaluation determinant with a
unit transition determinant times the ordinary Vandermonde.  The elliptic
Schur factor of Note 481 is exactly this transition determinant.  Knowing
only that there are `N` functions does not prove completeness.

## 4. Kummer and bad-prime ledger

For weights `k_i=k_0+6i` and a good prime `p>3`, the period in the index is

\[
 t_p=\frac{p-1}{\gcd(6,p-1)}.                                      \tag{4.1}
\]

Passing to binomial/Hasse finite differences inside each residue class is
unimodular.  It introduces no `r!` Smith factor.  The class sizes `L_c`
therefore retain the local pair count

\[
 E_p=\sum_c {L_c\choose2}=\frac{n^2}{2t_p}+O(n).                   \tag{4.2}
\]

The existing prime-progressions calculation gives coefficient `2` per
sheet and `4` for the two sheets.  This conclusion requires Hasse jets;
ordinary derivatives would force factorial denominators and deleting all
primes below the jet order could remove a positive proportion of the leading
coefficient.

For `Q^2` comparable with `n`, the primes dividing `2Q` and the fixed bad
discriminant contribute at most

\[
 O\!\left(n^2\log\log(3Q)+n\log^2Q\right)
   =o(n^2\log n).                                                   \tag{4.3}
\]

They may be discarded without changing coefficient four.  At good primes,
however, a Frobenius/theta product which merely certifies that (1.3) is a
unit supplies no extra finite divisor: its theta collisions, Fourier Smith
indices, and evaluation cokernel are different descriptions of the same
Fitting length and cannot be counted twice.

## 5. Consequence for the combined strategy

The multilevel-theta reservoir should now be built on the two even primitive
quotients, with Hasse principal-parts lattices.  Interpolation determinants
remain useful for complex contraction and for testing Target 3.1, but the
complete elliptic torsion packet is excluded by (2.1).  Even after Target 3.1
is proved, the reservoir still needs a nonseparable map to the selected
logarithmic residual; otherwise it remains Ax-neutral but arithmetically
external.
