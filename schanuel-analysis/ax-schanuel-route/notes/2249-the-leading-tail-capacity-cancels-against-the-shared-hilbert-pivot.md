# Note 2249. The leading tail capacity cancels against the shared Hilbert pivot

## 1. Absolute smallness is not relative gain

Note 2248 proves an \(R_*^{m^2}\) upper bound for the relation--Hankel
determinant.  RBHV, however, replaces a shared Kummer--Hilbert pivot.
The corresponding pivot already carries the same endpoint capacity.

For one Kummer parameter \(0<\rho<1\), compare

\[
 a_N=\int_0^\rho s^N\,ds=\frac{\rho^{N+1}}{N+1},
 \qquad
 t_N=\int_0^\rho\frac{s^N}{1-s}\,ds.              \tag{1.1}
\]

Let

\[
 A_{m,N}=\det(a_{N+i+j})_{i,j<m},\qquad
 T_{m,N}=\det(t_{N+i+j})_{i,j<m}.                  \tag{1.2}
\]

Andreief gives the same Vandermonde-square integral, with weights \(1\)
and \((1-s)^{-1}\), respectively.  Since

\[
 1\le\frac1{1-s}\le\frac1{1-\rho}\quad(0\le s\le\rho),
\]

we obtain the exact comparison

\[
 \boxed{A_{m,N}\le T_{m,N}\le(1-\rho)^{-m}A_{m,N}.}              \tag{1.3}
\]

Therefore

\[
 \log T_{m,N}-\log A_{m,N}=O(m),                  \tag{1.4}
\]

not \(-c m^2\).  The common endpoint factor
\(\rho^{m(N+m)}\) cancels in the pivot ratio.

## 2. Product tails have the same obstruction

For a Taylor monomial \(\alpha\), the product-tail measure of Note 2247
is a bounded positive reweighting of the product-uniform measure on
\(\prod_i[0,\rho_i]^{\alpha_i}\).  Its Radon--Nikodym factor lies between

\[
 1\quad\hbox{and}\quad
 C_\alpha=\prod_i(1-\rho_i)^{-\alpha_i}.           \tag{2.1}
\]

After pushforward by \(U_\alpha\), every positive generalized Hankel
minor has the same square-order endpoint capacity as the corresponding
product-Hilbert pivot, with relative factor at most \(C_\alpha^m\).
Thus choosing a unique dominant Newton endpoint, as in Note 2247, is
useful for an absolute upper bound but destroys the only possible source
of a relative quadratic improvement.

## 3. Consequence for the generic first-order relation

If the first nonzero Taylor order of \(P\) at \(L\) is \(r=1\), then

\[
 P(L-t)=-\nabla P(L)\cdot t+O(t^2).                \tag{3.1}
\]

With a unique largest endpoint, one linear tail dominates.  Its
\(m^2\)-capacity is exactly the capacity of the shared one-tail Hilbert
pivot, so the relative relation branch has only \(O(m)\) gain.  Packing
\(M_H/m\) such blocks gives only \(O(M_H)\), again one factor of \(H\)
too small.

Higher first Taylor order \(r>1\) can lower the endpoint from a one-tail
scale to an \(r\)-fold product scale, but a proof of algebraic
independence must handle the generic smooth case \(r=1\).

## 4. The corrected remaining target

A valid quadratic relation branch must make the **top endpoint layer
cancel relative to the pivot reservoir**.  A strict fixed endpoint drop
is sufficient but, as Note 2250 shows, not necessary: a zero at the top
endpoint whose order grows linearly with the packet width also changes
the equilibrium measure at square order.  Concretely, one needs a
multilevel construction in which

1. several tail components are deliberately assigned the same endpoint;
2. the alleged relation and shifted-Ferrers/osculating rows annihilate
   their leading endpoint densities (not merely the constant term
   \(P(L)\));
3. either the first surviving endpoint is \(R_2<R_1\), or an endpoint
   factor \((R_1-u)^{cm}\) is created, producing a genuine relative
   \(\exp(-c' m^2)\) factor;
4. the equal-endpoint theta lift and its Smith content are integral and
   uniform at every embedding.

Call this **endpoint-layer cancellation (ELC)**.  It is the precise place
where a multilevel theta lift “over multiplicity” could contribute: its
job is not additional rank, but annihilation of successive endpoint
jets before the Hankel capacity is measured.

This is a genuine narrowing of PKHA.  Ordinary moving-cutoff Hankel
amplification, even with the signed Andreief bound, does not close the
low-occupancy branch in the smooth case.

## 5. Verification

Run `python tools/check-note2249-tail-pivot-cancellation.py`.
