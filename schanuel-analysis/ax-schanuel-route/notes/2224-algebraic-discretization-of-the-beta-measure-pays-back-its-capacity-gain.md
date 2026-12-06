# Note 2224. Algebraic discretization of the beta measure pays back its capacity gain

## 1. The tempting replacement

To avoid the transcendental moment \(A_n\log2+B_n\), one may replace the
continuous beta measure by a finite algebraic measure

\[
 \mu_M=\sum_{s=1}^Mw_s\delta_{x_s},qquad
 \nu_k=\sum_sw_sx_s^k,                              \tag{1.1}
\]

with algebraic \(x_s,w_s\).  If \(M\ge m\), Andreief's finite-sum
identity gives

\[
 \det(\nu_{n+i+j})_{0\le i,j<m}
 =\sum_{|I|=m}\left(\prod_{s\in I}w_sx_s^n\right)
   \prod_{s<t\in I}(x_t-x_s)^2.                     \tag{1.2}
\]

At one embedding, placing all nodes in \([0,\rho]\) reproduces the same
Vandermonde-capacity decay as the continuous beta determinant.

## 2. Product-formula repayment

If (1.2) is a nonzero algebraic number \(H_m\), then

\[
 \sum_v n_v\log|H_m|_v=0.                           \tag{2.1}
\]

Therefore a strict negative \(-c m^2\) contribution at the chosen real
embedding must be repaid by finite-place denominators or by other
Archimedean conjugates.  This is not an artifact of a coarse clearing;
it is the exact product formula for the isolated algebraic block.

For rational nodes \(x_s=a_s/q_s\), the repayment is visible already in
the Vandermonde:

\[
 x_t-x_s=\frac{a_tq_s-a_sq_t}{q_sq_t}.              \tag{2.2}

Every pairwise real contraction carries the corresponding denominator at
finite places.  With a common grid denominator \(Q\), the squared
Vandermonde clearing has size \(Q^{2m(m-1)}\), hence logarithmic cost
\(2m(m-1)\log Q\).  Since \(m\) distinct grid nodes require
\(Q\ge m-1\), this is larger than a constant-capacity \(cm^2\) gain.

Allowing varying rational denominators or algebraic nodes only moves the
same compensation into their Weil heights and conjugates.  Equation
(2.1) remains exact.

## 3. Consequence

An algebraic discrete beta block can be useful as part of a coupled
determinant, but it cannot by itself provide a strict all-place negative
margin.  Thus neither of the following works:

1. isolate the continuous beta block -- it is not algebraic (Note 2223);
2. isolate an algebraic discretization -- its capacity gain is repaid by
   its own height and finite places.

APCI must therefore exploit a cancellation or divisor supplied by the
assumed logarithmic relation, or improve the analytic upper bound of an
already algebraic interpolation determinant without adjoining a separate
period/determinant line.

## 4. The Ax--Schanuel specialization gap

This audit isolates the conceptual missing theorem.  Ax--Schanuel
controls a positive-dimensional analytic germ in the graph of the
exponential map.  A hypothetical relation

\[
 P(a)=0,qquad e^{a_i}\in\overline{\mathbf Q}        \tag{4.1}
\]

gives only one zero-dimensional point.  Producing a germ through that
point on which the same relation remains horizontal is precisely the
arithmetic specialization/lifting step that Notes 2215 and 2221 failed
to establish.

The active target is now:

> **Arithmetic germ lifting (AGL).** From (4.1), construct either a
> positive-dimensional algebraic/analytic incidence to which
> Ax--Schanuel applies, or an algebraic determinant whose coupled analytic
> estimate forces such an incidence, without isolating a nonalgebraic
> period block and without an all-place capacity repayment.

AGL is not supplied by Ax--Schanuel itself; proving it for algebraic
exponential points would already give the algebraic-logarithm case of
Schanuel.

## 5. Verification

Run

```text
python tools/check-note2224-discrete-beta-repayment.py
```

The checker verifies the finite Andreief identity on rational grids and
compares exact Vandermonde clearing with the real capacity scale.

