# GAGA and Fitting base change do not horizontalize the theta length

## Status

`CONDITIONAL TRANSFER THEOREM / NO-GO / OPEN COMPARISON`.  Fitting ideals
commute with arbitrary base change.  Rees algebras commute with flat base
change.  Formal GAGA and derived GAGA effectivize coherent or perfect objects
under their properness and same-base hypotheses.  None of these statements
turns a vertical `p`-adic length into a complex formal length.

There is one rigorous positive transfer mechanism: the theta-side and
complex-side intersections must be fibres of a common **horizontal finite
flat** object over a connected arithmetic base, and an integral filtered
comparison must identify the measured theta length with the rank of that
object.  The present primitive theta/Yoneda module is not flat over the
arithmetic base; its length is carried by `p`-power torsion.  The Katz and
syntomic perfect complexes are currently defined only on the `p`-adic side
and no comparison realizes the selected exponential circuit frame.

Thus the horizontal adic Fitting transfer of Note 527 is not a consequence
of any general Rees, Fitting, GAGA, or p-adic Hodge theorem.  It requires a
new integral horizontalization theorem.

## 1. What Fitting base change actually proves

For a finite presentation `M` over a ring `A` and any map `A -> B`,

\[
 \operatorname {Fitt}_i(M\otimes_A B)
 =\operatorname {Fitt}_i(M)B.                               \tag{1.1}
\]

This follows by base-changing a presentation matrix: its minors map to the
minors of the base-changed matrix.  No flatness is needed.

Equation (1.1) is an identity of ideals.  It contains no assertion that

\[
 \operatorname {length}_{A_{\mathfrak p}}M_{\mathfrak p}
 =\operatorname {length}_{B_{\mathfrak q}}(M\otimes B)_{\mathfrak q}. \tag{1.2}
\]

Lengths in (1.2) use different local rings and need not even both be finite.
Base change may make a Fitting generator a unit and annihilate the module.
That is exactly what happens to a vertical factor `p` on a complex fibre.

Higher Fitting ideals retain the cyclic-versus-split fingerprint once a
module has been transported.  They do not construct the transport and do
not distinguish horizontal from vertical contributions before a common
base is supplied.

## 2. Rees constructions have the same limitation

For an ideal `I subset A`, put

\[
 \mathcal R_A(I)=\bigoplus_{n\ge0}I^nt^n.                   \tag{2.1}
\]

If `A -> B` is flat, then exactness gives

\[
 I^n\otimes_A B\simeq I^nB=(IB)^n,
\]

and hence

\[
 \mathcal R_A(I)\otimes_A B\simeq\mathcal R_B(IB).          \tag{2.2}
\]

Under nonflat base change this can fail.  Take `A=Z`, `I=(p)`, and
`B=F_p`.  The degree-one part `pZ tensor F_p=pZ/p^2Z` is nonzero, whereas
`IB=0` and the degree-one part of `R_B(IB)` is zero.

Flat complex base change does not help the theta length.  Under
`Z -> C`, the ideal `(p)` becomes the unit ideal, so (2.2) correctly turns
its Rees algebra into the Rees algebra of `C`.  The blow-up carries no
vertical `p`-support.  Rees compatibility preserves a horizontal ideal that
already exists; it cannot convert a vertical divisor into one.

Associated graded and normal-cone constructions have the same typing rule.
They may be transported along a suitable common model, but there is no
canonical map from the `59`-adic weight completion to the completion of the
selected complex circuit germ.

## 3. Formal and derived GAGA do not change the base

Grothendieck existence says that for a proper scheme over a Noetherian ring
complete along one ideal, compatible coherent sheaves on its adic
thickenings algebraize to a coherent sheaf on that same proper scheme.
Complex GAGA and its derived versions compare algebraic and analytic
coherent or perfect objects after analytification over `C`.

These theorems require the object and its compatible truncations before they
can be applied.  They do not:

1. descend an arbitrary Katz--Iwasawa complex over `Z_59[[s]]` to a
   finite-type global arithmetic model;
2. identify the `59`-adic weight variable with the maximal-ideal variables
   of the complex circuit;
3. carry a selected rapid-decay/period matrix coefficient through an
   unspecified realization functor; or
4. preserve torsion lengths between different fibres.

Derived GAGA does not alter this conclusion.  A perfect complex can become
acyclic after a base change that makes its differential a unit.  Derived
tensor product records the correct disappearance; it does not replace the
lost vertical cohomology by horizontal cohomology.

## 4. Three exact counterexamples

### 4.1 Pure vertical length

