# Generic logarithmic foliation, not Ax--Schanuel, forces multiplicity one

## Status

`LOCAL THEOREM / SHARP BOUNDARY / AUDIT OF NOTE 430`.

Note 544 independently gives the complete core local-algebra audit. This
note retains that theorem and adds the arbitrary-multiplicity rotund
counterexample and the theory-by-theory boundary analysis requested here.

Standard Ax--Schanuel, rotundity, and Zilber--Pink control dimensions of
reduced analytic or algebraic loci. They do not control the local Artin
length of an isolated intersection. In fact, a free rotund algebraic curve
can meet the exponential graph with any prescribed finite multiplicity.

The minimal-counterexample circuit is nevertheless simple. The extra input
is that the selected point is `Qbar`-generic on its algebraic locus. This
turns a rank defect at the point into a generic rank defect of the algebraic
logarithmic forms

\[
 \omega_i=\frac{dy_i}{y_i}-dx_i.
\]

Their exact holomorphic first integrals are `y_i exp(-x_i)`. A persistent
rank defect therefore produces a positive-dimensional leaf in the
exponential graph, contradicting the isolation already obtained from the
minimal-counterexample reduction. Thus Note 430's conclusion `I_exp=m` is
correct, but its source must be described as

\[
 \boxed{\text{genericity + logarithmic first integrals + isolation}},
\]

not as a multiplicity consequence of Ax--Schanuel or rotundity.

## 1. Isolation alone has no multiplicity content

For `m>=2`, put

\[
 P_{m-1}(X)=\sum_{j=0}^{m-1}\frac{X^j}{j!}
\]

and let

\[
 V_m=\{(x,y)\in\mathbb G_a\times\mathbb G_m:y=P_{m-1}(x)\}.
\]

Near `p=(0,1)`, the intersection with the exponential graph is cut out on
`V_m` by

\[
 P_{m-1}(x)-e^x=-\frac{x^m}{m!}+O(x^{m+1}).
\]

Consequently

\[
 \operatorname {length}_{\mathbb C}
 \frac{\mathbb C\{x\}}
      {(P_{m-1}(x)-e^x)}=m.                              \tag{1.1}
\]

This point is isolated and its multiplicity is arbitrarily large.

The example survives the usual geometric hypotheses. For every nonzero
integer `a`, the exponential-group quotient

\[
 (x,y)\longmapsto(ax,y^a)
\]

has one-dimensional image on `V_m`, because its additive coordinate is
nonconstant. Hence `V_m` is rotund in arity one. It is additively free and
multiplicatively free because neither `x` nor the nonconstant polynomial
`P_{m-1}(x)` satisfies a constant additive or multiplicative character
relation on the curve.

Complex Ax--Schanuel is also saturated rather than violated: the isolated
analytic component has dimension zero and

\[
 \dim V_m=1=0+1.
\]

Thus none of the following implications is valid:

\[
 \begin{aligned}
 &\text{isolated}+\text{Ax--Schanuel}\Longrightarrow\text{multiplicity one},\\
 &\text{isolated}+\text{rotund and free}\Longrightarrow\text{multiplicity one}.
 \end{aligned}                                           \tag{1.2}
\]

The missing hypothesis in this example is exactly genericity: `(0,1)` is
not `Qbar`-generic on `V_m`. Correspondingly, the logarithmic differential
vanishes only at the special point, not generically on the curve.

## 2. The exact local theorem

Let `W` be an irreducible `Qbar`-subvariety of
`G_a^n x G_m^n`, let `p=(a,e^a)` be `Qbar`-generic on `W`, and put
`d=dim W`. Assume that the analytic germ of `W cap Gamma_exp` at `p` is
zero-dimensional.

### THEOREM 2.1 (generic logarithmic isolation is simple)

At `p`, the restriction map

\[
 \Omega:\mathbb C^n\longrightarrow T_p^*W,
 \qquad e_i\longmapsto
 \left(\frac{dy_i}{y_i}-dx_i\right)_p                   \tag{2.1}
\]

