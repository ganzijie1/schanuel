# The extended-flattening four-corner packet leaves exactly the cusp Tate square

The abstract deck square of Note 2330 is already present in the extended
five-sheet dilogarithm.

## 1. One flattened sheet

For a regular argument `z`, write
\[
 \Phi_z(p,q)=\operatorname {Li}_2(z)
 +{1\over2}(\log z+pT)(\log(1-z)+qT),                \tag{1}
\]
where `p,q` label two integral branch directions and `T` is their period.
The mixed four-corner difference is independent of `z`:
\[
 \boxed{
 \Phi_z(1,1)-\Phi_z(1,0)-\Phi_z(0,1)+\Phi_z(0,0)
 ={T^2\over2}.}                                      \tag{2}
\]
All dilogarithms, logarithms, and branch-linear terms cancel.

## 2. The five-sheet weights isolate the cusp

The complete weights are
\[
 (2,1,-1,2,-2),                                      \tag{3}
\]
whose sum is `2`.  The four non-cusp weights sum to zero:
\[
 1-1+2-2=0.                                          \tag{4}
\]
Consequently their contributions to (2) cancel, while the cusp contributes
\[
 2\cdot{T^2\over2}=T^2.                              \tag{5}
\]
Thus the weighted packet satisfies
\[
 \boxed{\Delta_p\Delta_q\sum_z w_z\Phi_z(p,q)=T^2.} \tag{6}
\]

At `z=1`, the individual logarithm `log(1-z)` diverges.  Equation (6) is
interpreted by taking `z -> 1` only after forming the alternating four-corner
difference.  The divergent and linear terms cancel before the limit, and
the regularized value is exactly (5).  The cusp is therefore not an
arbitrary appended scalar: it is the unique carrier of the Tate square.

## 3. Combined modular/deck architecture

Notes 2323 and 2331 now fit together without a hybrid diagonal splice:

* on primes `p=7,11 mod 24`, the two non-cusp Legendre orbit blocks have
  the target-weight Hasse cancellation;
* in the mixed flattening square, all non-cusp Tate contributions cancel
  identically;
* the regularized cusp border retains the nonzero value `T^2`.

This is the exact qualitative pattern required by the isolated
Ax--Schanuel contradiction: arithmetic reduction kills the orbit interior,
while the deck Bockstein leaves a nonzero Tate class.

The remaining quantitative problem is to realize (6) inside a growing
integer Hermite determinant with enough primitive `p`-content.  Unlike the
old hybrid matrix, the target boundary and rational interior now arise from
one extended-flattening complex.

Checker: `tools/check-note2331-flattening-four-corner-packet.py`.

