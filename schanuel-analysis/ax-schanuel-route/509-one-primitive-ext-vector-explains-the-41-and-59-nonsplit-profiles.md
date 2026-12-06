# One primitive Ext vector explains the `41` and `59` nonsplit profiles

## Status

`THEOREM`: an extension of one Cartier residual quotient by `m` comparison
`p`-classes is classified by a vector in `(A/(p,mu))^m`.  A primitive vector
has middle module

\[
 A/(p\mu)\oplus(A/(p))^{m-1}.
\]

After `mu=p`, this is one `p^2` elementary divisor and `m-1` copies of `p`.
`APPLICATION`: the exact profiles at `Q=5,p=41` and `Q=7,p=59` are the cases
`m=4` and `m=19` of the same universal Yoneda pattern.  This is a structural
generalization, not yet an exponential realization.

## 1. The rank-`m` Ext group

Let `(A,n)` be a local ring and suppose `p,mu in n` form a regular sequence.
Put

\[
 J=(A/(p))^m,
 \qquad P=A/(\mu).                                             \tag{1.1}
\]

Resolving `P` by multiplication by `mu` gives

\[
 \operatorname {Ext}^1_A(P,J)
 \simeq J/\mu J
 \simeq(A/(p,\mu))^m.                                        \tag{1.2}
\]

Thus an extension

\[
 0\longrightarrow J\longrightarrow M\longrightarrow P
 \longrightarrow0                                             \tag{1.3}
\]

is represented by a vector

\[
 \epsilon=(c_1,\ldots,c_m)\bmod(p,\mu).                       \tag{1.4}
\]

Call the class primitive if its coordinates generate the unit ideal of
`A/(p,mu)`.  Since `A` is local, a primitive vector has a unit coordinate.
An automorphism of `J` sends it to `(1,0,...,0)`.

## 2. Classification of the primitive middle module

For the normal form `(1,0,...,0)`, the first comparison summand and `P` form
the primitive principal-divisor extension of Note 508, while the other
`m-1` comparison summands split.  Therefore

\[
 \boxed{
 M\simeq A/(p\mu)\oplus(A/(p))^{m-1}.}                         \tag{2.1}
\]

Conversely, (2.1) has extension vector `(1,0,...,0)`, so it characterizes a
primitive class up to change of comparison basis.

The split class has

\[
 M_{\rm split}\simeq A/(\mu)\oplus(A/(p))^m.                  \tag{2.2}
\]

Both modules have

\[
 \operatorname {Fitt}_0=(p^m\mu),                             \tag{2.3}
\]

but their elementary structure differs.  The primitive class has one unit
off-diagonal presentation entry, joining exactly one comparison direction
to the residual direction; the remaining comparison directions are
untouched.  This is why the determinant length is additive while the Smith
profile is not the disjoint union of the two profiles.

## 3. Diagonal specialization

Take `A=Z_p[[mu]]` and specialize `mu` to `p`.  Formula (2.1) becomes

\[
 M\otimes_{A,\mu\mapsto p}\mathbf Z_p
 \simeq\mathbf Z_p/(p^2)
 \oplus(\mathbf Z_p/(p))^{m-1}.                               \tag{3.1}
\]

Its Smith exponents are

\[
 (1^{m-1},2),                                                  \tag{3.2}
\]

whereas the split specialization has `(1^(m+1))`.  Total length is `m+1`
in both cases.  Hence one exponent-two block is the exact fingerprint of a
nonzero, and over the residue field primitive, extension vector.

## 4. The `Q=5,p=41` instance

Note 500 gives

\[
 0\longrightarrow(\mathbf Z_{41}/41)^4
 \longrightarrow S/L_C
 \longrightarrow\mathbf Z_{41}/41\longrightarrow0            \tag{4.1}
\]

and

\[
 S/L_C\simeq(\mathbf Z_{41}/41)^3
 \oplus\mathbf Z_{41}/41^2.                                  \tag{4.2}
\]