has rank `d`. Equivalently, in any local coordinates `t_1,...,t_d` on `W`,
the residual Jacobian of

\[
 f_i(t)=y_i(t)-e^{x_i(t)}
\]

has rank `d`. Therefore

\[
 (f_1,\ldots,f_n)=\mathfrak m_{W,p},\qquad
 \operatorname {length}_{\mathbb C}
 \mathcal O^{an}_{W,p}/(f_1,\ldots,f_n)=1.              \tag{2.2}
\]

### Proof

The generic point `p` lies in the smooth locus of `W`. The forms

\[
 \omega_i=dy_i/y_i-dx_i
\]

are algebraic regular one-forms on that smooth locus. Let their rank at `p`
be `r`. Since `p` is `Qbar`-generic, every `(r+1)`-minor that vanishes at
`p` vanishes identically as a rational differential minor on `W`.
Conversely, some `r`-minor is nonzero at `p`. After shrinking an analytic
neighborhood of `p`, the family therefore has constant rank `r`.

Define the holomorphic map

\[
 H=(H_1,\ldots,H_n),\qquad H_i=y_i e^{-x_i}.
\]

Because `dH_i=H_i omega_i` and every `H_i` is a unit, `dH` has the same
constant rank `r`. If `r<d`, the holomorphic constant-rank theorem makes the
fibre `H^{-1}(1,...,1)` through `p` a complex submanifold of dimension
`d-r>0`. But this fibre is precisely the local intersection
`W cap Gamma_exp`, contradicting its isolation. Hence `r=d`.

At the selected point `y_i=e^{x_i}`, so

\[
 df_i=y_i\omega_i.
\]

The classes of the `f_i` consequently span `m/m^2`. Nakayama's lemma gives
`(f_1,...,f_n)=m`, proving (2.2). \(\square\)

The Frobenius proof in Note 430 is equivalent. Since the `omega_i` are
closed, their constant-rank common kernel is involutive and integrates to
the same level sets of `H`. The direct constant-rank proof exhibits the
exact first integrals and shows that no quantitative tangency theorem is
needed.

## 3. Which hypotheses do the work

Theorem 2.1 uses four inputs, and each has a separate role.

1. `W` is defined over `Qbar` and `p` is `Qbar`-generic. This propagates
   pointwise rank loss to a neighborhood. Without it, `z mapsto z^m` and
   the curves `V_m` show that rank may drop only at the selected point.
2. The exponential graph has algebraic logarithmic differentials. This
   makes the rank condition visible over the function field `Qbar(W)`.
3. The same forms have exact holomorphic first integrals
   `y_i exp(-x_i)`. Persistent rank loss therefore gives an actual
   positive-dimensional exponential leaf, not merely a tangent vector.
4. The intersection germ is isolated. In the minimal-counterexample
   argument this is the output of lower-arity minimality together with the
   Ax--Schanuel dimension reduction; it is not itself a transversality
   statement.

Accordingly, Ax--Schanuel enters only upstream. Once genericity and
isolation are established, Theorem 2.1 is elementary local complex geometry.

## 4. Audit of the proposed theories

### 4.1 Ax--Schanuel

Ax's theorem and its complex-geometric formulation bound transcendence
degree or the dimension of a reduced analytic component, modulo rational
weakly special relations. They contain no scheme-theoretic local length.
The family `V_m` has the same dimensions for every `m`, while (1.1) varies
arbitrarily. Standard Ax--Schanuel therefore cannot distinguish these
intersections.

A hypothetical jet-level refinement could in principle see contact order,
but no such input is needed here and no standard exponential Ax--Schanuel
theorem may be cited as forcing multiplicity one.

### 4.2 Rotundity

