# Symmetric Kummer towers give either the fixed simple ideal or Rees powers

## Status

`EXACT LOCAL ALGEBRA / FITTING CLASSIFICATION / KUMMER-TOWER NO-GO`. Note
567 places the ternary wedge residual in a genuine arithmetic Kummer
connection. This note asks whether symmetric powers, higher Fitting ideals,
`p`-curvature, or Kummer multiplication can turn that fact into the fixed
coherent cross-ideal required by Notes 503 and 531.

They cannot provide both fixed coherence and growing cross-length. In the
completed local ring of the cofactor curve, the residual is simple. Every
standard symmetric or Fitting construction therefore has one of two forms:

1. it isolates the fixed ideal of the simple residual, but its cross-colength
   is one; or
2. it records repeated copies or repeated residual degree, and its ideal is
   a positive power of the simple ideal, hence a Rees power.

Kummer multiplication adds only a scalar comparison factor. The intrinsic
`p`-curvature of the Kummer connection is algebraic and independent of the
selected residual; at the `Qbar`-generic selected point its minors are either
identically zero or local units. It cannot cut out the selected collision.

## 1. Simple local normal form

Let

\[
 A=\widehat{\mathcal O}_{B,b_0}^{\rm an}\simeq\mathbb C[[t]]
\]

be the completed analytic local ring of the cofactor base at the selected
point. Let `M=A^q` contain the Pluecker-coordinate vector of the wedge
residual

\[
                         r=R\in M.
\]

Note 564 proves

\[
                         I(r)=(r_1,\ldots,r_q)=(t).        \tag{1.1}
\]

Some coordinate of `r/t` is a unit. After an invertible change of basis of
`M`, therefore,

\[
                         r=t e_1.                          \tag{1.2}
\]

All statements below are invariant under that change of basis. In the
ternary wedge one has `q=3`, but it costs nothing to keep `q` general.

## 2. Pure symmetric powers are exactly Rees powers

The symmetric power of the Kummer connection bundle itself remains locally
free. Its Fitting ideals therefore carry no incidence support: below its
rank they are zero and at or above its rank they are the unit ideal. A local
equation appears only after choosing the residual solution-coordinate
section, a contraction, or a cokernel involving that section.

Let `q_N=rank_A Sym^N(M)`. The pure symmetric section is

\[
                         r^{\odot N}=t^N e_1^{\odot N}.
\]

Consequently

\[
                  I(r^{\odot N})=I(r)^N=(t^N).            \tag{2.1}
\]

This equality is not merely an order estimate. The coordinates of a pure
symmetric tensor are all degree-`N` monomials in the coordinates of `r`, so
they generate the `N`-th power of its coordinate ideal.

Consider also the powered-section cokernel

\[
 C_N=\operatorname {coker}
     \bigl(A\mathbin{\mathop{\longrightarrow}^{r^{\odot N}}}
                  \operatorname {Sym}^N M\bigr).          \tag{2.2}
\]

The normal form (1.2) gives

\[
                  C_N\simeq A/(t^N)\oplus A^{q_N-1}.      \tag{2.3}
\]

Hence

\[
 \operatorname {Fitt}_i(C_N)=
 \begin{cases}
  0,&i<q_N-1,\\
  (t^N),&i=q_N-1,\\
  A,&i\ge q_N.
 \end{cases}                                               \tag{2.4}
\]

Thus taking a Fitting ideal after taking the pure symmetric section does not
convert the varying power into one fixed coherent ideal.

## 3. Symmetric powers of the first cokernel

There is a different operation which must not be conflated with Section 2.
First form

\[
 Q=\operatorname {coker}(A\mathbin{\mathop{\longrightarrow}^{r}}M)
   \simeq A/(t)\oplus A^{q-1},                             \tag{3.1}
\]

and then take `Sym^N(Q)`. Put

\[
 f_N=\binom{N+q-2}{q-2},
 \qquad
 \mu_N=\binom{N+q-2}{q-1}.                                \tag{3.2}
\]

The symmetric algebra of a direct sum gives the exact decomposition

