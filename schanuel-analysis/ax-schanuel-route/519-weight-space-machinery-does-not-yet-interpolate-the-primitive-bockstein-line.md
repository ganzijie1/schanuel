# Weight-space machinery does not yet interpolate the primitive Bockstein line

## Status

`LITERATURE AUDIT / CONDITIONAL THEOREM / OPEN TARGET`.  Hida theory gives
finite free ordinary modules over an Iwasawa weight algebra.  Katz gives an
integral theta derivation on the ordinary Igusa tower and a canonical
unit-root splitting there.  Coleman--Buzzard theory gives Fredholm series,
finite-projective slope summands, and coherent generalized-eigenspace
sheaves over spectral varieties.  These are exactly the ambient tools one
would use to interpolate Round 29.

None of the cited theorems, however, constructs the specific **divided
Hasse--Bockstein comparison matrix**, fixes its higher Cartier gauge, or
selects its primitive Yoneda line across weights.  Therefore the two simple
roots at `Q=7,p=59` are rigorous roots of a finite-field interpolation, but
are not yet Hensel data on the Katz weight disc.  A precise local theorem
below shows that one fixed analytic comparison matrix would suffice.

## 1. What Round 29 does and does not define

For a fixed Teichmuller component, write weights as

\[
 K=K_0+(p-1)j,\qquad j\in\mathbf Z_p.                       \tag{1.1}
\]

Round 29 computes integral matrices `B_j` at every `j in F_p` and
interpolates the function

\[
 F(j)=\det(B_j)/p\pmod p.                                   \tag{1.2}
\]

For `Q=7,p=59`, the two roots have derivatives `11` and `39`, both units.
This proves that the degree-`<p` polynomial representing the finite
function (1.2) has simple roots.

Every function on `F_p` has such a polynomial representative.  Thus (1.2)
alone does not define an integral analytic function on the weight disc, and its derivative need not
be the reduction of the derivative of a fixed analytic determinant.  To
invoke analytic Hensel one must first construct

\[
 B(j)\in M_n(\Lambda_{\rm an}),                             \tag{1.3}
\]

where `Lambda_an` is an integral Tate/Iwasawa algebra on the chosen weight
disc, and whose specializations use one fixed integral lattice and one fixed
Hasse--Cartier normalization.  Fibrewise Smith forms do not determine
(1.3): a weight-dependent integral basis can preserve every Smith form and
change the divided determinant on later Bockstein pages.

The corrected same-disc test in Note 517 is decisive here.  In the raw
recurrence gauge, matrices at weights represented by `s` and `s+p` are not
congruent modulo `p`.  Specializations of one matrix over the integral
Tate/Iwasawa weight algebra at two congruent arguments would be congruent
modulo `p`.  Hence the raw
recurrence matrices cannot themselves be the specializations of (1.3).
The numbers `11,39` are derivatives in the finite interpolation gauge, not
Katz-disc derivatives.  By Note 520 the failed congruence excludes every
integral analytic invertible left/right gauge.  One must instead reconstruct
the matrix directly in a Katz/Eisenstein--Iwasawa lattice or use a declared
noninvertible elementary modification with its torsion cone retained, and
then recompute the derivatives.

There is also a terminology boundary.  A simple zero of a one-variable
function `D(j)` gives one isolated `p`-adic weight.  A **branch** over weight
space normally means a graph in a space with another coordinate, for
example a Fredholm zero `P(j,T)=0` with `partial P/partial T` a unit.

## 2. Hida theory: coherent ordinary families, but not the theta line

Let `Lambda_H=O[[1+pZ_p]]`.  Hida's Theorem 3.1 in *Iwasawa modules
attached to congruences of cusp forms* proves, for `p>=5`, that the ordinary
universal Hecke algebras are finite free over `Lambda_H`; Corollary 3.2 is
the weight-control specialization.  Hence ordinary eigensystems and their
congruence modules genuinely vary coherently across weights.

This does not automatically contain the Round 29 defect.  On
`q`-expansions,

