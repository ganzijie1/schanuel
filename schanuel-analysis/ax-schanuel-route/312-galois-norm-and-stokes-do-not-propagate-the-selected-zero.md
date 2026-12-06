# Galois norm and Stokes data do not propagate the selected zero

## Setup

Work in the first unknown rank-three reduction.  Let

\[
a=(a_1,a_2,a_3)\in\overline{\mathbb Q}^{\,3}
\]

be rationally independent, let \(\alpha\ne0\), and let

\[
y=(e^{a_1\alpha},e^{a_2\alpha},e^{a_3\alpha})
\]

be generic on a curve \(C/\overline{\mathbb Q}\subset\mathbb G_m^3\).
Equivalently, two coprime algebraic exponential polynomials have the
common zero \(\alpha\), as in note 293.  Note 311 suggests trying to turn
this one relation into a complete Galois orbit of relations.

This note proves that the two most direct implementations -- algebraic
norm descent and irregular/Stokes descent -- do not perform that
propagation.

## 1. Norm descent preserves only the original local branch

Let \(L/\mathbb Q\) be a finite Galois field of definition for an
irreducible polynomial \(P\in L[X_1,\ldots,X_m]\).  Put

\[
N_{L/\mathbb Q}(P)=\prod_{\sigma\in\operatorname{Gal}(L/\mathbb Q)}
P^\sigma\in\mathbb Q[X_1,\ldots,X_m].
\]

**LEMMA 1 (local norm lemma).**  Suppose \(P(y)=0\), and \(y\) is generic
on the irreducible hypersurface \(V(P)\) over \(L\).  If \(V(P^\sigma)\)
is distinct from \(V(P)\), then \(P^\sigma(y)\ne0\).  Consequently, in the
local ring at \(y\),

\[
N_{L/\mathbb Q}(P)=uP^r
\]

for a unit \(u\), where \(r\) is the size of the stabilizer of \(V(P)\).
After taking the reduced equation, the germ is exactly \(V(P)\).

**Proof.**  If \(P^\sigma(y)=0\), then \(y\) lies in
\(V(P)\cap V(P^\sigma)\).  Two distinct irreducible hypersurfaces have
intersection of codimension at least two.  This contradicts genericity
of \(y\) on \(V(P)\).  Every conjugate factor not defining \(V(P)\) is
therefore a unit in the local ring.  The stabilizer factors are associates
of \(P\), which gives the displayed factorization.  Taking the radical
removes the power \(r\).  \(\square\)

The same statement holds for a prime ideal \(I(C)\): the rational descent
is the union of the conjugate curves \(C^\sigma\), and its local reduced
germ at the selected generic point \(y\) is just \(C\).  In particular:

- the norm does not add a second independent local equation;
- it does not put \(y\) on any new conjugate component;
- any multiplicity coming from repeated stabilizer factors is artificial
  scheme multiplicity, charged by the norm degree.

Thus taking norms makes the equation rational but does not make the
selected point Galois-generic.  This is the geometric form of the
conjugate-matching loss in note 298.

## 2. Weil restriction does not repair evaluation

Let \(L\) contain the frequencies and coefficients.  The analytic map

\[
z\longmapsto
\bigl((e^{\sigma(a_1)z},\ldots,e^{\sigma(a_m)z})\bigr)_\sigma
\]

is defined using every coefficient embedding.  To lie in
\(\operatorname{Res}_{L/\mathbb Q}C\), however, it would have to satisfy

\[
P^\sigma(e^{\sigma(a_1)z},\ldots,e^{\sigma(a_m)z})=0
\quad\text{for every }\sigma.
\]

At \(z=\alpha\) only the identity equation is known.  Applying a field
embedding to the algebraic coefficients of \(P\) does not apply that
embedding continuously to \(\alpha\) or commute with the analytic
exponential map.  Therefore Weil restriction merely displays the missing
equations; it does not prove them.

## 3. Rationalizing the differential equation

For an algebraic exponential polynomial

\[
f(z)=\sum_{j=1}^s c_j e^{\lambda_j z},
\qquad c_j,\lambda_j\in L,
\]

let

\[
\mathcal L_L=\prod_{j=1}^s(D-\lambda_j).
\]

After adjoining every coefficient conjugate,

\[
\mathcal L_{\mathbb Q}
=\prod_{\sigma}\prod_j(D-\sigma(\lambda_j))\in\mathbb Q[D]
\]

annihilates \(f\).  Its solution space contains all coefficient-conjugate
exponentials.  This is a genuine rational descent of the differential
equation, but the initial vector selecting \(f\) occupies only one
coefficient branch.  The equality \(f(\alpha)=0\) is one linear condition
on that solution and imposes no condition on the values of the other
solutions at \(\alpha\).