\[
 \operatorname {Sym}^N Q
 \simeq A^{f_N}\oplus\bigl(A/(t)\bigr)^{\mu_N}.            \tag{3.3}
\]

Indeed the free summand is `Sym^N(A^(q-1))`, while the torsion multiplicity
is

\[
 \sum_{j=1}^N\operatorname {rank}
       \operatorname {Sym}^{N-j}(A^{q-1})
 =\binom{N+q-2}{q-1}.
\]

The Fitting ideals are therefore

\[
 \operatorname {Fitt}_{f_N+j}(\operatorname {Sym}^NQ)
     =(t^{\mu_N-j})\quad(0\le j<\mu_N),                  \tag{3.4}
\]

with `Fitt_i=0` for `i<f_N` and `Fitt_i=A` for
`i>=f_N+mu_N`.

Formula (3.4) displays the complete choice.

* `Fitt_(f_N)` counts all torsion copies and equals `(t^mu_N)`, a Rees
  power with growing exponent.
* The highest proper Fitting ideal
  `Fitt_(f_N+mu_N-1)` equals the fixed ideal `(t)`.
* Every intermediate Fitting ideal is an intermediate power `(t^e)`.

Thus higher Fitting ideals can recover a fixed coherent ideal only by
discarding the multiplicity which was supposed to create the contradiction.
The fixed annihilator of the torsion submodule is likewise `(t)` and has the
same limitation.

For the ternary wedge, `q=3`, so

\[
                         \mu_N=\frac{N(N+1)}2.             \tag{3.5}
\]

The apparently quadratic Fitting growth is only the number of copies of the
same simple torsion divisor.

## 4. Failure of the fixed-ideal criterion

The ideals `(t^e_N)` with `e_N to infinity` have unbounded colength, but they
are precisely the pseudoarc family of Note 503. They are not truncations of
one fixed ideal.

For example, index the local truncation by `N` and take `J_N=(t^N)` in
`A/(t^(N+1))`. Then reduction of `J_(N+1)` to `A/(t^(N+1))` is zero, whereas
`J_N` is nonzero. Thus the exact compatibility required in Note 503 fails:

\[
                         J_{N+1}A_N\ne J_N.                \tag{4.1}
\]

More intrinsically, every nonzero fixed ideal of the DVR `A` is `(t^e)` for
one fixed exponent `e`. Its truncations cannot equal `(t^e_N)` for an
unbounded sequence of exponents. The zero ideal also does not work, because
its truncations are zero rather than the nonzero powers under discussion.

Taking radicals repairs compatibility only by replacing every power with
the fixed ideal `(t)`. It simultaneously collapses every colength to one.
This is exactly the fixed-coherence versus multiplicity dichotomy.

## 5. The simple-circuit cross ideal collapses every power

Note 531 works in the completed local ring of the full circuit and proves

\[
                         I_{\exp}=\mathfrak m.              \tag{5.1}
\]

On the cofactor base curve this restricts to `(t)`. Therefore every
nonunit Fitting ideal in Sections 2--3 satisfies

\[
 (t^e)+I_{\exp}=(t),
 \qquad
 \operatorname {length}A/\bigl((t^e)+I_{\exp}\bigr)=1.    \tag{5.2}
\]

Multiple torsion generators, large symmetric rank, and large zeroth-Fitting
order do not change (5.2). A highest Fitting ideal may certify that many
minimal generators survive in the module fibre, but it does not inject
those generators into a scalar residual cross quotient. This is the same
module-versus-cross-length distinction isolated in Notes 541--542.

Thus the symmetric Kummer tower cannot meet Note 531's one-level target of
cross-colength at least two.

## 6. Multiplication in the Kummer extension

Write the affine logarithmic residual as

\[
                         h=\ell-A,
 \qquad R=V\wedge h.                                      \tag{6.1}
\]

Kummer multiplication by an integer `m` scales logarithms. There are two
possible ways to apply it.

### Preserve the residual origin

If both terms defining `h` are transported so that `h mapsto m h`, then

\[
                         R\longmapsto mR.                  \tag{6.2}
\]