Rotundity consists of dimension inequalities after integer-matrix
quotients. It is unchanged by the higher-order contact in `V_m`. Even full
rotundity and freeness therefore do not imply reduced isolated intersection.
The proper-rank rotundity of the defect-one minimal locus is useful for
quotient geometry, but it is not the proof of (2.2).

### 4.3 Zilber--Pink

Zilber--Pink organizes atypical components by their dimensions inside
special subvarieties. A nonreduced structure supported at one isolated point
has the same underlying component and the same defect as its reduced point.
Hence maximal-atypical finiteness, even when available, is blind to the
length in (1.1). It cannot replace the generic logarithmic argument.

### 4.4 Khovanskii systems and exponential algebraic closure

In Kirby's definition, a Khovanskii system is a square exponential-
polynomial system together with a nonzero Jacobian determinant. Its chosen
zero is nonsingular and thus locally simple for that system. This is a
definition-level source of multiplicity one for an auxiliary witness.

It does **not** follow formally that the residual ideal cutting
`W cap Gamma_exp` is generated by that auxiliary system, or that the two
local algebras agree. Therefore exponential algebraic closure alone does not
prove (2.2). Theorem 2.1 proves simplicity of the actual residual ideal
directly and removes this possible typing error.

### 4.5 Gabrielov--Khovanskii multiplicity estimates

Gabrielov's trajectory theorem expresses a finite vanishing multiplicity in
terms of Milnor-fibre Euler characteristics and gives degree-dependent upper
bounds in the polynomial case. Related Gabrielov--Khovanskii and Binyamini
estimates bound multiplicities of Noetherian or trajectory intersections
under complexity and non-invariance hypotheses.

These are quantitative upper-bound theories; they neither force the bound
to equal one nor remove the `V_m` examples. They become relevant only for a
non-generic or parameter-dependent intersection where one wants an
effective finite bound. At the generic minimal circuit, Theorem 2.1 is
strictly sharper and complexity-free.

## 5. Correct endpoint for the Schanuel route

For a minimal arity Schanuel counterexample, let

\[
 W=\operatorname {Zcl}_{\overline{\mathbb Q}}(a,e^a),
 \qquad \dim W=n-1.
\]

The previous reduction supplies:

- `p=(a,e^a)` is `Qbar`-generic on `W`;
- the analytic germ `W cap Gamma_exp` at `p` is isolated.

Theorem 2.1 then supplies, without any new conjecture,

\[
 \operatorname {rank}
 \left(\frac{dy_i}{y_i}-dx_i\right)_{T_pW}=n-1,
 \qquad I_{\exp}=\mathfrak m,
 \qquad \ell(R/I_{\exp})=1.                              \tag{5.1}
\]

This validates the local conclusion of Notes 430 and 531. It also fixes the
logical attribution:

\[
 \begin{array}{c}
 \text{minimality + Ax--Schanuel reduction}\\
 \Downarrow\\
 \text{generic isolated intersection}\\
 \Downarrow\quad\text{(Theorem 2.1)}\\
 \text{full logarithmic Jacobian rank and local length one}.
 \end{array}                                             \tag{5.2}
\]

The remaining project cannot seek extra contradiction from a tangent or
higher-multiplicity branch: that branch is already impossible. Any
arithmetic interpolation, theta, modular, spectral, or Fitting construction
must instead force the **actual maximal logarithmic Jacobian minors** to
vanish, or provide an equally strict incidence map contradicting
`I_exp=m`. Bounds on the number or multiplicity of unrelated auxiliary zeros
do not reach this endpoint.

## 6. Claim boundary

This note proves a local theorem conditional only on the already established
genericity and isolation statements. It does not prove Schanuel's
conjecture, construct the missing arithmetic comparison, or claim that
Ax--Schanuel has a hidden scheme-theoretic multiplicity assertion.

The reusable principle is exact:

> An isolated zero of a holomorphic map may have arbitrary multiplicity.
> An isolated fibre at a field-generic point has multiplicity one when the
> differential rank is algebraically generic and a rank defect would persist
> to a positive-dimensional fibre.
