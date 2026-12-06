# Only a defect-one quotient forces the framed exponential coefficient

## Status

`THEOREM` for saturated bordered matrices, their maximal-minor ideals, and
the associated Koszul/Eagon--Northcott complexes.  `REDUCTION` of a genuine
theta--residual coupling to a quotient coefficient.  `BARRIER` because the
framed exponential-period coefficient does not yet have an adelic integral
lattice, and because unrestricted period-basis changes restore a unit pivot.

This note is the intrinsic, arbitrary-quotient-rank version of the scalar
bordering dichotomy in Note 490.  Formula (1.5) there is the case `q=s=1`
before source saturation; Theorem 2.1 below explains why its saturated form
is exactly the quotient coefficient and why no theta Smith content remains.

## 1. The unit-minor bypass

Let `R` be a domain and let

\[
 T:A\longrightarrow B
\]

be a map of finite projective `R`-modules.  Suppose first that `T` is a split
surjection.  Equivalently, its maximal-minor ideal is the unit ideal.  For
every additional map `F:P -> B`,

\[
 I_{\operatorname{rk}B}([T\ F])=R.                              \tag{1.1}
\]

Indeed, the old unit maximal minor of `T` is still a maximal minor of the
augmented matrix.  Thus horizontal concatenation with a full-rank theta
block cannot force any maximal minor to contain a residual coefficient.
The same argument applies to a vertical stacking which retains a unit
full-column minor.

More generally, suppose `T:A -> H` is an isomorphism onto a direct summand
`H` of `B=H direct-sum Q`.  If one also inserts a source map

\[
 U:Q\longrightarrow B
\]

whose quotient projection is an isomorphism, then `[T\ U\ F]` again has a
unit maximal minor independent of `F`.  Therefore a completion which restores
even one primitive pivot in every missing quotient direction destroys the
desired coupling.  This is the linear-algebra form of the complete-period
and complete-Hasse-pivot barriers.

## 2. Saturated quotient theorem

Let `A`, `B`, and `P` be finite projective `R`-modules of ranks `r`, `r+q`,
and `s`.  Assume that

\[
 0\longrightarrow A\mathbin{\mathop{\longrightarrow}^{T}}B
 \mathbin{\mathop{\longrightarrow}^{\pi}}Q\longrightarrow0       \tag{2.1}
\]

is split exact, with `Q` projective of rank `q`.  For `F:P -> B`, write

\[
 \bar F=\pi F:P\longrightarrow Q.                                \tag{2.2}
\]

### THEOREM 2.1 (quotient-minor identity)

For the augmented map

\[
 M=[T\ F]:A\oplus P\longrightarrow B
\]

one has

\[
 \boxed{I_{r+q}(M)=I_q(\bar F).}                                 \tag{2.3}
\]

The equality is intrinsic and commutes with arbitrary base change for which
(2.1) remains exact.

### Proof

The assertion is local on `Spec R`.  Choose a splitting `B=H direct-sum Q`
in which `T` is the inclusion of the first factor.  Subtracting the `H`
component of every `F`-column by the corresponding `T`-columns is a
unimodular source operation.  It changes `M` to

\[
 \begin{pmatrix}I_r&0\\0&\bar F\end{pmatrix}.                    \tag{2.4}
\]

Every full-size minor of (2.4) lies in `I_q(\bar F)`, and every `q` by `q`
minor of `\bar F` occurs as a full-size minor after adjoining the `r` identity
columns.  This proves (2.3).  Since both sides are determinantal ideals, the
local equalities glue and are compatible with base change. \(\square\)

Thus a residual can be forced into every maximal minor only after the theta
image leaves a genuine quotient unfilled.  If `s=q`, the exterior-power form
of (2.3) is

\[
 \det M=(\det T)\otimes\det(\bar F)                              \tag{2.5}
\]

as a section of the appropriate determinant line.  If `s>q`, the residual
factor is the whole Fitting ideal `I_q(\bar F)`, not a preferred scalar
minor.

If `T` is only generically injective, replace its image by its saturation
`H^{\rm sat}`.  The torsion index of `im T` in `H^{\rm sat}` is a source
Pluecker factor.  Formula (2.3) applies after removing that factor.  Counting
it again as residual gain is exactly the source-saturation error excluded in
the earlier theta audits.

## 3. The defect-one circuit border

Let `B` have rank `r+1` and let

\[
 c:B\longrightarrow L                                             \tag{3.1}
\]

be a primitive surjection to a line `L`.  Put `H=ker c`.  Let a saturated
theta block