Thus `m=4`, and (4.2) is exactly (3.1).  The extension class is nonzero in
the four-dimensional residue Ext group; after a basis change it is the
primitive vector `(1,0,0,0)`.

The full comparison length four has not collapsed into one `41^4` cyclic
factor.  Exactly one comparison direction is selected by the residual, and
the other three remain split.  This corrects any interpretation of the
transmitter as multiplying the entire comparison determinant by `mu` on one
line.

## 5. The `Q=7,p=59` instance

Round 27b finds, for sheets `12` and `K=4`,

\[
\begin{aligned}
 \operatorname {Smith}(j)&=(0^{29},1^{19}),\\
 \operatorname {Smith}(B)&=(0^{47},1),\\
 \operatorname {Smith}(C)&=(0^{29},1^{18},2).
\end{aligned}                                                  \tag{5.1}
\]

Here `m=19`.  The total length is `19+1=20`, and the raw quotient is

\[
 (\mathbf Z_{59}/59)^{18}\oplus\mathbf Z_{59}/59^2,           \tag{5.2}
\]

again exactly (3.1).  This is a second level and a different prime, sheet
pair, and starting weight.  At the same sheets and prime with `K=6`, `B` is
unimodular, so `P=0` and there is no extension to form.

The finite scan therefore establishes both a positive repetition and a
negative control: raw Hasse multiplicity alone does not produce the Ext
class; a saturated residual quotient is necessary.

## 6. The fixed classes have unobstructed formal deformations

Once a fixed-fibre extension vector is primitive, its local deformation is
explicit.  Over

\[
 A=\mathbf Z_p[[\mu]],
\]

put

\[
 M_{\rm univ}=A/(p\mu)\oplus(A/(p))^{m-1}.                    \tag{6.1}
\]

Then `M_univ` is the primitive extension of `A/(mu)` by `(A/(p))^m`, and
the specialization `mu -> p` recovers (3.1).  Thus there is no remaining
local deformation-theoretic obstruction to replacing the theta residual by
a variable residual.

The missing arrow is arithmetic and geometric: construct a canonical map
from this formal residual coordinate to the integral framed-period ring
which sends

\[
 \mu\longmapsto\mu_{\exp}=c\mathbin{\cdot}H                  \tag{6.2}
\]

in the complex realization and preserves the finite lattices.  Without that
map, (6.1) is only a universal algebraic deformation of the observed theta
extension, not a theta--exponential extension.

## 7. The corrected uniform target

For a general comparison torsion module `J_Q`, the required exponential
coupling is no longer an unspecified scalar Toda operation.  At every local
defect-one chart it must give a class

\[
 \epsilon_{Q,p}\in
 \operatorname {Ext}^1_A(P_{\exp},J_Q),                        \tag{7.1}
\]

whose reduction is a primitive vector on at least one comparison direction.
The local finite test is then:

1. compute the saturated residual quotient `P_exp`;
2. compute the extension vector in `J_Q/(mu_exp)J_Q`;
3. verify that its coordinates generate the unit ideal; and
4. retain the resulting filtration, since `Fitt_0` alone cannot distinguish
   it from the split module.

The `41` and `59` calculations prove this pattern for theta-internal
residuals after fixed-fibre specialization.  They do not construct
`P_exp`, identify `mu_exp=c dot H`, or show that the primitive vectors arise
from one adelic framed-period class.  Those are now the exact remaining
arithmetic assertions.

Note 511 adds an essential support qualification: even if such primitive
classes are made adically compatible at a fixed prime, their middle modules
have support `V(p) union V(mu_exp)`. On an ordinary regular base no power of
`mu_exp` annihilates them. On Note 510's free PD base a fixed `p` is killed
by `mu_exp^(p+1)`, but there is no exponent uniform over unbounded `p`. They
can carry the arithmetic extension slope, but cannot themselves serve as
Note 506's cross-prime uniformly residual-supported coherent module.
