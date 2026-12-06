# The simple circuit needs only one strict horizontal Fitting transfer

## Status

`LOCAL THEOREM / LOGICAL CORRECTION / SHARPENED TARGET`.  For a minimal
defect-one Schanuel circuit, the exponential residual ideal in the completed
local ring of the algebraic circuit is the maximal ideal.  Therefore a
filtered arithmetic object need not first produce a compatible infinite
system, a formal arc, or a second Ax--Schanuel contradiction.  After a
strict comparison has extracted its horizontal quotient in one circuit
truncation, any residual cross-Fitting colength greater than one is already
impossible.

For a general, nonsimple circuit, Note 527 remains the correct arc route,
but its module hypothesis can be weakened: exact compatibility of the
**cross ideals** `Fitt_0(H_N)+I_N` is enough; separate effectivity of the
horizontal Fitting ideals or of the entire filtered module is sufficient
but not necessary.  Proper-rank rotundity does not by
itself force a formal arc to have large differential `Q`-rank, and
Zilber--Pink does not exclude the isolated transcendental point at issue.

## 1. The local ring and residual ideal must be typed correctly

Let `a=(a_1,...,a_n)` be a `Q`-linearly independent Schanuel counterexample
of minimal arity, let

\[
 p=(a,e^a),\qquad
 W=\operatorname {Zcl}_{\overline {\mathbf Q}}(p),
 \qquad d=\dim W=n-1.                                      \tag{1.1}
\]

The point `p` is the `Qbar`-generic point of `W`.  By Note 408, every
integer-matrix quotient of rank `r<n` has image dimension at least `r`; this
is **proper-rank rotundity**, not full rotundity, since the rank-`n`
inequality would contradict `dim W=n-1`.

Choose the etale circuit chart at `p` and put

\[
 R=\widehat {\mathcal O}_{W,p}\simeq
 \mathbf C[[t_1,\ldots,t_d]],
 \qquad \mathfrak m=(t_1,\ldots,t_d).                       \tag{1.2}
\]

On the selected algebraic sheet define

\[
 f_i=y_i(t)-\exp(x_i(t)),\qquad
 I_{\exp}=(f_1,\ldots,f_n)\subset R.                        \tag{1.3}
\]

This is the exponential residual ideal **inside `W`**.  It must not be
confused with the ideal of the exponential graph in the ambient
`G_a^n x G_m^n`, whose zero scheme is positive-dimensional.

Note 430 proves that the logarithmic differential matrix

\[
 (dy_i/y_i-dx_i)|_{T_pW}                                    \tag{1.4}
\]

has rank `d`.  Otherwise its common kernel integrates, because the forms are
closed, to a positive-dimensional leaf in `W cap Gamma_exp`, contradicting
the isolated-minimal-counterexample theorem.  Nakayama then gives

\[
 \boxed{I_{\exp}=\mathfrak m}.                              \tag{1.5}
\]

This equality is stronger than radical containment or finite local
multiplicity: the selected intersection is reduced of length one.

## 2. A one-level filtered Fitting contradiction

Put

\[
 R_N=R/\mathfrak m^{N+1},\qquad
 I_N=I_{\exp}R_N=\mathfrak mR_N.                            \tag{2.1}
\]

Let `E_N` be a finite `R_N`-module equipped with a finite filtration.  The
arithmetic Yoneda filtration is useful only after the comparison identifies
a strict horizontal subquotient; denote that subquotient by `H_N` and put

\[
 J_N=\operatorname {Fitt}_{0,R_N}(H_N).                     \tag{2.2}
\]

### Theorem 2.1 (single-level simple-circuit criterion)

For every `N` and every such filtered module,

\[
 \operatorname {length}_{\mathbf C}
 R_N/(J_N+I_N)\le1.                                        \tag{2.3}
\]

Consequently one strict filtered comparison at one order, together with a
verified lower bound

\[
 \operatorname {length}_{\mathbf C}
 R_N/(J_N+I_N)\ge2,                                        \tag{2.4}
\]

is already a contradiction.

### Proof

By (1.5), `R_N/I_N=R/\mathfrak m=\mathbf C`.  Fitting ideals commute with
base change, so

