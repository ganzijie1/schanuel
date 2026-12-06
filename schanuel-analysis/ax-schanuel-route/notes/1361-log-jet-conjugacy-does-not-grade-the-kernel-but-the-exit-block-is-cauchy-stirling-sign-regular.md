# Log-jet conjugacy does not grade the kernel, but the exit block is Cauchy--Stirling sign-regular

## 1. The conjugated exit has an exact positive factorization

Let `T_B` be the finite log-jet change of Note 1360.  Its column `a` is
the truncation of `X(U)^a`, where `X(U)=log(1+U)`.  Introduce the deformed
overflow operator by multiplying with

\[
 X_\lambda(U)=\log(1+\lambda U)
 =\sum_{h\ge1}{(-1)^{h+1}\lambda^h\over h}U^h.             \tag{1.1}
\]

For an exit degree `n>=B`, the conjugated observation is

\[
 (E_\lambda T_B)_{n,a}
 =\sum_{j=a}^{B-1}[U^j]X(U)^a\;
       {(-1)^{n-j+1}\lambda^{n-j}\over n-j}.              \tag{1.2}
\]

Write `c(j,a)` for the unsigned Stirling number of the first kind.  Since

\[
 [U^j]X(U)^a=(-1)^{j-a}{a!c(j,a)\over j!},                 \tag{1.3}
\]

every summand in (1.2) has the same sign `(-1)^(n-a+1)`.  Removing this
checkerboard sign gives the factorization

