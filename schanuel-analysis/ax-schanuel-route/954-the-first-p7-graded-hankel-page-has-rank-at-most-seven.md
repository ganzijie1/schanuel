# The first p=7 graded Hankel page has rank at most seven

Status: THEOREM and correction to any all-rank unit expectation in Note 953.

On one Teichmuller component write

    x=omega(1+7t),  t in Z_7.

Since omega^6=1,

    ((x^6-1)/7) mod 7 = 6t mod 7.

Thus the first divided coordinate q(x)=(x^6-1)/7 has only seven values
modulo 7. The associated-graded moments have the form

    b_h mod 7 = sum_(a in F_7) w_a a^h

for suitable component weights. Hence every Hankel matrix (b_(i+j)) factors
through the seven-column Vandermonde matrix on F_7 and has rank at most 7.
In particular,

    det(b_(i+j)) = 0 mod 7  for n>7.                 (1.1)

The finite rank cap is checked in
`tools/check_p7_graded_hankel_rank_cap.py`.

Equation (1.1) does not remove the forced divisor 7^(n(n-1)) of Note 953;
it says that the quotient has further Bockstein order. But it prevents using
one first-page component as a unimodular all-rank theta block. An all-level
primitive construction must retain higher Mahler coordinates, combine enough
Teichmuller/torsion components, or work with the complete Bockstein filtered
module instead of its first associated-graded determinant.

The chain-map target should therefore preserve the forced Newton diagonal
0,1,...,n-1 as a filtration, without requiring the residual first-page
Hankel determinant to be a unit.