\[
 (J_N+I_N)/I_N
 =\operatorname {Fitt}_{0,\mathbf C}
   (H_N\otimes_{R_N}\mathbf C).                             \tag{2.5}
\]

If the vector space on the right is zero, its zeroth Fitting ideal is the
unit ideal and (2.3) has length zero.  If it is nonzero, its zeroth Fitting
ideal is zero and the quotient is `C`, of length one. `\square`

No transition in `N`, uniform annihilator, formal arc, Artin approximation,
or rational-rank estimate is needed for this theorem.  The hard input is
not the local algebra but the **strict filtered comparison** placing the
arithmetic horizontal quotient over the actual ring `R_N` and proving
(2.4).  Comparing only numerical Smith lengths over `Z_p` with lengths over
`R_N` is not such a comparison.

## 3. Why the horizontal quotient is essential

A primitive extension has a filtration

\[
 0\longrightarrow V_N\longrightarrow E_N
 \longrightarrow H_N\longrightarrow0.                     \tag{3.1}
\]

The total middle module cannot replace `H_N`.  The standard pair

\[
 R/(pD),\qquad R/(p)\oplus R/(D)                            \tag{3.2}
\]

has the same zeroth Fitting ideal but different first Fitting ideals and
different Yoneda classes.  A vertical summand can also make the support of
the total module a union containing `V(p)`.  Thus the regulator must:

1. preserve (3.1) strictly, not merely its determinant line;
2. remove or separately record every vertical torsion cone;
3. base-change the declared horizontal quotient to `R_N`; and
4. only then form (2.2).

Higher Fitting ideals and the Yoneda class are therefore indispensable for
**identifying** the correct horizontal quotient.  Once that quotient is
identified, Theorem 2.1 uses only its zeroth Fitting ideal.

## 4. The weakest general pro-Fitting theorem

For comparison, let `(R,m)` be any complete excellent equicharacteristic
local `C`-algebra and let `I subset R` be a fixed ideal.  Put
`R_N=R/m^(N+1)` and `I_N=IR_N`.  Suppose filtered modules provide horizontal
subquotients `H_N`, write `J_N=Fitt_0(H_N)`, and put

\[
 K_N=J_N+I_N.                                                \tag{4.1}
\]

### Theorem 4.1 (horizontal pro-Fitting arc criterion)

Assume only exact compatibility of the cross ideals,

\[
 K_{N+1}R_N=K_N,                                            \tag{4.2}
\]

and

\[
 \operatorname {length}R_N/K_N\longrightarrow\infty.        \tag{4.3}
\]

Then there is one closed coherent ideal `K subset R`, containing `I`, with

\[
 K_N=(K+m^{N+1})/m^{N+1},                                  \tag{4.4}
\]

the quotient `R/K` has positive dimension, and there is a nonconstant
formal arc

\[
 R\longrightarrow\mathbf C[[u]]
\]

annihilating `K`, hence annihilating `I`.

### Proof

Exact ideal compatibility gives the inverse-limit ideal `K` and (4.4).
Noetherianity makes `K` coherent.  Since every `K_N` contains `I_N`,
completeness gives `I subset K`.  Equation (4.3) is the Hilbert--Samuel
function of the fixed quotient `R/K`, so it is unbounded exactly when that
quotient has positive dimension.  Choose a one-dimensional domain
quotient and normalize it.  Excellence makes the normalization finite, and
over `C` its completed local branch is `C[[u]]`. `\square`

This sharpens the input side of Note 527 twice.  Exact base change
`H_(N+1) tensor R_N = H_N` implies compatibility of `J_N` because Fitting
ideals commute with base change, and compatibility of `J_N` implies (4.2).
Neither stronger condition is necessary: compatibility of `K_N` (after
passing to a cofinal sequence of orders, if desired) is the weakest fixed-
ideal effectivity hypothesis used by the arc argument.  A uniform
containment `I^aH_N=0` is also unnecessary when the cross-length (4.3) is
checked directly.

For the simple circuit, Theorem 4.1 is deliberately excessive: (1.5) makes
every length in (4.3) at most one, so even one instance of (2.4) suffices.

## 5. Differential rank and the weakly-special correction

