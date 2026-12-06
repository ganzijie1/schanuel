# The base K2 class has no nonzero fiberwise value

## Status

`PROVED DEGREE OBSTRUCTION / RELATIVE-SUSPENSION TARGET`.
The value-versus-infinitesimal warning of Note 579 is forced by Deligne
cohomological degree. The mixed symbols of Note 577 define regulator classes
on the cofactor curve, but the restriction of their **complex Deligne
realization** to a point is zero. The motivic symbol in `K_2(C)` need not be
zero. Consequently the Deligne regulator cannot itself be a nontrivial
pointwise normal function whose zero at `b_0` can descend arithmetically.

## 1. Degree of the mixed symbol

Let `U` be the affine cofactor curve after all zero and pole divisors have been
removed. A Milnor symbol

\[
                     \{f,g\}\in K_2^M(U)\otimes\mathbf Q
\]

has motivic degree

\[
 K_2^M(U)\simeq H_{\mathcal M}^2(U,\mathbf Z(2)),
\]

and its Beilinson regulator lies in

\[
 r_{\mathcal D}\{f,g\}\in H_{\mathcal D}^2(U,\mathbf Z(2)). \tag{1.1}
\]

The one-form

\[
          \log f\,d\log g-\log g\,d\log f                 \tag{1.2}
\]

is a local representative of (1.1). It is not the differential of a
canonically normalized scalar value on every fiber.

## 2. The Deligne restriction to a point is identically zero

For `p>=1`, Deligne cohomology of a point is computed by the two-term complex

\[
                     \mathbf Z(p)\longrightarrow\mathbf C.
\]

Hence

\[
 H_{\mathcal D}^1(\operatorname{Spec}\mathbf C,\mathbf Z(p))
       =\mathbf C/\mathbf Z(p),
 \qquad
 H_{\mathcal D}^q(\operatorname{Spec}\mathbf C,\mathbf Z(p))=0
       \quad(q\ge2).                                      \tag{2.1}
\]

In particular, for every complex point `i_b:{b}->U`,

\[
 i_b^*:H_{\mathcal D}^2(U,\mathbf Z(2))
       \longrightarrow H_{\mathcal D}^2(\{b\},\mathbf Z(2))=0. \tag{2.2}
\]

Apply (2.2) to

\[
 \Xi_{ij}=\tfrac12\bigl(\{Y_i,Z_j\}-\{Y_j,Z_i\}\bigr).
\]

Its Deligne regulator has no nonzero fiberwise value at `b`. This does not
assert that the motivic specialization
`{Y_i(b),Z_j(b)} in K_2^M(C)` is zero. Thus the desired
condition

\[
             \mathcal N_{\Xi}(b)=0
             \quad\Longleftrightarrow\quad R_{ij}(b)=0      \tag{2.3}
\]

cannot hold for the direct restriction of the base symbol: the left side is
identically true.

## 3. Why a path primitive does not repair the degree

On a simply connected analytic neighbourhood, one may choose a primitive of
(1.2). It is determined only up to an additive element of the appropriate
period quotient. Fixing its value requires a base point, a tangential base
point, or a trivialization of the regulator torsor.

If that datum is chosen at the selected `Qbar`-generic point `b_0`, arithmetic
descent has been inserted rather than proved. If it is chosen at an algebraic
boundary point, the value at `b_0` is a genuine iterated integral, but
`R(b_0)=0` says only that its derivative is zero. It does not say that the
iterated integral itself is zero.

Adding the exact correction `dF_ij/2` from Note 577 changes the local
trivialization. It cannot change (2.2), and therefore cannot manufacture a
canonical degree-one fiber value from the degree-two base class.

## 4. Ordinary correspondences still give zero

Let `T` be a regulator-compatible operation over `B` built from flat
pullback, cup product with a fixed relative algebraic cycle, proper pushforward,
or a proper algebraic correspondence for which base change holds. Functoriality
of the regulator and base change give

\[
 i_b^*r_{\mathcal D}(T\Xi)=T_b\bigl(i_b^*r_{\mathcal D}(\Xi)\bigr)=T_b(0)=0.
                                                               \tag{4.1}
\]

Consequently neither an external product with a fixed cycle nor an ordinary
`B`-linear correspondence creates a nonzero fiberwise Abel--Jacobi value.
Injectivity of the correspondence cannot help because its input realization
is already zero.

This statement does not cover a localization boundary, a non-flat excess
construction, relative cohomology, a chosen null-homotopy, or another
secondary operation which uses the base direction rather than factoring
through pointwise restriction.

## 5. A viable promotion must be genuinely relative or secondary

To obtain a genuine normal-function value, one needs a construction with
additional relative or secondary data, for example a nontrivial family

\[
                           \pi:X\longrightarrow B
\]

and a fiberwise homologically or algebraically trivial cycle whose
Abel--Jacobi class lies in an odd extension group. Schematically, the target
has the form

\[
 \Xi\quad\rightsquigarrow_{\rm secondary/relative}
 \operatorname{Ext}_{\mathrm{VMHS}/B}^1
       (\mathbf Z(0),\mathcal H),                           \tag{5.1}
\]

with all four additional properties:

1. it is defined over the number field of the circuit;
2. its fiberwise value, not merely its Gauss--Manin derivative, retains the
   coefficient `-R_ij`;
3. it has a canonical algebraic rigidification, independent of `b_0`; and
4. its zero section is covered by an arithmetic field-of-definition theorem.

The dashed arrow in (5.1) is not supplied by an ordinary correspondence.
It must extract global base-direction data or a canonically arithmetic
null-homotopy and prove independence from all analytic choices.

## 6. Consequence for the current route

The logarithmic-integrability bridge of Note 577 remains a correct identity
of regulator one-forms. Note 579's target NF-W cannot be obtained by
"evaluating the symbol at `b`": Deligne degree makes that evaluation zero.

The sharpened target is therefore a **genuinely relative or secondary
construction with arithmetic rigidification**. Relative suspension is one
candidate, not the only logical possibility. A successful construction must
explain exactly which operation changes the degree-two global regulator into
a nontrivial degree-one extension value and why its value-zero equation is
the primitive wedge equation rather than an integral of it.

## 7. Verdict

`PROVED`: the direct mixed `K_2` regulator on the cofactor curve has no
nonzero fiberwise Deligne value.

`EXCLUDED`: obtaining NF-W by pointwise restriction, by an exact correction,
or by choosing an integration constant at `b_0`.

`PROVED`: every ordinary regulator-compatible `B`-linear pull/cup/push
correspondence or fixed external product still has zero fiberwise Deligne
value.

`OPEN`: a number-field-defined relative or secondary operation satisfying
the four conditions in Section 5.
