# Only a square complete system removes the arithmetic gate

## 1. The decisive distinction

There are two different statements hidden in the phrase “a complete system
of small forms.”

* A codimension-one packet consists of `N-1` independent forms in `N`
  numbers.  It has no elementary lower bound at one transcendental
  embedding.
* A square packet consists of `N` independent integral forms in `N`
  numbers.  Its coefficient matrix is invertible, and elementary determinant
  discreteness gives a lower bound without any number-field norm.

The classical contrast is accurately summarized by the Siegel/Nesterenko
literature: Siegel uses upper bounds for full systems of forms, whereas
Nesterenko replaces a full system by upper and lower bounds for a sufficiently
dense sequence of individual forms.

This distinction is the correct possible exit after the all-height RGL.

## 2. Why a codimension-one packet is insufficient

Let `alpha` be a real Liouville number and fix `r>=1`.  Put

\[
 \theta=(1,\alpha,\alpha^2,\ldots,\alpha^r).
\]

For a rational approximation `p/q` to `alpha`, define, for `1<=j<=r`,

\[
 L_{j,p,q}(X_0,\ldots,X_r)=q^jX_j-p^jX_0.       \tag{2.1}
\]

The `r` forms are independent: their minor on columns `1,...,r` is

\[
 q^{1+2+\cdots+r}=q^{r(r+1)/2}\ne0.             \tag{2.2}
\]

Their coefficient height is at most `max(q,|p|)^r`, while

\[
 |L_{j,p,q}(\theta)|
 \le j\max(|q\alpha|,|p|)^{j-1}|q\alpha-p|.    \tag{2.3}
\]

The Liouville property makes all these `r` values smaller than any fixed
negative power of their common height along a subsequence.  Thus even an
arbitrarily small independent packet of codimension one has no
specified-embedding lower bound.

This does not contradict Siegel's criterion: it is one row short of a
square full system.

## 3. The elementary square-system lower bound

Let `A=(a_ij)` be an invertible `N x N` integer matrix, let
`H=max(1,max|a_ij|)`, and let `theta in C^N` satisfy
`||theta||_infinity>=1`.  Put `y=A theta`.  Since

\[
 \theta=A^{-1}y=\frac{\operatorname{adj}(A)y}{\det A}
\]

and `|det A|>=1`, while every cofactor is at most
`(N-1)!H^(N-1)`, one obtains

\[
 1\le ||\theta||_\infty
 \le N(N-1)!H^{N-1}||y||_\infty
 =N!H^{N-1}\max_i|L_i(\theta)|.                 \tag{3.1}
\]

Therefore

\[
 \boxed{\max_i|L_i(\theta)|\ge (N!H^{N-1})^{-1}.}       \tag{3.2}
\]

This uses only the integer determinant of the coefficient matrix.  The
values `L_i(theta)` need not be algebraic.  Hence a genuinely square full
system can bypass the fixed-number-field obstruction of Notes 1275--1276.

More invariantly, if the coefficient lattice has covolume `Delta`, (3.1)
can be sharpened using singular values or exterior powers.  For the present
route the crude bound (3.2) is already the correct threshold: simultaneous
smallness must beat roughly

\[
 N\log H+\log(N!).                              \tag{3.3}
\]

## 4. Algebraic-independence use via monomial spaces

Let `xi=(xi_1,...,xi_m)` and let `M_D` be the vector of all monomials of
total degree at most `D`.  Its ambient length is

\[
 N_D=\binom{D+m}{m}.                             \tag{4.1}
\]

If one constructs an invertible integral `N_D x N_D` matrix `A_D` such that
every coordinate of `A_D M_D(xi)` is at most `exp(-S_D)`, with coefficient
height at most `exp(H_D)`, then (3.2) gives a contradiction as soon as

\[
 S_D>(N_D-1)H_D+\log(N_D!).                     \tag{4.2}

No prior algebraic lower bound on a selected value is needed.

In practice an algebraic-dependence assumption may first replace the full
ambient monomial space by a standard-monomial quotient of Hilbert function
`h(D)=O(D^rho)`.  Then the square system must be built on a *known integral
lattice basis* of that quotient, or on an ambient square system whose
determinant is visibly nonzero over `Z`.  A square matrix only after
evaluation in an unknown transcendental quotient is not enough.

## 5. Exact comparison with RGL

The all-height RGL theorem now supplies:

1. square, surjective local restriction blocks on each Ferrers obstruction
   sector;
2. corrected packet lifts with prescribed leading rows;
3. nonzero rational diagonal minors and finite triangular correction;
4. all-order control of local cancellation.

But this is not yet the square matrix `A_D` of Section 4.  The RGL square
blocks are square between a selected local packet quotient and selected
obstruction rows.  The global auxiliary coefficient space has additional
columns, and the analytic small values live after evaluation on the
exponential orbit.  Three identifications are still required:

1. **global square selection:** choose exactly `N_D` integral auxiliary
   polynomials/rows and exactly `N_D` monomial-lattice columns;
2. **integral determinant transfer:** prove that the product of the local
   RGL pivots and all transition maps is a nonzero integer determinant after
   one explicit denominator clearing;
3. **simultaneous smallness:** prove the analytic bound for *every* row of
   this same square system, with exponent `S_D` satisfying (4.2).

The earlier `RADIAL-ANCHOR` target proves existence of one kernel vector with
nonzero boundary value.  It does not provide a square system.  Conversely,
a square system satisfying (4.2) would make `RADIAL-ANCHOR` unnecessary.

## 6. The corrected arithmetic bridge

The next proof target can now be stated without a fictitious specialization
or capacity argument.

> **SQUARE PACKET BRIDGE.**  For an assumed defect-`rho<m` exponential
> point, construct a sequence of integral square matrices `A_D` on explicit
> monomial (or standard-monomial) lattices such that:
>
> 1. `det A_D != 0`, with denominator/content controlled using the corrected
>    all-height RGL blocks;
> 2. `log ||A_D|| <= H_D`;
> 3. every coordinate of `A_D M_D(c,exp(c))` is at most `exp(-S_D)`; and
> 4. `S_D>(N_D-1)H_D+log(N_D!)` for infinitely many `D`.

If these four clauses hold, (3.2) is the complete specified-embedding
contradiction.  The only discreteness is the ordinary integer determinant of
the square coefficient matrix.

## 7. Current proof boundary

The local Hermite/Ferrers theorem is complete, but the global proof is not
yet close in the sense of routine bookkeeping.  The remaining issue is now
sharper than the previous “positive capacity” placeholder:

*Does the corrected RGL packet extend to a global square interpolation
matrix for which the analytic smallness exponent beats the full
`N_D log H_D` determinant cost?*

This is a concrete interpolation-determinant ledger.  A negative exponent
comparison would rule out the square-system route; a positive comparison,
together with the determinant transfer, would close the arithmetic gate
without specializing the exponential point to a number field.
