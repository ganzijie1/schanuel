# Geometric AGPC closes families, not isolated complex specializations

Bakker--Tsimerman prove an Ax--Schanuel theorem for comparison torsors of
admissible variations of mixed Hodge structures and deduce a geometric
André--Grothendieck period theorem over complex function fields. Their input
contains a genuine algebraic base `S`, a local system with monodromy, and
periods that are meromorphic germs on `S`.

This theorem is directly relevant to the positive-dimensional side of the
present route. If an exponential/Kummer equality persists along an analytic
germ, it defines a variation and the comparison leaf has nontrivial
monodromy. The geometric theorem then forces an atypically large
intersection into a weak Mumford--Tate locus. This is the period-theoretic
version of the affine-exception conclusion supplied by functional
Ax--Schanuel.

It does not repair the isolated-point spread in Note 2273. At a single
complex point there is no function-field germ on which the exponential
equality holds and no monodromy orbit of solutions. Replacing that point by
an algebraic family would assume the very positive-dimensional incidence
one is trying to prove.

The paper also makes the arithmetic boundary explicit. Its Example 4.4
takes multiplicatively independent complex numbers `alpha_i` over
`K=Q(alpha_i)` and the relative cohomology of
`(G_m,{1,alpha_1,...,alpha_n})`. The numerical André--Grothendieck period
conjecture for this object yields
\[
 \operatorname {trdeg}_{\mathbb Q}
 \mathbb Q(2\pi i,\alpha_1,\ldots,\alpha_n,
            \log\alpha_1,\ldots,\log\alpha_n)\ge n+1,
\]
and therefore implies Schanuel's conjecture. Thus invoking the numerical
AGPC at the isolated point is not an independent proof step; in the Kummer
case it already contains the desired conjecture.

The usable division is now rigorous:

* geometric AGPC / Ax--Schanuel controls genuine varying families and weak
  Mumford--Tate exceptions;
* the isolated minimal circuit requires a new arithmetic value theorem,
  concretely the finite one-direction deck propagation of Note 2275;
* the latter cannot be obtained by specializing the geometric theorem
  without an additional zero/height principle.

This rules out a direct appeal to geometric AGPC as the missing bridge while
retaining it as the correct theorem for the positive-dimensional branch.