\[
 \theta=q\frac d{dq},\qquad U_p\theta=p\theta U_p.           \tag{2.1}
\]

If `f` is ordinary, its `U_p` eigenvalue is a unit; `theta f`, when nonzero,
has its slope shifted by one.  Thus theta does not preserve the ordinary
Hida summand.  The finite free ordinary Hecke algebra cannot by itself
supply a theta-stable primitive defect line.

Hida's congruence module is nevertheless a useful model for what is
missing: after localizing at a component it gives a finite torsion
`Lambda_H`-module measuring congruences.  To apply it here one would have to
identify the Round 29 comparison cokernel with a quotient of one such
module and prove compatibility with (2.1).  No cited control theorem makes
that identification.

## 3. Katz: theta and Hasse transitions stop at the integral gauge

Katz constructs the Hasse invariant

\[
 A\in H^0(X_{\mathbf F_p},\omega^{p-1}),qquad A(q)=1,       \tag{3.1}
\]

and uses it to compare weights modulo `p-1`.  On the ordinary locus `A` is
invertible, so multiplication by `A` identifies the relevant reductions.
Globally its cokernel is supported on the supersingular divisor.  This is a
coherent weight-transition object, but it is not generally a rank-one
primitive cokernel and it lives first in characteristic `p`.

An integral lift `H` with `H mod p=A` is not unique: replacing it by
`H+pG` preserves (3.1) but changes a divided row such as

\[
 \frac{E-H^m}{p}                                            \tag{3.2}
\]

by an integral, weight-dependent term.  Higher divided pages require still
more Cartier/Witt corrections.  The mod-`p` Hasse transition therefore
does not determine the Round 29 matrix over `Lambda`.

Katz's 1976 paper gives more structure on the ordinary Igusa tower.  In
Section 5.7, Frobenius gives the unique unit-root splitting

\[
 H^1_{\mathrm{dR}}=\omega\oplus U,                          \tag{3.3}
\]

and Lemma 5.8.1 constructs the integral derivation whose `q`-expansion is
`q d/dq`; formula 5.8.3 records its weight-two covariance.  This makes the
Gauss--Manin/Cartier gauge canonical **on that ordinary trivialized
tower**.  It does not extend as an integral splitting through the
supersingular divisor, nor does it identify the packet-evaluation lattice
and successive Bockstein quotients used in Round 29.

The exact positive conclusion is therefore limited:

* Katz theory can interpolate the entries if they are first expressed as
  moments of one bounded Katz measure or as operations on one fixed Igusa
  module.
* It does not prove that the ad hoc divided matrices at the sampled weights
  are those specializations, and it does not select their kernel vector.

This is the missing Kummer-congruence test, not a consequence of matching
the first `p` values.

## 4. Coleman--Buzzard: what a Fredholm simple root really gives

Coleman constructs a Banach module of overconvergent forms over an affinoid
weight disc and a completely continuous `U_p` operator.  Its Fredholm
determinant

\[
 P_U(\kappa,T)=\det(1-TU_p)                                 \tag{4.1}
\]

commutes with contractive base change.  Theorem A4.3 gives a Riesz
decomposition when (4.1) has a coprime polynomial factor; Proposition A5.8
gives an admissible cover of the Fredholm zero locus by pieces finite over
the weight disc.

Buzzard's Proposition 3.2 and Theorem 3.3 sharpen the local statement: a
zero of order `h`, or a degree-`h` slope factor, cuts out a projective
rank-`h` summand.  Theorem 4.6 supplies the canonical finite cover used by
the eigenvariety machine.  The Hecke algebra acting on that summand gives a
finite eigenvariety and a coherent generalized-eigenspace sheaf.

Consequently, if `P_U(kappa_0,T_0)=0` and

\[
 \frac{\partial P_U}{\partial T}(\kappa_0,T_0)\ne0,          \tag{4.2}
\]