Let `A=Z_(p)` and `M_e=A/(p^e)`.  Then

\[
 \operatorname {length}_A M_e=e,\qquad
 \operatorname {Fitt}_0(M_e)=(p^e).                         \tag{4.1}
\]

After the flat base change `A -> C`, `p` is a unit and

\[
 M_e\otimes_A\mathbf C=0,qquad
 \operatorname {Fitt}_0(0)=\mathbf C.                       \tag{4.2}
\]

Thus unbounded arithmetic length becomes zero complex length while Fitting
base change remains perfectly valid.

### 4.2 The primitive `p*mu` model

Let

\[
 A=\mathbf Z_{(p)}[\mu]_{(p,\mu)},\qquad
 M_e=A/(p^e\mu).                                             \tag{4.3}
\]

At the height-one prime `(p)`, `mu` is a unit and the localized module has
length `e`.  On the complex germ at `mu=0`, however,

\[
 M_e\widehat\otimes_A\mathbf C[[\mu]]
 \simeq\mathbf C[[\mu]]/(\mu),                              \tag{4.4}
\]

which has length one independently of `e`.  This is the exact local model
of the obstruction: the horizontal residual survives, but every extra
`p`-adic digit was vertical and disappears.

### 4.3 A perfect complex

The two-term perfect complex

\[
 C_e=[A\xrightarrow{p^e}A]                                  \tag{4.5}
\]

has torsion cohomology of length `e` over `Z_(p)`.  Its complex base change
is contractible because `p^e` is invertible.  Hence perfectness, determinant
functoriality, and derived base change do not provide the desired transfer.

These examples rule out any theorem whose hypotheses mention only
perfectness, coherent Fitting ideals, Rees compatibility, or GAGA
effectivity.

## 5. The positive theorem that would suffice

The correct conservation theorem is horizontal.

### Theorem 5.1 (finite-flat horizontal transfer)

Let `S` be a connected Noetherian arithmetic scheme, flat over an open
subscheme of `Spec Z`, with a closed point `s_p` of residue characteristic
`p` and a complex geometric point `s_infinity`.  For every `N`, suppose:

1. `R_(S,N)` is a finite-type `S`-algebra whose fibres, after the declared
   completions, are the `N`th circuit truncations;
2. `H_(S,N)` is a finitely presented `R_(S,N)`-module, compatible under
   truncation, and `I_(S,N)` is one global residual ideal;
3. with `J_(S,N)=Fitt_0(H_(S,N))`, the quotient

\[
 Q_N=R_{S,N}/(J_{S,N}+I_{S,N})                              \tag{5.1}
\]

is finite locally free over `S` of rank `L_N`; and
4. an integral filtered comparison identifies the horizontal theta
   intersection at `s_p` with `Q_N tensor k(s_p)`, including every lattice
   cone, and proves that the arithmetic lower bound is the fibre length
   `L_N`, not the valuation of a vertical factor.

Then

\[
 \operatorname {length}_{k(s_p)}Q_N\otimes k(s_p)
 =L_N
 =\operatorname {length}_{\mathbf C}Q_N\otimes k(s_\infty). \tag{5.2}
\]

If `L_N -> infinity` and the complex truncations are compatible, Note 527
produces a nonconstant residual formal arc.

### Proof

Fitting base change identifies the fibre ideals with the Fitting ideals of
the fibre modules.  Finite local freeness makes `Q_N` a vector bundle on the
connected base; its rank is locally constant and therefore equal to `L_N`
on both fibres.  Since each fibre is Artinian, vector-space dimension equals
scheme length, proving (5.2).  Compatibility in `N` gives one complex
coherent formal ideal, so Note 527 applies.

The same proof has a derived version if the derived intersection is perfect
over `S`, its pushforward is a finite locally free complex, and its fibre
Euler characteristic is represented by an actual degree-zero finite-flat
module.  Euler characteristics alone are insufficient for the positive
colength required by Note 527 because cohomology in adjacent degrees can
cancel.

## 6. Why the theorem is almost the missing result itself

Hypothesis 4 of Theorem 5.1 is not supplied by Fitting or GAGA theory.  It
requires a filtered integral realization over a common arithmetic base and
must prove that the theta contribution is horizontal.  The counterexamples
show that this cannot be omitted.

There is a useful converse diagnostic.  If the measured `p`-adic length is
supported at the vertical prime `(p)`, then no finite-flat `Q_N` can realize
it: over this `Z`-flat base a finite-flat object has no `p`-torsion.
Therefore a successful
comparison must first transform the arithmetic estimate into multiplicity
of a horizontal ideal, not merely carry the module to another realization.
This transformation is precisely the sought regulator content.

