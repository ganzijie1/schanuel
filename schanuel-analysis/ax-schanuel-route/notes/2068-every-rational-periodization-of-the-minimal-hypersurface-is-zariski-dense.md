# Note 2068. Every rational periodization of the minimal hypersurface is Zariski dense

## 1. Result

Let

\[
 B=Z(F)\subset\mathbf A^n_{\overline{\mathbf Q}},
 \qquad F(a)=0,\qquad e^a=\beta\in(\overline{\mathbf Q}^*)^n, \tag{1.1}
\]

be the irreducible hypersurface of a least-arity defect-one
algebraic-logarithm counterexample.  For a primitive nonzero
`k in Z^n`, quotient the additive space by the deck translation
`2 pi i k`.  After an integral coordinate change the quotient map is

\[
 q_k:\mathbf C^n\longrightarrow
       \mathbf A^{n-1}\times\mathbf G_m,qquad
 (u,s)\longmapsto(u,e^s).                             \tag{1.2}
\]

Then

\[
 \boxed{\operatorname {Zcl}_{\mathbf C}q_k(B)=
        \mathbf A^{n-1}\times\mathbf G_m}             \tag{1.3}
\]

for every nonzero rational deck direction.  Thus the analytic divisor
obtained by periodizing all translates of `B` never descends to a proper
algebraic divisor on the deck quotient.

This is stronger than the split-suspension statement of Note 2067.  There
is not merely no useful Ax defect in the suspension: even after quotienting
the deck direction, the periodized selected hypersurface has full algebraic
closure.

## 2. Functional logarithm lemma

We use the elementary function-field form of Hermite--Lindemann.

> **Lemma 2.1.**  Let `L/C` be the function field of an irreducible
> complex algebraic variety.  If `s,z in L^alg`, `z != 0`, and
> \[
> {dz\over z}=ds,                                    \tag{2.1}
> \]
> then `s` is constant.

It suffices to restrict to a general smooth projective curve on which `s`
is nonconstant.  If `s` has a pole of order `m>0`, then `ds` has a pole of
order `m+1`, whereas a logarithmic differential `dz/z` has only simple
poles.  Hence `s` has no poles.  A regular function on a projective curve
is constant, a contradiction.  This proves the lemma.

Equivalently, the exponential of a nonconstant algebraic function cannot
be algebraic.  This is the one-function Ax--Lindemann statement needed
below.

## 3. Proof of density

Choose `M in GL_n(Z)` carrying the last coordinate direction to `k`; a
nonprimitive rational direction is reduced to this case after a finite
Kummer cover.  Write the transformed additive coordinates as `(u,s)`.

There are two cases.

### 3.1 The equation is independent of `s`

Then

\[
 D_kF=0.                                               \tag{3.1}
\]

The relation depends on only `n-1` rational linear combinations of the
logarithms.  Exponentiating the integral coordinate change preserves
algebraic exponential values, so this contradicts least arity.  Therefore
this case cannot occur.

### 3.2 The equation depends on `s`

The projection `B -> A^(n-1)_u` is dominant and generically finite.  Thus
`s` is algebraic over `C(u)` in the function field of `B`.

Suppose that the closure of `q_k(B)` were proper.  Since `B` has dimension
`n-1`, its image closure would also have dimension at most `n-1`; hence the
coordinate `z=e^s` would be algebraic over `C(u)`.  On the analytic graph,

\[
 {dz\over z}=ds.                                      \tag{3.2}
\]

Lemma 2.1 makes `s` constant on `B`.  Irreducibility then forces

\[
 F(u,s)=c(s-s_0).                                     \tag{3.3}
\]

At the selected point, `s_0` is both an algebraic number and a rational
linear combination of the logarithms.  Its exponential is algebraic.
Hermite--Lindemann gives `s_0=0`, contradicting the `Q`-linear independence
of the original logarithms.  Therefore the image closure cannot be proper,
which proves (1.3).

## 4. Exact interpretation for exceptional intersections

The union

\[
 \bigcup_{m\in\mathbf Z}(B+2\pi i m k)                \tag{4.1}
\]

is an invariant analytic hypersurface whenever the translates are locally
discrete.  It descends analytically through (1.2).  Equation (1.3) says
that its descended analytic equation is never algebraic in a least
counterexample.

This separates three notions which must not be conflated:

| construction | status |
|---|---|
| analytic periodization of the translates | automatic |
| algebraic closure on the deck quotient | the whole quotient |
| algebraic Cartier divisor with order-one selected factor | impossible for a least counterexample; if constructed, closes the proof |

Accordingly, theta or Weierstrass products can solve the first row without
touching the second.  Their periodicity is discrete; an analytic divisor
may have a discrete stabilizer, so one cannot differentiate the deck
translation.  Algebraicity is what makes the stabilizer an algebraic group
and turns discrete invariance into the infinitesimal condition used by
MSOD.

## 5. Refined frontier

Notes 2067--2068 leave a precise non-split target:

1. it cannot be obtained by an integral shear or finite Kummer shear;
2. it cannot be the ordinary analytic periodization of `F=0`;
3. it must produce a proper algebraic divisor before taking Zariski
   closure on the deck quotient;
4. its local equation must contain `F` with multiplicity exactly one.

If such a divisor is monodromy-stable, Note 2055 differentiates the
algebraic stabilizer and gives `D_kF(a)=0`, contradicting least arity.
Thus the outstanding statement is now exactly **algebraic order-one
periodization**, not merely positive-dimensionality, monodromy, or a theta
product.

