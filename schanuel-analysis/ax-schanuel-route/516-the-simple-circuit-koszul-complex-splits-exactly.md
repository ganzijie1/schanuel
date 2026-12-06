# The simple-circuit Koszul complex splits exactly

## Status

`THEOREM / REDUCTION`.  At the selected minimal circuit, the `d+1`
exponential residuals generate the maximal ideal of a `d`-dimensional
regular local ring.  After choosing any nonzero Jacobian minor, one residual
is an exact analytic combination of the other `d`, and the full Koszul
complex is the tensor product of the ordinary parameter Koszul complex with
a split zero-differential line.  Consequently the cofactor line alone cannot
select a nonsplit theta--residual Yoneda class.  Such a class can only come
from failure of this splitting in an integral realization, supported on the
Jacobian-minor/discriminant ideal.

## 1. Exact splitting theorem

Let `(R,m)` be a complete regular local ring of dimension `d`, and let

\[
 f=(f_1,\ldots,f_{d+1})\in m^{d+1}.                            \tag{1.1}
\]

Assume that the images of the `f_i` span `m/m^2`.  After reordering, take
`f_1,...,f_d` with independent linear parts.

### Theorem 1.1

There are coefficients `a_1,...,a_d in R` and a unimodular matrix
`U in GL_(d+1)(R)` such that

\[
 f_{d+1}=\sum_{j=1}^d a_jf_j,
 \qquad
 fU=(f_1,\ldots,f_d,0).                                      \tag{1.2}
\]

Hence

\[
 K_R(f_1,\ldots,f_{d+1})
 \simeq K_R(f_1,\ldots,f_d)\otimes_R K_R(0),                 \tag{1.3}
\]

where `K_R(0)=[R ->^0 R]`.  The vector

\[
 (-a_1,\ldots,-a_d,1)                                        \tag{1.4}
\]

is an exact lift of the cotangent cofactor relation.

### Proof

By Nakayama, `f_1,...,f_d` generate `m`.  They are a regular system of
parameters, so every element of `m`, in particular `f_(d+1)`, has the first
expression in (1.2).  Taking

\[
 U=
 \begin{pmatrix}
 I_d&-a\\
 0&1
 \end{pmatrix}
\]

gives the second expression and has determinant one.  Koszul complexes are
functorial under unimodular changes of generators, which proves (1.3).
Reducing (1.4) modulo `m` gives the unique relation among the differentials
`df_i`, so it lifts the cofactor line of Note 430.  \(\square\)

The theorem is stronger than a first-order relation.  It says that over the
actual characteristic-zero local ring the excess line is a split factor of
the entire derived zero fibre, not a hidden higher differential.

## 2. Relative integral form

Let `B` be a domain and put `R_B=B[[t_1,...,t_d]]`.  Suppose the residuals
are defined over `B`, and let `Delta` be a `d` by `d` Jacobian minor of
`(f_i)` at the section `t=0`.  Over `B[1/Delta]`, the formal inverse
function theorem identifies the corresponding `d` residuals with formal
coordinates.  The proof of Theorem 1.1 then gives

\[
 K(f_1,\ldots,f_{d+1})_{\Delta}
 \simeq K(f_1,\ldots,f_d)_{\Delta}\otimes K(0).              \tag{2.1}
\]

Therefore every obstruction to an integral splitting is supported on

\[
 V(I_d(J_f)),                                                  \tag{2.2}
\]

where `I_d(J_f)` is the ideal of maximal Jacobian minors.  Equivalently, it
is measured by the zeroth Fitting ideal of the conormal/Jacobian cokernel.

This produces a necessary support condition for the proposed primitive
extension.  If a theta Hasse--Bockstein class maps functorially to the
circuit excess line, its nonsplit part must vanish after inverting
`I_d(J_f)`.  A prime-local `p^2` block can influence the circuit only if the
same realization sends its `p`-torsion into the Jacobian discriminant.

## 3. Consequence for the current transmitter

The exact block

\[
 \begin{pmatrix}p&1\\0&\mu\end{pmatrix}
 \sim\operatorname {diag}(1,p\mu)                            \tag{3.1}
\]

is a valid abstract primitive extension.  Theorem 1.1 shows that neither
the ordinary analytic Koszul complex nor the cofactor line canonically
chooses it: after the unimodular change (1.2), the excess line is the split
factor `K(0)`.  Freezing only the constant cofactor vector and obtaining a
quadratic scalar `c dot F` records a choice of frame; the moving exact
relation (1.4) removes it.

Thus the primitive class observed in the theta lattice is genuinely
arithmetic.  It cannot be transported to the exponential circuit by an
ordinary complex derived-intersection construction.  A successful bridge
must compare two Fitting objects:

\[
 \operatorname {Fitt}(\operatorname {coker}T_{Q,p})
 \longrightarrow
 \operatorname {Fitt}(\operatorname {coker}J_f),             \tag{3.2}
\]

and retain the extension filtration, not merely equality of determinant
divisors.

## 4. A sharper arithmetic target

The determinant-to-horizontal-support problem of Notes 511--514 can now be
stated without an unspecified period scalar.

### Target 4.1 (Jacobian-discriminant comparison)

Construct an integral framed realization and a morphism of filtered perfect
complexes from the primitive theta comparison complex to the relative
cotangent/Koszul complex of the circuit such that:

1. on the complex fibre it identifies the selected primitive direction with
   the exact cofactor line (1.4);
2. at every finite place it maps the Hasse--Bockstein extension class to the
   integral splitting obstruction of (2.1);
3. the induced map on localized Chern classes sends the theta length to the
   Jacobian-discriminant intersection multiplicity; and
4. after passing to jets, these discriminant ideals are truncations of one
   fixed coherent ideal containing the full exponential residual ideal in
   its radical.

Items 1--3 would turn the arithmetic `p^2` blocks into horizontal circuit
information.  Item 4 is still necessary for the formal-arc contradiction
of Note 503.  A map of determinant lines alone cannot satisfy item 2,
because split and primitive extensions have the same determinant.

## 5. Implication of the centered `p=59` calculation

Round 28 gives, at `u=lambda+1/2`,

\[
 \det_{\rm sat}=11u+O(u^2)\pmod {59}.                         \tag{5.1}
\]

Thus the theta discriminant is transverse at the observed primitive fibre.
If Target 4.1 existed and preserved local intersection multiplicity, it
would map this block to a simple component of the circuit Jacobian
discriminant.  It supplies no growing local multiplicity by itself.  Any
contradiction must therefore come from a compatible tower or from the sum
of many arithmetic places, together with a height bound; the isolated
`p=59` block is a typing test, not the required asymptotic gain.

