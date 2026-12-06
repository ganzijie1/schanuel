# Note 1879. The Vandermonde place loss is invariant under structured orbit frames

## 1. Scope

Retain Note 1876's nodes for the free-line no-ACE prototype:

\[
 w_a=t^{ri}(1-t)^{rj},\qquad
 a=(i,j)\in S_{r,D},\qquad M=|S_{r,D}|.                       \tag{1.1}
\]

Note 1876 used the consecutive value rows \(1,w,\ldots,w^{M-1}\).  This note
allows arbitrary dilation centres, arbitrary algebraic finite-difference
multiplicities, and arbitrary integral changes of the quotient basis.  The
quartic worst-row place cost remains.  The invariant is not the ordinary
Vandermonde presentation; it is the alternating determinant line of the
whole power-orbit evaluation functor.

## 2. Alternation forces the same divisor

Let \(R\) be a domain and choose any polynomials

\[
 P_1(Z),\ldots,P_M(Z)\in R[Z].                               \tag{2.1}
\]

Form the comparison matrix

\[
 A(P)=(P_s(w_a))_{1\le s\le M,\ a\in S_{r,D}}.              \tag{2.2}
\]

Its determinant is alternating in the labelled nodes.  Therefore

\[
 \boxed{\det A(P)=\Delta(w)\,S_P(w),\qquad
 \Delta(w)=\prod_{a<b}(w_b-w_a),}                            \tag{2.3}
\]

where \(S_P\in R[w_1,\ldots,w_M]^{\mathfrak S_M}\) is symmetric.  This is
an identity over the universal polynomial ring, before the specialization
(1.1).

The relevant packets all lie in this theorem:

1. arbitrary distinct dilation centres \(q_s\ge0\) use
   \(P_s(Z)=Z^{q_s}\); the quotient \(S_P\) is the corresponding Schur
   polynomial;
2. a finite difference of order \(k\) at centre \(q\) uses
   \(P(Z)=Z^q(Z-1)^k\);
3. any integral linear combination of centres merely replaces the
   \(P_s\)'s by other polynomials.

Thus selecting sparse or nonconsecutive centres can add a Schur factor, but
cannot remove one factor \(w_b-w_a\) for any pair of quotient characters.

## 3. The DVR/Smith lower bound

At the place \(t=0\), all entries of \(A(P)\) are integral when the
coefficients of the \(P_s\)'s are regular there.  Let

\[
 0\le e_1\le\cdots\le e_M                                  \tag{3.1}
\]

be its Smith exponents over the DVR \(\mathbf Q[[t]]\).  From (2.3),

\[
 \sum_{ell=1}^Me_\ell
 =\operatorname {ord}_0\det A(P)
 \ge\operatorname {ord}_0\Delta(w)=:\nu_0.                  \tag{3.2}
\]

Hence

\[
 \boxed{e_M\ge\left\lceil{\nu_0\over M}\right\rceil.}     \tag{3.3}
\]

The inverse comparison has a pole of order at least \(e_M\) in some entry,
even after arbitrary integral unimodular row and column operations.  The
same theorem holds at \(t=1\).

In the balanced window \(D=r\), Notes 1872 and 1876 give

\[
 M={r(r+3)\over2},                                           \tag{3.4}
\]

and

\[
 \nu_0=
 {r(3r^5+15r^4-5r^3-55r^2+122r+40)\over120}
 ={r^6\over40}+O(r^5).                                      \tag{3.5}
\]

Consequently every invertible structured orbit frame satisfies

\[
 \boxed{e_M\ge {r^4\over20}+O(r^3).}                        \tag{3.6}
\]

Note 1876's ordinary Lagrange rows had the stronger displayed average
\(r^4/10+O(r^3)\).  Formula (3.6) is the basis-invariant lower bound: it
survives arbitrary centre selection, confluent finite differences, and
integral packet recombination.

If a proposed row has a pole at \(t=0\), clear its denominator first.  The
clearing factor is itself a finite-place loss.  Thus rationally rescaling the
rows can move the valuation from the determinant to the input data, but does
not improve the total adelic ledger.