## 4. The Stokes matrices are trivial

**LEMMA 2 (split irregular type).**  A constant-coefficient system

\[
Y'=AY
\]

has the exact fundamental matrix \(e^{Az}\).  At infinity its exponential
factors are \(e^{\lambda z}\), where \(\lambda\) ranges through the
eigenvalues of \(A\).  The formal normal form is already convergent and
exact; hence every Stokes matrix is the identity.

**Proof.**  Put \(A\) in Jordan form.  Each block has solution

\[
e^{\lambda z}e^{Nz}
=e^{\lambda z}\sum_{k=0}^{r-1}\frac{N^kz^k}{k!}.
\]

There is no infinite formal tail and therefore no sector-dependent
summation.  Analytic fundamental solutions on overlapping sectors agree,
so the Stokes jumps are trivial.  \(\square\)

For distinct frequencies, the differential Galois group over
\(\overline{\mathbb Q}(z)\) is the diagonal torus whose character lattice
is determined by the integral relations among the frequencies.  Descending
the operator to \(\mathbb Q(z)\) can add finite arithmetic permutation
data, but no analytic Stokes coupling between conjugate blocks.

It follows that rank-one Riemann--Hilbert Ax--Schanuel, and more general
irregular Ax--Schanuel statements, see only the same toric weak-special
relations already present in ordinary exponential Ax--Schanuel.  They do
not turn a single zero of \(f\) into zeros of \(f^\sigma\).

## 5. There are no hidden algebraic extensions on the affine line

Let \(E_\lambda=(\mathcal O_{\mathbb A^1},d-\lambda\,dz)\) be the rank-one
exponential connection.  Extensions are computed by

\[
\operatorname{Ext}^1_\nabla(E_\lambda,E_\mu)
\simeq H^1_{\mathrm{dR}}(\mathbb A^1,E_{\mu-\lambda}).
\]

Because \(\mathbb A^1\) is affine, the latter is the cokernel of

\[
D+c:\overline{\mathbb Q}[z]\longrightarrow\overline{\mathbb Q}[z],
\qquad p\longmapsto p'+cp,
\quad c=\mu-\lambda.
\]

**LEMMA 3 (affine splitting).**  This cokernel is zero for every \(c\).

**Proof.**  For \(c=0\), every polynomial has a polynomial antiderivative.
For \(c\ne0\), solve \(p'+cp=q\) from the leading coefficient downward;
the resulting triangular recursion gives a unique polynomial \(p\) for
every polynomial \(q\).  \(\square\)

Hence all algebraic extensions between constant exponential connections
split on \(\mathbb A^1\).  Direct sums, tensor products, restriction of
scalars, and differential-operator norms cannot manufacture the nonabelian
monodromy needed to bind the coefficient conjugates.

## 6. What punctures change

On a punctured curve the preceding vanishing can fail.  For example, on
\(\mathbb G_m\) the class represented by \(dz/z\) in an exponential
connection leads to exponential-integral-type extensions and nontrivial
Stokes data.  Thus a possible escape must introduce algebraic singularities
and a genuinely nonsplit extension.

But this produces a useful admissibility test.

**TARGET (singular orbit-coupling extension).**  Construct an algebraic
connection on a fixed punctured curve satisfying all three conditions:

1. its quotient factors are the coefficient-conjugate exponential modules;
2. its nonsplit extension class is defined over \(\mathbb Q\) and forces
   vanishing in every conjugate block from the one equality \(f(\alpha)=0\);
3. the punctures, degrees, and heights are fixed independently of the
   unknown zero \(\alpha\).

The obvious construction using \(df/f\) fails condition 3: its poles are
the zeros of the exponential polynomial, are not algebraic input points,
and the coefficient is not an algebraic rational function on the base.
Adding a fixed puncture such as \(0\) gives nontrivial special functions
but does not encode the selected zero.

## 7. Consequence for the main route

**BARRIER.**  Galois norm descent changes the field of definition but not
the local branch through the counterexample point.  Constant-coefficient
irregular descent adds neither Stokes matrices nor algebraic extension
classes.  Therefore the full-orbit hypothesis used in the abelian-CM
period argument of note 311 cannot be recovered by these operations.

**REDUCTION.**  Any Stokes/connection approach that genuinely advances the
rank-three Schanuel cylinder must supply a fixed algebraic punctured
geometry with a nonsplit extension whose specialization detects the
unknown zero.  Merely packaging the existing exponentials into a larger
rational differential equation is equivalent to the original toric
problem.

This also explains why the Bessel setting is stronger: its differential
equation has genuinely nontrivial connection geometry and an infinite
indexed zero set.  Even there, current weak Manin--Mumford results count
distinct zeros and do not exclude one isolated exponential-polynomial
zero.