rigid analytic implicit-function/Hensel theory produces a unique local
spectral graph `T=T(kappa)`.  If the corresponding Riesz factor has degree
one, its finite-projective summand is a line.  These are genuine analytic
families.

Three cautions are essential.

1. Smoothness of the Fredholm hypersurface does not alone make the full
   Hecke eigensheaf a line; multiplicity one or local freeness of its fibre
   is also required.
2. A simple zero in the **weight** variable of (1.2) is not condition
   (4.2).  It gives an isolated weight unless an additional spectral or
   geometric parameter is present.
3. The Fredholm determinant sees the `U_p` spectrum.  Round 29 uses the
   determinant of a divided Hasse--Bockstein packet matrix.  No theorem
   identifies those two determinants or their coherent cokernel sheaves.

Thus an eigencurve can provide the ambient weight family, but importing its
simple-root line without constructing a comparison map would be a type
error.

## 5. The exact coherent line theorem needed by Round 29

The desired upgrade is elementary once the missing analytic matrix exists.

### Theorem 5.1 (analytic primitive normal form)

Let

\[
 R=\mathbf Z_p[[w]],\qquad B(w)\in M_n(R).                  \tag{5.1}
\]

Assume:

1. some `(n-1)`-minor of `B` is a unit in `R`;
2. `det B=pD(w)` up to a unit, for one `D in R`;
3. for some `a in F_p`, `D(a)=0 mod p` and `D'(a) in F_p^x`.

Then:

1. there is a unique `alpha in Z_p`, `alpha=a mod p`, with
   `D(alpha)=0`;
2. after invertible row and column operations over the local ring at
   `(p,w-alpha)`,

\[
 B\sim\operatorname {diag}(1,\ldots,1,pD);                  \tag{5.2}
\]

3. its coherent cokernel is

\[
 M=\operatorname {coker}B\simeq R/(pD);                    \tag{5.3}
\]

4. since `(p,D)` is a regular sequence, (5.3) is the primitive extension

\[
 0\longrightarrow R/(p)\xrightarrow{D}R/(pD)
 \longrightarrow R/(D)\longrightarrow0.                   \tag{5.4}
\]

### Proof

The unit derivative gives the unique root by Hensel's lemma and makes `D`
a local parameter transverse to `p`.  A unit `(n-1)`-minor permits Gaussian
elimination of a unit block of size `n-1`; the remaining entry is the
determinant up to a unit, proving (5.2)--(5.3).  Exactness of (5.4) and its
primitive Yoneda class are the regular-sequence calculation of Note 508.
`square`

The theorem also clarifies “kernel/cokernel line”.  The horizontal quotient
`R/(D)` is a line over the divisor `D=0`; it is not an invertible module on
the whole weight disc.  The middle object `R/(pD)` retains both the vertical
Hasse class and the horizontal Hensel divisor.

For the two `Q=7,p=59` roots, Round 29 verifies hypothesis 3 for its finite
interpolation and verifies the one-defect Smith pattern expected from
hypothesis 1 at the sampled fibres.  It has not constructed (5.1), so it
has not verified hypotheses 1--2 in one common analytic ring.

## 6. Higher Fitting ideals preserve more than a determinant

For a finitely presented module, ordinary Fitting ideals commute with
arbitrary base change (Stacks Project, More on Algebra, Lemma 15.8.4).  In
the normal form (5.3),

\[
 \operatorname {Fitt}_0(M)=(pD),\qquad
 \operatorname {Fitt}_1(M)=R.                              \tag{6.1}
\]

The split module has

\[
 M_{\rm split}=R/(p)\oplus R/(D),\qquad
 \operatorname {Fitt}_0(M_{\rm split})=(pD),\quad
 \operatorname {Fitt}_1(M_{\rm split})=(p,D).              \tag{6.2}
\]

Therefore a **full coherent cokernel plus its first Fitting ideal** does
distinguish the primitive extension and specializes correctly.  The
zeroth Fitting/Fredholm determinant alone does not.  Equivalently, the
Yoneda class is the connecting morphism `R/(D) -> R/(p)[1]` in the derived
category; retaining the filtered triangle preserves it, while passing to
its determinant or `K_0` class forgets it.