## 4. Quotient-basis changes cannot help

Let \(C\) be the transition from the normal-form coefficients to any
structured quotient dual frame.  If \(C\in\operatorname {GL}_M(\mathbf
Q[[t]])\), then

\[
 \det(A(P)C)=\det A(P)\det C,\qquad
 \operatorname {ord}_0\det C=0.                              \tag{4.1}
\]

Therefore (3.2)--(3.6) are unchanged.  If \(C\) is not integral unimodular,
its determinant contributes exactly the missing zero or pole to the frame
height.  This covers the natural alternatives.

### Newton and sparse frames

The unnormalised Newton polynomials

\[
 N_a(Z)=\prod_{b<a}(Z-w_b)                                   \tag{4.2}
\]

give a triangular evaluation matrix, but its diagonal product is exactly
\(\Delta(w)\).  Normalising to cardinal polynomials divides by the node
products \(d_a\) of Note 1876.  Newton sparsity diagonalizes the loss; it
does not reduce it.

### Resultant trace and toric residues

For the split finite algebra with eigenvalues \(w_a\), the power-trace Gram
matrix is

\[
 G_{ij}=\sum_aw_a^{i+j},qquad G=\mathcal V^{\mathsf T}\mathcal V,
 \qquad\det G=\Delta(w)^2.                                  \tag{4.3}
\]

Thus the trace-dual basis pays the discriminant, twice the Vandermonde
divisor.  Toric residues after a zero-dimensional slice use the same inverse
different.  Changing the slice can add ramification but cannot make the
trace pairing unimodular across the collision divisor.

### Chow forms and subresultants

The Chow equation \(F_r\) of Note 1872 cheaply records \(B_r\), but it does
not give the \(M\) linear coordinates of an arbitrary remainder.  Testing
\(G\in(F_r)\) coefficientwise still requires the full normal form.  A
resultant is one nonlinear scalar and detects a common zero, not divisibility;
the complete subresultant/Fitting packet recovers the missing coordinates
and its determinant line contains the same discriminant after the orbit
specialization.  Hence Chow compression does not provide an injective linear
dual frame of smaller rank.

## 5. Exact boundary of the no-go theorem

The theorem applies to every frame obtained from standard-exponential
dilation data through algebraic polynomial functions of the shift operator:

\[
 \ell_s(R)=\sum_a\eta_aP_s(w_a).                             \tag{5.1}
\]

This includes arbitrary centres and arbitrary confluent algebraic finite
differences, not only consecutive samples.  It also survives every integral
unimodular change of the quotient basis.

It does not say that every abstract dual frame on \(Q_{r,D}\) is expensive.
Normal-form coefficient extraction is already a unit frame.  The theorem
says that the comparison from standard-exp orbit small values to any such
cheap frame has the invariant lower bound (3.6).  A genuinely new route must
therefore use information not expressible as polynomial shift-orbit
functionals, or obtain an independent selected-place gain exceeding the
quartic cost.

At the actual no-ACE anchor, the entries still lie in
\(\overline{\mathbf Q}(t)\).  The bound concerns the function-field places
\(t=0,1\); an additional algebraization theorem is still required before
they become the number-field conjugates and finite places of Note 1866.

## 6. Verdict

No Newton, sparse-centre, resultant-trace, toric-residue, or integral
quotient-basis reorganisation inside the polynomial shift-orbit category can
lower the balanced worst-row place cost below

\[
                         \Omega(r^4).                         \tag{6.1}
\]

The obstruction is basis invariant: alternation supplies \(\Delta\), and
Smith theory turns its sixth-degree determinant valuation into a fourth-
degree inverse valuation.  Escaping it requires a non-orbit arithmetic
functional or a new surplus, not a better ordering of the same \(M\) rows.

Run

```text
python tools/check-note1879-structured-frame-lower-bound.py
```

The checker verifies generalized-centre and finite-difference divisibility,
Newton and trace discriminants, the exact balanced formulas for many \(r\),
and the Smith averaging bound.  It does not prove the missing algebraization,
ACE, or Schanuel's conjecture.