Suppose, in a more general situation, that Theorem 4.1 produces an arc in
the exponential graph,

\[
 x_i=x_i(u),\qquad y_i=\exp(x_i(u)).                         \tag{5.1}
\]

Let

\[
 r=\dim_{\mathbf Q}\langle x_1(u),\ldots,x_n(u)\rangle
       \pmod {\mathbf C}.                                   \tag{5.2}
\]

Ax's differential theorem gives

\[
 \operatorname {trdeg}_{\mathbf C}
 \mathbf C(x_1,\ldots,x_n,y_1,\ldots,y_n)\ge r+1.           \tag{5.3}
\]

If the arc lies in a variety of dimension `n-1`, (5.3) is an immediate
contradiction only when `r>=n-1`.  Nonconstancy gives merely `r>=1`.

If `r<n`, an integer matrix `M` of rank `n-r` gives affine constant
relations along the arc,

\[
 Mx=c,\qquad y^M=e^c.                                      \tag{5.4}
\]

These are the exponential weakly-special corrections over the constant
field.  Rational independence of the numerical tuple `a` excludes a
nonzero **homogeneous** relation `Ma=0`; it does not exclude (5.4) with
`c=Ma !=0`.  Likewise, proper-rank rotundity controls the dimensions of the
global images `[M](W)`.  It does not force every subarc of `W` to have
`r>=n-1`.

Therefore the often suggested implication

```text
nonconstant residual arc + proper-rank rotundity
    => immediate Ax contradiction
```

is incomplete.  For the minimal counterexample, the safe global statement
is Note 1's isolated-intersection theorem: it combines differential
Ax--Schanuel with Schanuel in all smaller arities and separately handles the
constant tuple in (5.4).  Locally, Note 430 and (1.5) are stronger still and
make this rank analysis unnecessary.

## 6. Zilber--Pink does not fill the local gap

Zilber--Pink-type statements organize atypical intersections of algebraic
varieties with algebraic special or weakly-special loci, often with
algebraic-point or height hypotheses.  They do not assert that an arbitrary
formal germ through the transcendental generic point `p` has large rank in
(5.2).  Nor do they exclude the original isolated point: such a numerical
zero-dimensional arithmetic Ax--Schanuel statement is precisely the
Schanuel problem being reduced.

Thus Zilber--Pink can classify a weakly-special explanation after one has
constructed an appropriate algebraic family.  It cannot replace:

1. the strict arithmetic-to-complex local-ring comparison;
2. the cross-Fitting estimate (2.4) or (4.3); or
3. the lower-arity induction in the general positive-dimensional case.

No Zilber--Pink input is used in the simple-circuit contradiction.

## 7. Sharpened transfer target

The weakest sufficient target for the actual minimal circuit is now
finite-level.

### Target 7.1 (one strict horizontal Fitting transfer)

For one order `N`, construct over the actual circuit ring `R_N`:

1. a filtered module `E_N` receiving the primitive theta/Katz class;
2. a strict filtration (3.1) whose quotient `H_N` is horizontal and whose
   vertical and comparison torsion cones are separately accounted for;
3. an identification of `J_N` with `Fitt_0(H_N)` after this comparison; and
4. an arithmetic-to-geometric estimate proving (2.4).

Theorem 2.1 then gives the contradiction immediately.  If the construction
can provide only asymptotic orders and not one strict comparison into
`R_N`, it has not reached this target.  If one works with a nonsimple
circuit instead, replace item 4 by the compatible system (4.2)--(4.3) and
then use the isolated-intersection theorem with the constant-rank audit of
Section 5.

## 8. Audit summary

The corrected implication chain for the selected circuit is

```text
primitive arithmetic class
  -> strict filtered comparison over one R_N
  -> horizontal quotient H_N
  -> cross-Fitting colength at least 2
  -> contradiction with I_exp=m.
```

The following are not substitutes: the total determinant, raw colength of
`Fitt_0(H_N)`, unrelated finite jets, a varying family of ideals, a formal
arc without residual containment, nonconstancy without a `Q`-rank audit,
proper-rank rotundity by itself, or Zilber--Pink at the isolated
transcendental point.
