# The completed Bernstein Ferrers block is a rational basis change, and its p-adic gain is primitive-neutral

Notes 2308--2309 establish correct local valuation and nonvanishing
identities.  Their interpretation as a possible new common-content surplus
must be corrected: the completed Bernstein packet is exactly a row-basis
change of a scalar Hankel determinant.

## 1. Exact basis transformation

For every `N>=1` and `0<=ell<N`,
\[
 B_{N,\ell}(z)
 ={N\over N-\ell}(1-z)B_{N-1,\ell}(z).               \tag{1}
\]
The polynomials `B_{N-1,ell}` form a basis of polynomials of degree at most
`N-1`.  Let `T_N` be their coefficient matrix after including the factors
in (1).  Its determinant is
\[
 \boxed{
 \det T_N={N^N\over N!}
 \prod_{\ell=0}^{N-1}{N-1\choose\ell}=:C_N.}          \tag{2}
\]

Define the scalar Hankel matrix
\[
 H_N=\left(\int z^{i+j}(1-z)d\mu(z)\right)_{0\le i,j<N}. \tag{3}
\]
The target-bearing Bernstein matrix of Note 2309 satisfies the exact matrix
identity
\[
 \boxed{G_N=T_NH_N,\qquad\det G_N=C_N\det H_N.}       \tag{4}
\]
Equation (5) of Note 2309 is precisely Andreief applied to (3), multiplied
by (2).

## 2. Primitive affine forms are identical

Both determinants are affine in `c=log2 log3`.  Write
\[
 \det H_N=A_Nc+B_N.
\]
Then (4) gives
\[
 \det G_N=C_NA_Nc+C_NB_N.                             \tag{5}
\]
Clearing the joint denominator and dividing the complete gcd of the two
integer coefficients removes the common rational factor `C_N`.  Therefore
\[
 \boxed{
 \operatorname{prim}(\det G_N)
 =\operatorname{prim}(\det H_N)}                      \tag{6}
\]
up to a global sign.

In particular, the exact valuation
\[
 v_p(\det G_p)=-(p+1)
\]
from Note 2309 contains the valuation of the basis determinant `C_p`.
That part is common content, not a net gain against the Archimedean size.

## 3. Consequence for CSCT

Prime-dependent labels are useful only if their contraction is not an
invertible rational basis change on the final square packet.  A genuine
cross-sheet content theorem must retain either

* redundant columns followed by a noninvertible quotient,
* several incompatible prime-level label systems in one determinant, or
* a border/core coupling whose labelled minors cannot be factored through
  one scalar moment basis.

The Bernstein Ferrers triangle remains a valid local model for digit
reduction, but the natural square completion of Notes 2308--2309 does not
advance the primitive irrationality inequality.  This correction prevents
the same basis-content gain from being counted twice.

Checker: `tools/check-note2310-bernstein-basis-repayment.py`.