In intersection-theoretic language, conservation of number applies to a
proper flat family of zero-dimensional horizontal intersections.  A
vertical Cartier divisor contributes only to special fibres and is not
conserved at the complex fibre.  Calling both contributions a determinant
length does not make them deformation equivalent.

## 7. Audit of the present theta/Katz system

The current ingredients fail the hypotheses at identifiable places.

1. The Katz matrix of Note 521 lives over a `59`-adic Iwasawa algebra.  No
   finite-type connected arithmetic base carrying both it and the selected
   complex exponential frame has been constructed.
2. The conditional module of Note 524 is `A/(59D)`.  Its vertical component
   `V(59)` carries the arithmetic factor; after complex base change 59 is a
   unit and only `V(D)` remains.
3. The primitive Yoneda filtration distinguishes `A/(59D)` from the split
   module, but neither extension is flat over the arithmetic base.
4. Syntomic and p-adic Hodge comparisons compare p-adic realizations over
   period rings, often only after an element such as `p` or `xi` is inverted.
   They do not supply the selected Betti/rapid-decay frame or preserve the
   integral `59`-torsion length on a complex fibre.
5. Formal GAGA could effectivize compatible circuit-side modules once they
   exist on a proper common model.  It cannot manufacture them from the
   Katz complex or prove the horizontal identification in Theorem 5.1(4).

Consequently the present system does not yield compatible ideals `J_N` in
the complex circuit ring.  Even proving the genuine Katz Hensel branch and
the primitive Ext class would not change this conclusion.

## 8. The irreducible missing proposition

The horizontal adic Fitting transfer can now be stated in its strongest
honest form.

### Target 8.1 (integral horizontalization and conservation)

Construct a common arithmetic filtered perfect complex whose `59`-adic
realization contains the primitive Katz/theta class and whose complex
realization contains the framed minimal-circuit residual.  After quotienting
the vertical torsion, construct compatible horizontal intersection modules
`Q_N` such that:

1. `Q_N` is finite flat over a connected arithmetic base;
2. its `59`-adic fibre length is bounded below by the theta estimate through
   an explicit integral filtered comparison, not a rational determinant
   equality;
3. its complex fibre is
   `R_N/(Fitt_0(H_N)+I_exp,N)`; and
4. these identifications commute with `N -> N-1`.

Theorem 5.1 would then prove Note 527's horizontal Fitting transfer.  No
currently cited Rees, GAGA, syntomic, Katz, or p-adic Hodge theorem supplies
Target 8.1.  The vertical counterexample (4.3) shows that a theorem omitting
finite flatness or the horizontal comparison would be false.

## 9. Verdict

There is no general route

```text
p-adic Fitting length -> derived/formal GAGA -> complex formal length.
```

The valid route is

```text
one common arithmetic object
 -> integral filtered horizontal comparison
 -> finite-flat zero-dimensional intersection
 -> conservation of fibre length
 -> compatible complex Fitting ideals.
```

The first two arrows are absent.  In particular, the present arithmetic
length is vertical and the complex minimal-circuit length is horizontal.
General base-change theorems faithfully expose that mismatch; they do not
repair it.

## Primary references and imported scope

- The Stacks Project, Section 15.8, tag `07Z6`: Fitting ideals commute with
  arbitrary base change.  Imported for (1.1), not for length preservation.
- The Stacks Project, Sections 30.24--30.25, tags `087V` and `0886`:
  Grothendieck existence for coherent formal modules on proper schemes over
  one complete Noetherian base.  Imported for same-base effectivity only.
- Jack Hall, *GAGA theorems*, Journal de Mathematiques Pures et Appliquees
  175 (2023), 109--142, arXiv:1804.01976: unified proper GAGA criteria.
  Imported scope does not compare arithmetic fibres or their torsion lengths.
- Mauro Porta, *Derived complex analytic geometry I: GAGA theorems*,
  arXiv:1506.09042: derived analytification and GAGA over the complex base.
  Imported scope does not construct a complex realization of a p-adic
  integral lattice.
- Bhargav Bhatt, Matthew Morrow, and Peter Scholze, *Integral p-adic Hodge
  theory*, Publ. Math. IHES 128 (2018), 219--397,
  arXiv:1602.03148: integral p-adic comparison through `A_inf` and its
  specializations.  Imported only to delimit the p-adic comparison scope;
  it does not provide a selected complex rapid-decay frame or transport a
  vertical Fitting length to a complex local intersection.
