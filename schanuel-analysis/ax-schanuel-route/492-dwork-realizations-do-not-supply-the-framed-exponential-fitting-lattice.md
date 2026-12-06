# Dwork realizations do not supply the framed exponential Fitting lattice

## Status

`IMPORTED`: Fresan--Jossen exponential motives have rational Betti, de Rham,
`D`-module, and `ell`-adic realizations; Dwork theory supplies a rank-one
overconvergent `F`-isocrystal and the kernel for arithmetic Fourier transform.
`THEOREM`: a rational isocrystal alone cannot canonically determine an
integral Fitting valuation.  `BARRIER`: none of these realization theorems
carries the framed complex coefficient `y exp(-x)-1` to the Katz measure ring.

## 1. The exact scope of exponential-motive realizations

For a regular function `f` on an algebraic variety, Fresan--Jossen attach the
exponential de Rham object

\[
 \mathcal E^f=(\mathcal O_X,d-df),                               \tag{1.1}
\]

with rapid-decay Betti realization and comparison periods of the form
`int exp(-f) omega`.  Their category is neutral Tannakian and `Q`-linear.
Their finite-place realization is `ell`-adic: after reduction it is expressed
using the Artin--Schreier sheaf and Fourier--Deligne transform

\[
 \operatorname {FT}_\psi(C)
 =Rp_{2*}\bigl(p_1^*C\mathbin\otimes\mathcal L_\psi(xy)\bigr).   \tag{1.2}
\]

This is a genuine arithmetic realization of the **object**, but its
coefficients are in an `ell`-adic field (`ell != p`).  It is not an integral
realization of a selected period coordinate.  In particular, the
Artin--Schreier trace is the finite-field additive character
`psi(Tr(x))`; it is not a finite-place value of the complex scalar `exp(-x)`.

The monograph constructs neither a crystalline realization nor a canonical
integral lattice in its realization spaces.  Thus it does not place the
matrix coefficient

\[
 F_i=y_i e^{-x_i}-1                                               \tag{1.3}
\]

in the same complete discrete valuation ring as the Katz measure of Note
487.

## 2. What the Dwork exponential actually realizes

Let `K` contain an element `pi` with `pi^(p-1)=-p`.  On the dagger affine
line the rank-one Dwork isocrystal `L` has a generator `e` with

\[
 \nabla e=\pi e\,dx,\qquad
 \Phi(e)=\exp\!\bigl(\pi(x-x^q)\bigr)e .                         \tag{2.1}
\]

Equivalently, its splitting function is

\[
 \theta_\pi(x)=\exp\!\bigl(\pi(x-x^p)\bigr).                    \tag{2.2}
\]

At Teichmuller points the appropriate Frobenius product gives an additive
character.  Huyghe's arithmetic Fourier transform uses precisely this Dwork
module as its kernel.  These theorems transfer exponential sums into
Frobenius traces and prove rational coherence of Fourier transforms.

They do **not** assert

\[
 \theta_\pi(\widetilde x)=e^{-x}.                                \tag{2.3}
\]

The left side encodes characteristic-`p` additive-character data, while the
right side is the selected archimedean period.  The connection is also scaled
by `pi`.  There is no compatible-system theorem identifying the two scalars
as realizations of one framed period.

Moreover `pi` is ramified, with `v_p(pi)=1/(p-1)`.  One may base-change an
ordinary Katz coefficient ring to include it, but base change merely puts two
unrelated objects over a common overring.  It does not turn
`y theta_pi(tilde x)-1` into (1.3), and the former need not vanish at the
selected complex exponential-graph point.

## 3. Rational isocrystals forget the Fitting valuation

An overconvergent `F`-isocrystal is defined over a fraction field in which
`p` is invertible.  The same is true of the coherent arithmetic `D`-modules
used by the Fourier transform.  This causes a formal obstruction, independent
of the geometry.

**Lemma (lattice-rescaling obstruction).**  Let `V` be a finite-dimensional
`K=Frac(O)`-vector space with Frobenius or connection data.  If `L subset V`
is a stable `O`-lattice, then `p^mL` defines the same rational object for every
integer `m`.  Fix an integral map from a source lattice whose image lies in a
rank-`r` target lattice `L`.  Replacing the target by the larger stable lattice
`p^(-m)L`, for `m >= 0`, multiplies its matrix by `p^m` and changes every top
Fitting valuation by `mr`.  Therefore the rational object has no canonical
integral Fitting valuation.

**Proof.**  Tensoring either lattice with `K` gives `V`, since `p` is a unit
in `K`; stability is unchanged by scalar rescaling.  If `(e_j)` is a basis of
`L`, then `(p^(-m)e_j)` is a basis of `p^(-m)L`.  The same target vector has
coordinates multiplied by `p^m`, so every rank-`r` minor is multiplied by
`p^(mr)`.  QED.

Consequently an integral model for the local Dwork kernel, even when one is
chosen, is not the missing answer.  Pushforward and Fourier transform are
proved in the rational overconvergent category; they do not canonically
transport a torsion-free lattice through all six operations.  Once `p` is
inverted, precisely the length that the proposed Fitting comparison must
measure has disappeared.

## 4. Rigidity does not restore the frame

Results such as Esnault--Groechenig's theorem associate `F`-isocrystals to
suitable rigid algebraic connections after reduction at sufficiently large
primes.  Their conclusion is again a rational `F`-isocrystal, not an integral
`F`-crystal with a canonical lattice.  More importantly, realization functors
act on objects and morphisms.  The residual (1.3) is a chosen pairing of a de
Rham vector `(y_i,-1)` with a Betti covector in
`E^{-x_i} direct-sum 1`; it is not itself a morphism in the Tannakian category.

Thus rigidity of the connection cannot by itself transport the selected
Betti/de Rham frame, its vanishing, or its first derivative to a p-adic
Fitting cone.

## 5. The only elementary same-ring specialization

There is a narrow local statement that should not be confused with a motivic
realization.  If `R` is p-adically complete and p-torsion-free and a **chosen
p-adic specialization** satisfies

\[
 v_p(x_i)>\frac1{p-1},                                           \tag{5.1}
\]

then the usual p-adic exponential converges and

\[
 y_i\exp_p(-x_i)-1\in R.                                        \tag{5.2}
\]

After base change, (5.2) can coexist with a specialized Katz measure in one
ring.  But the Schanuel point in this project is a selected complex
transcendental specialization; no p-adic specialization satisfying (5.1) is
given, and (5.2) is not a comparison theorem for exponential motives.

## 6. Refined target and verdict

The missing theorem must supply all of the following simultaneously:

1. an integral realization of the relative exponential object over a common
   arithmetic base;
2. a canonical lattice preserved by the relevant pushforwards;
3. compatible Betti/de Rham and p-adic frames carrying the **selected matrix
   coefficient** `F_i`, not only the exponential-motive object;
4. a comparison of that framed lattice with the Katz--Mahler lattice of Note
   487, before inverting `p`.

No theorem in exponential motives, Fourier--Deligne theory, Dwork
overconvergent isocrystals, rigid connections, or arithmetic Fourier transform
currently provides this package.  The theories are useful models for what a
finite-place exponential realization should resemble, but they do not produce
the Fitting bridge required after Notes 489--491.