\[
 \boxed{
 P_{n,a}(\lambda)
 =\sum_{j=a}^{B-1}
 {\lambda^{n-j}\over n-j}\,{a!c(j,a)\over j!}
 =C_\lambda H,                                             \tag{1.4}
\]

where

\[
 (C_\lambda)_{n,j}={\lambda^{n-j}\over n-j},
 \qquad H_{j,a}={a!c(j,a)\over j!}.                        \tag{1.5}
\]

Thus Note 1360's dense exit is not an uncontrolled dense matrix.  It is a
lambda-homogeneous Hilbert--Cauchy tail followed by the unsigned finite
log-jet/Stirling triangle.

The upper limit `B-1` in (1.2) is essential.  Since
`E_X=(1-tau_B)X tau_B`, its column is the overflow of
`X tau_B(X^a)`, not the full series `X^(a+1)`.  For example, at `B=3`,
`n=4`, and `a=1`, the actual entry is `7/12`, whereas

\[
 [U^4]X(U)^2={2!c(4,2)\over4!}={11\over12}.                \tag{1.6}
\]

The full-power simplification would erase the finite-window correction.
Formula (1.4), rather than the untruncated Stirling matrix alone, is the
correct combination of Note 1360 with the Cauchy gauge.

## 2. The exit block itself has the desired Cauchy--Binet sign

For increasing exit degrees and increasing `j`, every minor of
`C_lambda` is a fixed monomial in `lambda` times a Cauchy minor.  Its sign
is fixed by the column order.  The unsigned Stirling triangle is the path
matrix of the positive recurrence

\[
 c(j+1,a)=c(j,a-1)+j\,c(j,a).                             \tag{2.1}
\]

It is totally nonnegative, but not strictly totally positive: triangular
support forces some minors to vanish.  The Cauchy factor is strictly sign
regular.  Reverse the intermediate `j` order and the source-degree `a`
order simultaneously.  Then the Cauchy minors are positive and the
Stirling minors are nonnegative.  For every exit-row/source-column minor,
at least one intermediate set allowed by the triangular reachability
condition has a positive Stirling minor; the corresponding Cauchy minor is
strictly positive.  This is the exact reachability condition that upgrades
the product, though not either sparse factor, to strict positivity.

Cauchy--Binet applied to (1.4) therefore has no cancellation:
each nonzero term is a product of a Cauchy minor, a Stirling/LGV minor, and
a power of `lambda`, with one common orientation.

At `lambda=1`, the finite exit block with rows
`n=B,...,2B-2`, after its explicit checkerboard signs and column reversal,
is strictly totally positive.  This is the positive part sought in Notes
1358 and 1360.  It belongs to the exit observation itself, before
restriction to `K_L` and before the old-row quotient.

## 3. The actual kernels are not weight-graded

The remaining restriction does not preserve the grading in (1.4).  Let

\[
 \widehat K_L=(T_B^{-1}\otimes T_B^{-1})K_L               \tag{3.1}
\]

on every face block, and let `W` multiply the monomial `(a,b)` by its
weight `a+b`.  A subspace is weight-graded only if `W K` is contained in
`K`; equivalently, it equals the direct sum of its intersections with the
weight spaces.

Exact rational computation gives

\[
\begin{array}{c|c|c|c|c}
L&\dim\widehat K_L&\operatorname {rank}[K,WK]
 &\dim(\text{graded hull})&\text{weights present}\\ \hline
1&2&4&5&1,2,3,4\\
2&1&2&8&1,2,3,4,5,6,7,8.
\end{array}                                                \tag{3.2}
\]

For `L=1`, the two normalized basis columns have weight supports
`{1,2,3,4}` and `{3,4}`.  For `L=2`, the unique kernel vector already has
all eight displayed weights.  Since (3.2) is a statement about the
subspace and the weight operator, no change of kernel basis can repair it.

Hence unconditional **weight-compatible graded strictness fails at the
smallest nontrivial level `L=1`**.  This is stronger than observing a mixed
coordinate vector: `K_1` itself is not a graded subspace.

## 4. Why the correct endpoint birth bases nevertheless have one sign

Although the kernel restriction is not graded, its selected endpoint
wedges at `L=1,2` land in the positive Bernstein cone.

For `L=1`, endpoint greedy pivoting selects `(4,1),(4,3)` and

\[
 D_{1,X}(\lambda)=\lambda^2{6\lambda-7\over12}.            \tag{4.1}
\]

Put `lambda=t/(s+t)` and homogenize the reduced factor to degree one:

\[
 (s+t){6t/(s+t)-7\over12}=-{7s+t\over12}.                 \tag{4.2}
\]

After the single wedge-orientation sign, both coefficients are positive.
Equivalently the Bernstein coefficients are `-7/12,-1/12`.

For `L=2`, the first endpoint birth is the singleton `(5,3)` and

\[
 D_{2,X}(\lambda)
 =-{2\lambda(68\lambda^2-102\lambda-13)\over177}.         \tag{4.3}
\]

The degree-two homogenization of the reduced factor is

\[
 {2(13s^2+128st+47t^2)\over177}.                          \tag{4.4}
\]

Its monomial coefficients are positive; equivalently its Bernstein
coefficients are

\[
                  {26\over177},\quad {128\over177},
                  \quad {94\over177}.                     \tag{4.5}
\]

Equations (4.2) and (4.4) are exact oriented Cauchy--Binet output
certificates.  They show that the mixed Pluecker contributions created by
`K_L` and the old-row projection add with one sign for these particular
endpoint birth wedges.  They do not show that every kernel Pluecker
coordinate has that sign.

## 5. A sufficient all-level condition

The correct general condition is weaker than gradedness and stronger than
Ferrers support alone.  Homogenize a reduced birth determinant by
`lambda=t/(s+t)`.  Suppose the conjugated and quotient presentation admits
a factorization

\[
                         M_L^{\rm hom}(s,t)=P_L(s,t)R_L(s,t) \tag{5.1}
\]

with the following properties after fixed row and column orientations:

1. every relevant minor of `P_L` is a polynomial in
   `Q_{>=0}[s,t]`; the Cauchy--Stirling exit factor (1.4) supplies this
   property before the quotient;
2. every Pluecker coordinate of `R_L` admitted by the Ferrers filtration
   is in `Q_{>=0}[s,t]` with the same orientation;
3. at least one compatible Cauchy--Binet term is nonzero.

Then Cauchy--Binet writes the selected maximal wedge as a nonzero sum of
polynomials with nonnegative coefficients.  Its Bernstein coefficients
have one strict sign, so the wedge cannot vanish on `0<lambda<=1`.

This **oriented semiring Pluecker condition** is the precise replacement
for weight-compatible strictness.  The exit factor satisfies it.  The
small endpoint wedges (4.2)--(4.4) satisfy its final conclusion.  What is
not yet proved is property 2 for the actual all-level old-row quotient.
The local birth counterexample of Note 1358 shows that it cannot hold for
arbitrary first-jet pivot choices.

## 6. Verification and status

`tools/check-log-jet-kernel-grading-and-endpoint-homogenization.py`
verifies over `Q`:

* the exact factorization (1.4) for `2<=B<=7`;
* strict sign-regularity of all `2346` enumerated exit minors in those
  sizes after the prescribed orientation;
* the grading obstructions (3.2);
* the endpoint bases and homogenizations (4.1)--(4.5).

The factorization (1.4) is symbolic and general; the finite minor
enumeration is a regression audit of the stated Cauchy/LGV orientation.
No all-`L` sign claim is made for the quotient Pluecker coordinates.