\[
 T:A\mathbin{\mathop{\longrightarrow}^{\sim}}H                   \tag{3.2}
\]

fill this hyperplane, and let `F:R -> B` be a framed residual column.  Then
Theorem 2.1 gives

\[
 I_{r+1}([T\ F])=(c(F))                                           \tag{3.3}
\]

locally after trivializing `L`.  In invariant form, every maximal exterior
coordinate is the single line-valued section

\[
 \mu=\pi(F)\in L,                                                 \tag{3.4}
\]

and a primitive trivialization identifies it with `c dot F` up to a unit.

This construction has the required invariances:

1. `F -> F+T(a)` does not change `mu`;
2. a target change `g` sends `F -> gF` and `c -> c g^{-1}`, leaving
   `c(F)` unchanged;
3. a unimodular theta-source change multiplies the determinant only by a
   unit; and
4. rescaling `c` changes a local expression but not the section of `L`.

A nonprimitive rescaling of `c`, or a non-saturated theta source, changes the
integral lattice and creates an apparent divisor.  Primitive saturation
removes it.  Hence (3.3), rather than a chosen bordered determinant in fixed
coordinates, is the basis-independent coupling statement.

For the defect-one circuit, take the framed exponential-period vector

\[
 F_i=y_i e^{-x_i}-1=e^{h_i}-1.                                   \tag{3.5}
\]

At the selected point `p`, `F(p)=0` and `dF(p)=omega(p)`.  Since the
cofactor satisfies `c omega=0`,

\[
 \mu(p)=0,\qquad d\mu(p)=0.                                      \tag{3.6}
\]

Writing `ell_i=dh_i(p)`, the quadratic initial form is

\[
 \operatorname{in}_2(c\mathbin{\cdot}F)
 =\operatorname{in}_2(c\mathbin{\cdot}h)
   +\frac12\sum_i c_i(p)\ell_i^2.                               \tag{3.7}
\]

The first summand is the intrinsic second-fundamental-form carrier of
Note 440.  Passing formally to `log(1+F_i)=h_i` removes the second summand,
but this logarithmic coordinate is branch-framed and introduces divided
denominators; it is not presently an algebraic adelic change of lattice.

## 4. Koszul and Eagon--Northcott forms

In defect one, after trivializing `L`, the quotient map is a scalar `mu`.
Canceling the split theta summand from the cone of `[T\ F]` leaves the
two-term perfect complex

\[
 K(\mu)=[R\mathbin{\mathop{\longrightarrow}^{\mu}}R].             \tag{4.1}
\]

It is generically acyclic exactly when `mu` is nonzero, and then

\[
 H^0(K(\mu))=R/(\mu),\qquad
 \operatorname{Fitt}H^0(K(\mu))=(\mu).                            \tag{4.2}
\]

This is the rank-one torsion cone demanded by Note 461.  For quotient rank
`q>1`, or for more than `q` framed columns, the corresponding invariant is
the Eagon--Northcott determinantal complex of `\bar F`; under the standard
grade hypothesis it resolves `R/I_q(\bar F)`.  The theorem shows that this
complex must be formed *after* taking the saturated theta quotient.  Forming
it before quotienting retains the theta unit pivot and gives the unit ideal.

There is also a negative conclusion.  The cancellation which produces
(4.1) removes the complete split theta summand, including all of its Smith
content.  Hence a split defect-one border can force `mu`, but it cannot make
the theta finite gain amplify `mu`.  The higher-Bockstein cross-residue in
Note 490 must enter through a nonsplit filtered, Frobenius, connection, or
derived structure; it cannot survive merely as the determinant of the split
underlying module sequence (2.1).

## 5. The framing obstruction

The construction is invariant under the parabolic changes of basis which
preserve the theta hyperplane and its quotient.  It is not invariant under
the full basis group of the exponential motive.  A comparison-basis change
may mix a complementary period direction into `F`; on the quotient this is

\[
 \mu\longmapsto u\mu+a,                                          \tag{5.1}
\]

with `u` a unit and, in general, `a` a unit coefficient.  The added term
restores a quotient pivot and destroys the selected zero.  Therefore the
framing is mathematical data, not notation.  One needs a canonical integral
parabolic reduction which preserves the line generated by the selected
Betti covector and the de Rham vector `(y_i,-1)` from Note 489.

Over the complex framed period algebra, (3.3) and (4.1) are valid and force
the selected coefficient.  Over the circuit's algebraic coordinate ring,
however, `F_i` is a comparison matrix coefficient rather than an algebraic
element.  Existing exponential-motive realizations do not supply a common
integral ring in which `mu`, its finite valuations, and its source saturation
are defined.  Consequently (4.1) is not yet an adelic perfect complex and no
finite Fitting gain follows from it.

