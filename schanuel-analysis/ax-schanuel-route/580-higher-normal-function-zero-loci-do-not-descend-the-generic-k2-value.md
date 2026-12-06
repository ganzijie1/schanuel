# Higher normal-function zero loci do not descend the generic K2 value

## Status

`STRICT TYPE BARRIER / MINIMAL ARITHMETIC UPGRADE`.
The field-of-definition route proposed in Note 579 has no existing theorem
that applies directly to the mixed symbols of Note 577. The strongest
published theorems for admissible normal functions give algebraicity over
`C`, not descent to `Qbar`. Arithmetic descent is known for normal functions
coming from ordinary algebraically trivial cycles. A recent preprint states
a higher-Chow analogue when a relative higher cycle has a vanishing etale
Abel--Jacobi value at a closed arithmetic point.

The Note 577 class satisfies none of these arithmetic value hypotheses as
currently constructed. It is a global `K_2` symbol on the affine base curve,
and its displayed identity is an identity of regulator one-form
representatives. The selected condition `R_ij(b_0)=0` is only the vanishing
of their infinitesimal coefficient. It is not the splitting of a mixed Hodge
extension, and still less the vanishing of an etale Abel--Jacobi class.

## 1. Three different theorem classes

### 1.1 Ordinary algebraically trivial cycles

Let `f:X->S` be a smooth projective family over a field `F subset C` and let
`Z` be a family of fiberwise algebraically trivial ordinary cycles. The
theorem of Achter--Casalaina-Martin--Vial makes the associated Abel--Jacobi
normal function an algebraic morphism defined over `F`. Its zero locus is
therefore defined over `F`.

This is the arithmetic theorem used conditionally in Note 579. It is stronger
than general normal-function algebraicity because algebraic triviality puts
the Abel--Jacobi values in an algebraic abelian scheme. A higher Chow class in
`CH^2(-,2)`, or a Milnor `K_2` symbol on an open curve, is not an ordinary
algebraically trivial cycle.

### 1.2 Admissible variations of mixed Hodge structure

For an admissible normal function, viewed as an admissible extension

\[
             0\longrightarrow\mathcal H\longrightarrow\mathcal V
              \longrightarrow\mathbb Z(0)\longrightarrow0,       \tag{1.1}
\]

Brosnan--Pearlstein prove that its value-zero locus is algebraic over `C`.
The definable-period-map theorem of Bakker--Brunebarbe--Klingler--Tsimerman
gives another route to the same complex algebraicity. Neither theorem gives
descent to the field of definition of `S`.

This distinction is decisive on a curve. For every complex point `b`, the
singleton `{b}` is a closed algebraic subset over `C`. Thus complex
algebraicity is fully compatible with an isolated zero at the
`Qbar`-generic point `b_0`.

Saito's spread theorem adds a field statement, but with a point hypothesis:
an irreducible component of a zero locus is defined over an algebraically
closed subfield `k subset C` of finite transcendence degree if that component
has a `k`-rational point. Applying it to `b_0` only permits
`k=Qbar(b_0)^alg`; this is tautological and gives no descent to `Qbar`.

### 1.3 Relative higher Chow cycles

Kerr--Lewis--Muller-Stach construct the regulator from higher Chow groups to
Deligne homology, including explicit current representatives. This types a
genuine higher-cycle Abel--Jacobi value once a relative higher cycle and its
fiberwise homological triviality have been supplied. It does not by itself
give a number-field theorem for its zero locus.

Bouali's 2023 preprint states the closest arithmetic result. For a smooth
projective morphism `f:X->S` over a field `k` of finite type over `Q`, and a
flat relative higher cycle

\[
                    Z\in Z^d(X,n)^{f,\partial=0}_{f,hom},          \tag{1.2}
\]

it compares the complex and `p`-adic etale Abel--Jacobi maps. Its Corollary
2(ii) states that the complex normal-function zero locus is defined over
`kbar` if the etale normal-function zero locus is nonempty. This is a
preprint claim, not a replacement for the published ordinary-cycle theorem;
even taken at face value, its hypotheses are not present in Note 577.

## 2. The mixed symbol is not yet a family normal function

On the affine cofactor curve `U'`, Note 577 constructs