Over an arithmetic local ring this changes the coordinate ideal to
`m(t)`. For `m=p^a` the new `p`-valuation is entirely the scalar comparison
factor. After horizontal base change to characteristic zero, or after the
standard normalization by `m`, the residual ideal is again `(t)`. Taking a
pure symmetric power gives

\[
                         (m^N t^N),                        \tag{6.3}
\]

whose two factors are respectively a vertical comparison factor and a Rees
power.

### Scale only the Kummer logarithm

If `ell mapsto m ell` while the algebraic term `A` is held fixed, then

\[
 R_m=V\wedge(m\ell-A)
     =mR+(m-1)V\wedge A.                                  \tag{6.4}
\]

At the selected point `R(b_0)=0`. Since `b_0` is `Qbar`-generic on `B`, the
algebraic function `V wedge A` either vanishes identically or is nonzero at
`b_0`.

* If it is nonzero, (6.4) destroys the selected collision.
* If it vanishes identically, (6.4) reduces to the scalar case (6.2).

Thus Kummer multiplication either loses the same-minor incidence or supplies
only its full comparison factor.

## 7. Symmetric `p`-curvature is not residual incidence

The connection of Note 567 is defined over `Qbar(B)` from the one-forms
`dlog Y_i`. Its `p`-curvature at good primes is nilpotent and its symmetric
powers carry the induced nilpotent endomorphisms. This can increase the
nilpotence length or the number of Jordan layers.

It cannot by itself cut out `b_0`. Strictly speaking, the `p`-curvature
matrix lives on a characteristic-`p` fibre and has no value at the selected
complex point. Without an integral comparison morphism it does not define
an ideal in `A` at all. If one writes its entries by algebraic differential
expressions in the `Y_i` and lifts those expressions to characteristic zero,
their minors are algebraic functions on `B`. Since `b_0` is `Qbar`-generic,
such a lifted minor is either identically zero or nonzero at `b_0`, hence
respectively zero or a unit in `A`. There is no third possibility in which
an uncontracted Kummer `p`-curvature minor generates `(t)`.

To obtain support at the selected collision one must insert the contraction
`R`. A construction with one residual insertion has ideal `(t)`; one with
`e` residual insertions has ideal contained in `(t^e)`, and its primitive
leading term generates `(t^e)` when nonzero. Symmetric `p`-curvature layers
therefore reproduce the same fixed-ideal/Rees-power dichotomy. Nilpotence
layers are not independent horizontal residual branches.

## 8. General residual-degree principle

The preceding calculations are instances of one elementary rule. Let a
matrix be built polynomially from algebraic-unit Kummer data and a simple
residual section `r=t u`. Grade each term by the number of occurrences of
`r`. Then every nonzero determinant has the form

\[
                         t^e\,a(t),
 \qquad a(0)\ne0,                                         \tag{8.1}
\]

where `e` is its residual degree after cancellations.

If the determinantal construction has bounded residual degree, it produces
one fixed power `(t^e)` but no growing local length. If its claimed gain
forces residual degree to infinity, it produces a descending Rees-power
family and fails fixed-ideal compatibility. Repeating a degree-one block
does not evade the rule: its zeroth Fitting determinant multiplies the
blocks and raises `(t)` to their number, while its highest nontrivial Fitting
ideal returns `(t)` and forgets that number.

## 9. Verdict

`PROVED`: pure symmetric powers, symmetric powers of the first cokernel, all
their Fitting ideals, and residual contractions of symmetric `p`-curvature
produce only powers of the simple wedge ideal.

`PROVED`: the unique fixed ideal naturally recovered by annihilators,
radicals, or the highest proper Fitting layer is `(t)`. Its cross-colength
with the exponential residual is one, so it cannot satisfy Note 531.

`PROVED`: every construction with growing Fitting colength gives unbounded
powers `(t^e_N)` and therefore the Rees pseudoarc excluded by Note 503.
Kummer multiplication contributes only scalar vertical factors or destroys
the selected zero.

`OPEN`: a positive result must construct a new strict horizontal quotient
whose cross ideal is not obtained by polynomial repetition of the one simple
residual section. Equivalently, it needs an independently typed second
horizontal incidence map into the actual circuit local ring, not another
symmetric, nilpotent, or multiplication layer of the Kummer connection.