## 6. Exact coupling target and remaining nonsplit step

The linear algebra leaves one possible interface:

1. enlarge the theta target by exactly the circuit quotient line `L`;
2. embed the full-rank theta/Katz block as a saturated isomorphism onto
   `ker c`;
3. do not insert any independent source pivot mapping to `L`;
4. append the framed exponential-period column `F`; and
5. construct an integral parabolic framing for which the quotient section
   `mu=c dot F` has compatible finite-place realizations.

Under these conditions every maximal minor contains `mu`, and source
saturation cannot remove `mu`; it removes only the theta determinant factor.
Dropping any of conditions 1--3 restores a unit bypass, while dropping
condition 5 leaves only a complex period coefficient.  This settles the
matrix-design problem for forcing the residual, but not the stronger problem
of retaining the theta/Katz finite gain on the same line.

For that stronger goal the integral object must be generically equivalent to
the quotient border while failing to decompose in the richer arithmetic
category.  After canceling its associated-graded theta isomorphism, a
nonunit higher differential must remain on the quotient line.  In other
words, the two missing inputs are now sharply separated:

1. an adelic parabolic framing which makes `mu=c dot F` an integral quotient
   morphism; and
2. a nonsplit filtered/Frobenius/derived realization whose residual higher
   differential retains the cross-class Smith content seen in Note 490.

Ordinary bordered matrices supply the first formal shape but can never
supply the second.

## 7. The divided-power logarithm fixes the local coordinate, not the slope

There is a useful conditional refinement.  Suppose that the framed residual
ideal `(F_1,...,F_n)` has already been placed in an integral divided-power
envelope `D`, with divided powers `gamma_j`.  Define

\[
 \log_{\rm PD}(1+F_i)
 =\sum_{j\geq1}(-1)^{j+1}(j-1)!\,\gamma_j(F_i).                  \tag{7.1}
\]

Every coefficient in (7.1) is integral.  Over `Q`, where
`gamma_j(F)=F^j/j!`, it is the ordinary logarithm.  Its linear term is
`F_i`, and its inverse is the integral PD exponential

\[
 H_i\longmapsto \exp_{\rm PD}(H_i)-1
 =\sum_{j\geq1}\gamma_j(H_i).                                  \tag{7.2}
\]

Consequently (7.1) is a filtration-preserving, unitriangular automorphism of
every truncated PD envelope and of the completed envelope.  It has Jacobian
one on the conormal module.

Put

\[
 H_i=\log_{\rm PD}(1+F_i),\qquad
 \mu_{\rm PD}=c\mathbin{\cdot}H.                                \tag{7.3}
\]

At the selected complex realization, `H_i=h_i` exactly, so

\[
 \mu_{\rm PD}=c\mathbin{\cdot}h=Q.                              \tag{7.4}
\]

Its quadratic initial form is therefore precisely the intrinsic carrier
`B=dc dot dh` from Note 440; the extra term in (3.7) disappears.  Thus the PD
logarithm solves the local integral-coordinate problem, conditional on an
integral framed residual ideal.

It does not by itself create a new Fitting slope.  The PD automorphism sends
the principal cone for `c dot F` to the principal cone for
`mu_PD`; conjugate perfect complexes have the same lengths and determinant
class.  More generally it identifies the Koszul ideals generated by `F` and
by `H`.  Any change in a displayed scalar is a coordinate change inside the
same saturated PD lattice.

The Frobenius calculation makes the Cartier issue explicit.  If the
multiplicative residual satisfies

\[
 \varphi(1+F)=(1+F)^p,
\]

then

\[
 \varphi(H)=pH.                                                  \tag{7.5}
\]

The factor `p` is the ordinary Tate slope of the logarithm line.  Divided
Frobenius/Cartier normalization replaces it by a unit.  Counting (7.5)
before saturating the Tate lattice would reproduce the artificial Cartier
gain already excluded by complete Hasse jets.  A genuine new factor can only
come from failure of the theta--residual *nonsplit higher differential* to be
conjugate under this PD automorphism, not from the logarithm coordinate
itself.

Finally, (7.1) starts after the main categorical gap: it assumes that the
period coefficients `F_i` generate one common integral PD ideal at all
places.  Exponential motives currently provide the framed complex period
coefficient, not this adelic PD envelope.  The PD logarithm therefore
removes the quadratic-coordinate defect and gives the correct candidate
`mu_PD`, but it does not supply the missing integral framing or the
nonsplit theta/Katz coupling.