\[
 \Xi_{ij}=\frac12\bigl(\{Y_i,Z_j\}-\{Y_j,Z_i\}\bigr)
              \in K_2(U')\otimes\mathbb Q                         \tag{2.1}
\]

and, after an exact and an algebraic correction, obtains locally

\[
                         D_{ij}+C_{ij}=-R_{ij}\nu.                 \tag{2.2}
\]

There are three separate type failures.

First, (2.1) is one motivic class on the total base curve. Restricting it
fiberwise along the identity family `U'->U'` does not produce the desired
normal function: the fibers are points, while the varying logarithmic
regulator in (2.2) is global cohomology of the open curve. A relative cycle
on a nontrivial smooth projective family over `U'` has not been constructed.

Second, the tame-symbol boundary of (2.1) is part of its arithmetic content.
Compactifying the curve does not automatically turn it into a closed flat
higher cycle on a smooth projective family. The required cubical closure,
fiberwise homological triviality, and admissibility at the boundary are extra
conditions.

Third, `C_ij=(V_iA_j-V_jA_i)nu` is presently an algebraic one-form correction,
not a regulator of a cycle in the same motivic complex. Until Gate AC is
proved, the corrected left side of (2.2) is not the realization of a single
arithmetic motivic class.

## 3. Infinitesimal zero is not value zero

Suppose, beyond the current construction, that a normal function `N_Xi` and a
local lift `s` had been produced. Equation (2.2) would at most identify a
component of its covariant derivative:

\[
                         \Phi(\nabla s)=-R_{ij}\nu.                \tag{3.1}
\]

At `b_0`, Note 564 gives a simple coefficient zero

\[
                         R_{ij}(b_0)=0,\qquad R'_{ij}(b_0)\ne0.    \tag{3.2}
\]

This says that one infinitesimal invariant vanishes. The arithmetic
zero-locus theorems require instead

\[
                         \mathcal N_\Xi(b_0)=0                    \tag{3.3}
\]

in the appropriate intermediate Jacobian or Deligne-cohomology quotient.
A nonzero section may have zero derivative. Exact regulator terms and a
choice of integration constant change a lift without canonically forcing
(3.3). Normalizing the primitive to vanish at `b_0` uses the transcendental
endpoint itself and supplies no descended arithmetic class.

Consequently, neither complex zero-locus algebraicity nor the etale comparison
can be invoked from (3.2).

## 4. Why the etale theorem still does not select b0

Even if (2.1) were replaced by a relative higher cycle as in (1.2), Bouali's
arithmetic trigger is a nonempty etale zero locus. That locus is defined via
the etale Abel--Jacobi classes at arithmetic scheme points. Note 577 supplies
only a complex branch-framed differential zero at a `Qbar`-generic complex
point. It gives no vanishing etale class at any closed point of the base.

The logical directions therefore do not match:

\[
 \text{etale value zero at an arithmetic point}
 \Longrightarrow
 \text{complex value zero and field descent},                     \tag{4.1}
\]

whereas Note 577 currently has only

\[
 \text{one complex infinitesimal coefficient zero at }b_0.       \tag{4.2}
\]

There is no theorem reversing (4.1), and (4.2) is weaker even than its
complex conclusion.

## 5. Minimal upgrade that would close the branch

The following four hypotheses are sufficient and isolate the missing work.

1. **Relative motivic typing.** Construct over a number field `F` a smooth
   projective family `f:X->B` and a flat relative higher cycle
   `Z in Z^d(X,n)^{f,partial=0}_{f,hom}` whose complex regulator contains the
   mixed symbol and the correction of Note 577 as one class.

2. **Admissible value realization.** Prove that this class defines an
   admissible integral graded-polarized VMHS extension `N_Z`, including the
   required boundary behavior on the chosen open of `B`.

3. **Value identification.** Construct an arithmetic morphism of the
   Jacobian/Deligne target such that

   \[
          \mathcal N_Z(b)=0\quad\Longleftrightarrow\quad R_{ij}(b)=0, \tag{5.1}
   \]

   or at least such that `R_ij(b_0)=0` forces `N_Z(b_0)=0` and identical
   vanishing of `N_Z` forces identical vanishing of `R_ij`. This must control
   periods, exact terms, and integration constants; (3.1) is insufficient.

4. **Arithmetic descent trigger.** Supply either an ordinary
   algebraically-trivial-cycle realization to use the published
   Achter--Casalaina-Martin--Vial theorem, or a compatible etale realization
   with a proved etale Abel--Jacobi zero at an arithmetic point to invoke the
   higher-cycle preprint theorem. Alternatively, prove directly that the
   entire value-zero scheme is Galois invariant over `F`.

Under these hypotheses, the zero locus is defined over `Qbar`. Since it
contains the `Qbar`-generic point `b_0` of the irreducible curve `B`, it is all
of `B`. The value identification then makes `R_ij` vanish identically,
contradicting the simple zero (3.2).

## 6. Strict no-go

No combination of the following facts suffices:

* the symbol `Xi_ij` is written using algebraic functions;
* its regulator representative is a logarithmic one-form;
* the resulting infinitesimal coefficient vanishes at `b_0`;
* a hypothetical associated normal function is admissible; or
* its zero locus is algebraic over `C`.

These facts provide neither a value zero nor a `Qbar`-defined zero scheme.
Therefore it is invalid to infer that `{b_0}` descends to `Qbar`, and invalid
to derive the generic-point contradiction of Note 579 from Note 577 as it
stands.

This no-go is theorem-level, not merely a missing citation: a singleton at a
transcendental complex point already satisfies the conclusion of complex
algebraicity, while Saito's field theorem explicitly needs a rational point
over the proposed field. The missing arithmetic value hypothesis cannot be
recovered from an infinitesimal identity.

## 7. Verdict

`EXCLUDED`: direct application of the published admissible-normal-function
zero-locus theorem to `R_ij(b_0)=0`.

`EXCLUDED`: direct application of the ordinary algebraically-trivial-cycle
descent theorem to the mixed `K_2` symbol.

`NOT YET APPLICABLE`: the higher-Chow etale comparison preprint. It requires
a flat relative higher cycle on a smooth projective family and a nonempty
etale value-zero locus; Note 577 supplies neither.

`SUFFICIENT TARGET`: relative motivic typing + admissible value realization +
the value equivalence (5.1) + an ordinary-cycle or etale arithmetic descent
trigger. Any successful construction meeting these four conditions closes
the ternary non-big branch immediately.
