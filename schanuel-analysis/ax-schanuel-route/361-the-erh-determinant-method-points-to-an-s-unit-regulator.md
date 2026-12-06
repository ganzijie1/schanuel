# The ERH determinant method points to an S-unit regulator

## What the recent RH and ERH results actually establish

The Alpoge--Claude Lean development proves RH and Dirichlet GRH.  Multiple
independent kernel checks have accepted the formal theorem statements and
their proofs.  A conventional human proof is still being reconstructed.

The newer Axiom Math manuscript proves, conditional on three imported
theorems, ERH for Dedekind zeta functions of totally real fields, their
Dirichlet norm twists, uniform-sign finite-order Hecke characters, and CM
fields.  It does not prove ERH for arbitrary number fields or mixed-sign
Hecke characters.  Its Lean development treats the averaged Colmez formula
and two Brumer--Stark theorems as explicit axioms.

The useful architecture is

\[
\text{theta-lift determinant}
\longrightarrow
\begin{cases}
\text{finite-place forced divisibility},\\
\text{archimedean slope/period bound},
\end{cases}
\]

followed by an exact cancellation of the two main terms.  What remains is

\[
\log C(y)+A(y)\geq0,
\]

where (C(y)) is an integral cofactor and (A(y)) is a Hadamard defect.
The method tolerates no fixed proportional error in the main term.

## Canonical re-encoding of the logarithm product

Let (S=\{2,3,\infty\}).  The zeta function of the (S)-integer scheme is

\[
\zeta_{\mathbb Z[1/6]}(s)
=\zeta(s)(1-2^{-s})(1-3^{-s}).
\]

Using (\zeta(0)=-1/2),

\[
1-p^{-s}=s\log p+O(s^2)
\]

gives

\[
\zeta_{\mathbb Z[1/6]}(s)
=-\frac12\log2\log3\,s^2+O(s^3),
\]

and therefore

\[
\boxed{\log2\log3=-\zeta_{\mathbb Z[1/6]}''(0)}.
\]

Equivalently, for the (S)-unit basis (2,3), delete the archimedean row
from the logarithmic embedding.  The remaining regulator matrix is

\[
\begin{pmatrix}
-\log2&0\\
0&-\log3
\end{pmatrix},
\]

whose determinant is (\log2\log3).

Thus the target is a canonical rank-two (S)-unit regulator and a leading
term of a zeta function.  It is not merely an arbitrarily selected entry of
a tensor-product period matrix.

## What this repairs, and what it does not

The regulator determinant is independent of logarithm branch choices and
comes with a product formula, integral lattices, local valuation rows, and
a determinant line.  These are exactly the structures used by the new ERH
method.  This avoids the defect of Note 353, where (X_1X_2) was not an
invariant entry of the complex de Rham--Betti tensor matrix.

It does not by itself prove irrationality.  The (S)-regulator is adelic:
its finite rows and archimedean row do not automatically form a pure
complex de Rham--Betti tensor.  The analytic class number formula evaluates
the leading term in terms of the same regulator and is therefore an
identity, not a lower bound against algebraic numbers.

## Exact p-adic orbit and the remaining transport problem

For (a\in\overline{\mathbb Q}^{\times}), choose compatible (p)-power
roots (\widetilde a).  In (B_{\mathrm{dR}}), the Kummer period can be
written

\[
X_a^{(p)}=\log\frac{[\widetilde a]}a.
\]

On the cyclotomic-kernel Kummer subgroup,

\[
g(X_a^{(p)})=X_a^{(p)}+\kappa_a(g)t,
\qquad t=\log[\varepsilon].
\]

Multiplicative independence of (2) and (3) supplies two independent
(\mathbb Z_p)-translation directions.  Hence the desired Kummer orbit
already exists exactly in the p-adic realization; no limiting argument is
needed there.

The remaining bridge is now precise:

**TARGET (archimedean-to-(B_{\mathrm{dR}}) relation transport).**  Show
that an algebraic quadratic relation satisfied by the complex rank-two
(S)-regulator determines the corresponding relation in the motivic or
(B_{\mathrm{dR}}) determinant-line period algebra.

For the relation (X_2X_3-q=0), one nontrivial Kummer translation would
then give

\[
(X_2+\kappa t)X_3-q=0,
\]

and subtraction would force (tX_3=0), a contradiction.  Only degree two
and the double Kummer one-motive are needed; this is much narrower than the
full period conjecture, although it remains unproved.

## Determinant experiment suggested by ERH

Let

\[
M=[\mathbb Z^2\xrightarrow{(2,3)}\mathbb G_m]
\]

denote the rank-two Kummer one-motive.  The next viable auxiliary object is
not a scalar Taylor coefficient but a primitive determinant line built
from finite Kummer translates of jets of (M).  It should satisfy, on the
same metrized line,

1. a finite-place lower bound from the (p)-adic Kummer translation
   lattice or its Fitting ideal;
2. an archimedean Bost slope upper bound whose main term is the
   (S)-regulator;
3. an exact product-formula cancellation, leaving an integral cofactor and
   a nonnegative Gram defect.

**BARRIER.**  Positivity, spectral theory, and theta amplification can
accumulate a relation orbit once it exists, but they do not transport a
single complex algebraic relation into the p-adic Kummer determinant line.
The new ERH work sharpens the missing theorem to cross-realization
relation transport rather than supplying it.

The identity for the leading term and regulator matrix is checked in
`check-s-unit-leading-term.py`.