Derived eigenvariety constructions can retain a perfect slope complex
rather than only its Euler determinant.  This removes a formal obstacle,
but supplies no automatic identification with (5.4): one must still give a
filtered comparison morphism whose specialization is the Round 29
raw-to-Bockstein sequence.  Likewise, pseudocharacters and reducibility
ideals on eigenvarieties produce extension classes only after extra
multiplicity and local-ring hypotheses; they are not consequences of a
simple Fredholm root.

## 7. Precise verdict

The original literature supports the following statement and no stronger
one.

### Conditional conclusion

If a direct analytic reconstruction, or a torsion-controlled elementary
modification, produces one `B(w)` satisfying Theorem 5.1 and the
**recomputed Katz-disc derivative** is a unit, then the corresponding root
lifts uniquely to a `59`-adic weight, the coherent module is locally
`R/(59D)`, and its filtered cokernel gives an integral primitive Yoneda line
across weight.  The present values `11,39` would certify this only after the
comparison proves that the analytic reduction agrees with the finite
interpolation up to one fixed unit.  This is the rigorous analytic Hensel
upgrade available conditionally.

### Present boundary

Hida supplies ordinary coherence but theta leaves the ordinary summand.
Katz supplies theta, Hasse, and the unit-root gauge on the ordinary Igusa
tower but not the packet's higher divided comparison matrix.  Coleman and
Buzzard supply Fredholm/eigenvariety lines only for a specified compact
operator and do not identify that line with the Bockstein defect.  Round 29
therefore has not yet met the antecedent of the conditional conclusion.

The next finite-prime target is exact:

1. express every entry of `B_j` as a moment of one bounded Katz measure, or
   as a matrix coefficient of one finite-projective Coleman slope module;
2. prove global divisibility `det B in p Lambda` before dividing by `p`;
3. exhibit a unit complementary minor over `Lambda`, not only fibrewise;
4. retain `coker B`, its first Fitting ideal, and the exact sequence (5.4),
   rather than retaining only its determinant.

Completing these four items would turn the Round 29 simple roots into
genuine fixed-prime analytic lifts.  It would still leave Note 517's
theta-to-circuit regulator and the cross-prime/global problem open.

## Primary references and exact imported scope

- N. Katz, *p-adic properties of modular schemes and modular forms*, LNM
  350 (1973), 69--190: Hasse invariant, ordinary locus, and `p`-adic modular
  forms.  Imported only for the characteristic-`p`/ordinary weight
  transition, not for a higher Bockstein gauge.
- N. Katz, *p-adic interpolation of real analytic Eisenstein series*, Ann.
  of Math. 104 (1976), 459--571, Sections 5.7--5.8, especially Lemma 5.8.1
  and formula 5.8.3: unit-root splitting and the integral theta derivation
  on the ordinary trivialized tower.
- H. Hida, *Iwasawa modules attached to congruences of cusp forms*, Ann.
  Sci. ENS 19 (1986), 231--273, Theorem 3.1 and Corollary 3.2: finite
  freeness of ordinary Hecke algebras over `Lambda` and weight control.
- R. Coleman, *p-adic Banach spaces and families of modular forms*, Invent.
  Math. 127 (1997), 417--479, Theorem A4.3, Proposition A5.8, and Theorems
  B3.2--B3.3: Fredholm base change, Riesz factors, finite spectral pieces,
  and weight interpolation.
- K. Buzzard, *Eigenvarieties*, in *L-functions and Galois
  representations*, LMS Lecture Note Series 320 (2007), Sections 3--5,
  especially Proposition 3.2, Theorem 3.3, and Theorem 4.6: projective
  finite-slope summands and the eigenvariety machine.
- The Stacks Project, More on Algebra, Section 15.8, especially Lemma
  15.8.4: base-change compatibility of Fitting ideals.  This supports
  (6.1)--(6.2), not the existence of the interpolating module.
