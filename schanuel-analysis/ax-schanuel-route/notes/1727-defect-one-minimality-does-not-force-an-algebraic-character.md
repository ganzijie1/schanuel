# Note 1727. Defect-one minimality does not force an algebraic character

## 1. Question and verdict

Assume that the missing compression step has already supplied an algebraic
projective direction

\[
 a_i=\alpha_i\lambda,qquad
 \alpha_1,\ldots,\alpha_n\in\overline{\mathbf Q}
 \text{ rationally independent},qquad
 b_i=e^{\alpha_i\lambda}.                                  \tag{1.1}
\]

For a minimal counterexample, Notes 1608--1614 prove defect one, minimality
in every proper integral frame, the corresponding relative toric
polymatroid, and an isolated intersection with the radial power orbit.  Do
these facts force a nonzero integer character

\[
 m\in\mathbf Z^n,\qquad b^m\in\overline{\mathbf Q}^{*}?     \tag{1.2}
\]

The answer is **no from the presently proved geometric data**.  Those data
give the upper bound

\[
 \operatorname{rank}\{m:b^m\in\overline{\mathbf Q}^{*}\}
 \leq1                                                       \tag{1.3}
\]

by Gelfond--Schneider, but contain no lower-bound mechanism.  In arity
three there is an exact partial-exponential model which has:

* algebraic direction and a full defect-one minimal circuit;
* every proper-frame Schanuel/polymatroid inequality;
* a fixed codimension-two toric locus, multiplicative freeness, trivial
  stabilizer, and no power invariance;
* an isolated intersection with its radial power orbit;
* algebraic-character lattice of rank zero.

This model is not a counterexample in the classical complex exponential
field.  It proves the narrower and necessary point: defect one, minimality,
the relative toric matroid, and ordinary exceptional-intersection geometry
do not logically imply (1.2).  Any proof of G6 must use an additional
arithmetic theorem special to the classical exponential map.

There is also an arity-two version satisfying the exact geometric and
transcendence-degree ledger of Note 1616; it is given in Section 3.4.  Thus
the logical obstruction is already present before the first nontrivial
higher-rank toric matroid.

## 2. Why the four proposed mechanisms stop

### 2.1 Defect one gives equations, not binomials

For a minimal arity-`n` counterexample,

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b)=n-1.                       \tag{2.1}
\]

The fixed toric closure of `b` is proper, hence has Laurent equations.
An algebraic character is much more special: it is a binomial equation
`Y^m=c` with `c` algebraic.  Codimension, including codimension two inside
the algebraic-direction cylinder, does not turn a general Laurent ideal
into a binomial ideal.

### 2.2 The uniform matroid permits rank zero

Over `K=Qbar(lambda)`, Note 1614 proves for every rank-`k<n` integer matrix
`M`

\[
 k-1\leq
 \operatorname{trdeg}_{K}K(b^M)
 \leq\min(k,n-2).                                          \tag{2.2}
\]

Two independent algebraic characters would violate the lower bound at
`k=2`; one algebraic character is allowed.  But (2.2) is also satisfied by
a multiplicatively free variety with no algebraic character at all.  A
projection lower bound cannot supply a constant projection.

### 2.3 Minimality is one-sided

Minimality says every proper rational frame has nonnegative predimension.
At full rank the predimension is negative by one.  It neither identifies a
rank-one flat of predimension zero nor says that the circuit contains a
constant character.  The model in Section 3 has positive predimension in
rank one, zero in rank two, and minus one in rank three, while every
nonzero character remains transcendental.

### 2.4 Exceptional-intersection theorems do not create a component

The radial curve meets the minimal locus at an isolated point.  Weak CIT
and BMZ-type structure theorems constrain subgroup directions of
already-existing positive-dimensional atypical components; they do not
promote an isolated point to such a component.  Freeness and trivial
stabilizer make this obstruction sharper, not weaker.  Note 1608's
anti-recurrence also says that a fixed non-binomial Laurent equation has an
isolated zero along the radial orbit.

## 3. A full geometric and partial-exponential countermodel

Choose positive real numbers `t` and `lambda` algebraically independent
over `Qbar`.  Let `theta` satisfy `theta^3=2`, and put

\[
 \alpha=(1,\theta,\theta^2),qquad
 b=(t,t+1,t+2).                                             \tag{3.1}
\]

Eisenstein proves that `1,theta,theta^2` are rationally independent.  On
the rational vector space

\[
 D=\mathbf Q\lambda+\mathbf Q\theta\lambda
       +\mathbf Q\theta^2\lambda                            \tag{3.2}
\]

define a partial exponential homomorphism by the positive real branches

\[
 E((q_1+q_2\theta+q_3\theta^2)\lambda)
   =t^{q_1}(t+1)^{q_2}(t+2)^{q_3},qquad q_i\in\mathbf Q.   \tag{3.3}
\]

Thus `E(alpha_i lambda)=b_i`, and (3.3) respects addition exactly.  It is a
partial exponential structure, not the restriction of the classical map
`z -> exp(z)`.

Let

\[
 C=\{(Y_1,Y_2,Y_3):Y_2-Y_1=1,\ Y_3-Y_1=2\}
       \subset\mathbf G_m^3.                                \tag{3.4}
\]

Since `t` is transcendental, `b` is its generic point.  The locus of
`(alpha lambda,b)` is exactly

\[
 V=L_\alpha\times C,qquad \dim V=1+1=2=3-1.              \tag{3.5}
\]

It therefore has the required defect one and codimension two inside the
four-dimensional cylinder `L_alpha x G_m^3`.

### 3.1 Full frame-minimality ledger

For `m=(m_1,m_2,m_3)`, the character on `C` is

\[
 f_m(t)=t^{m_1}(t+1)^{m_2}(t+2)^{m_3}.                     \tag{3.6}
\]

Its valuations at `0,-1,-2` are respectively `m_1,m_2,m_3`.
Consequently it is constant only for `m=0`.  Every nonzero character is a
nonconstant rational function of `t`.

If `M` has rank `k=1` or `2`, at least one row is nonzero, so the toric
image of `C` has dimension one.  Since `lambda` and `t` are algebraically
independent,

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b^M)=2.                       \tag{3.7}
\]

The predimension values are therefore

\[
 \delta(k)=2-k=
 \begin{cases}
 1,&k=1,\\
 0,&k=2,\\
 -1,&k=3,
 \end{cases}                                                \tag{3.8}
\]

where the full-rank line uses the whole tuple and (3.5).  Hence every
proper integer frame is nonnegative and the full tuple is a minimal
negative circuit.  Over `K=Qbar(lambda)`, every nonzero proper toric image
has dimension one, satisfying all bounds (2.2), with equality at `k=2`.

### 3.2 No algebraic character

If `b^m` is algebraic over `Qbar`, then the rational function (3.6),
evaluated at a transcendental `t`, must be constant: otherwise `t` is
algebraic over `Qbar(b^m)`.  The three valuations then give `m=0`.  In fact
the same argument over `K`, using the algebraic independence of `lambda`
and `t`, proves

\[
 \{m\in\mathbf Z^3:b^m\in\overline K^{\rm alg}\}=0.       \tag{3.9}
\]

Thus the model satisfies a stronger freeness condition than the current
proof supplies, but G6 fails completely.

### 3.3 Isolated radial intersection and absence of recurrence

Use the positive logarithms and consider the radial power orbit

\[
 q\longmapsto b^q=(t^q,(t+1)^q,(t+2)^q).                  \tag{3.10}
\]

Restricting the first equation of `C` gives

\[
 h(q)=(t+1)^q-t^q-1.                                      \tag{3.11}
\]

Here `h(1)=0`, while `h(0)=-1`, so `h` is not identically zero.  Its zero
at `q=1` is therefore isolated.  Thus even the isolated unlikely-
intersection pattern survives without a character.

The divisor computation also gives multiplicative freeness.  Comparing
the two affine difference equations shows that the stabilizer of `C` is
trivial.  Finally `[r]C` is not `C` for any integer `|r|>1`, since on `C`
the equation `Y_2-Y_1=1` would require
`(t+1)^r-t^r=1`, which is not an identity (after clearing denominators for
negative `r`).

### 3.4 The exact arity-two ledger also has a partial-exponential model

Let `theta^2=2`, choose a positive transcendental real `t`, and now set

\[
 \lambda=t,\qquad \alpha=(1,\theta),\qquad b=(t,t+1).       \tag{3.12}
\]

On `D=Q t+Q theta t`, define

\[
 E((q_1+q_2\theta)t)=t^{q_1}(t+1)^{q_2}.                  \tag{3.13}
\]

Then

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b_1,b_2)=1=2-1,             \tag{3.14}
\]

and `lambda` is even rational over `Qbar(b)`.  For every nonzero row
`m in Z^2`, the transformed additive coordinate `(m dot alpha)lambda`
already generates `Qbar(t)`, while `b^m=t^{m_1}(t+1)^{m_2}` lies in that
field.  Thus every proper rank-one frame has transcendence degree one and
predimension zero, whereas the full rank-two tuple has predimension minus
one.  This is an exact minimal circuit.

The valuations at `0,-1` again show that `b^m` is algebraic only for
`m=0`.  The fixed toric closure is the non-binomial curve
`Y_2-Y_1=1`, and its radial restriction is the same nonzero function
`(t+1)^q-t^q-1`.  Therefore all of Note 1616's algebraic-geometric ledger,
including the isolated generic intersection and absence of an algebraic
character, is consistent in a partial exponential field.  What is missing
is precisely the classical analytic-arithmetic nature of `exp`.

## 4. The exact missing theorem

To force G6 one needs a new classical-exponential assertion.  A precise
sufficient form is:

> **Algebraic-character existence for a minimal exponential circuit
> (ACE).**  Let `alpha_1,...,alpha_n in Qbar` be rationally independent,
> `lambda != 0`, and `b_i=exp(alpha_i lambda)` for the classical complex
> exponential.  Assume
> \[
> \operatorname{trdeg}_{\overline{\mathbf Q}}
> \overline{\mathbf Q}(\lambda,b)=n-1,
> \]
> and assume every proper integral frame satisfies the lower-arity
> Schanuel bound.  Then there is `0 != m in Z^n` such that
> `b^m in Qbar^*`.

Together with Note 1611, ACE would say that the algebraic-character lattice
has rank exactly one.  It would justify an integral change of frame making
one exponential coordinate algebraic and would finally connect the
general algebraic-direction branch to an anchored problem.

An equivalent geometric-looking target is a **binomialization theorem**:
the fixed toric closure of an actual classical-exponential defect-one
minimal circuit is contained in an algebraic codimension-one torus coset.
This formulation must retain the phrase "actual classical exponential";
it is false for the variety `C` above and for very general free toric
subvarieties satisfying the same projection matroid.

ACE is not supplied by Ax--Schanuel, weak CIT, Gelfond--Schneider, or the
current minimality argument.  In arity two it says that any hypothetical
RAI2 failure already has an algebraic character, a substantial new
arithmetic reduction.  In higher arity it is likewise an additional
transcendence theorem, not a formal consequence of defect one.

## 5. Consequence for the main route

The route must retain three distinct labels:

1. **algebraic direction**: supplied only after the separate compression
   gap of Notes 1603--1604;
2. **algebraic character/anchor**: G6, still open even after algebraic
   direction;
3. **anchored Hermite contradiction**: the later route, conditional on the
   anchor and its own two-residual height theorem.

No result in stages 1 or 3 may be cited as a proof of stage 2.

`tools/check-no-character-minimal-circuit.py` audits the valuation lattice,
frame dimensions, predimension table, toric equations, stabilizer, power
obstruction, and isolated-orbit equation for the finite symbolic model.  It
does not realize the classical exponential map and proves no
transcendence theorem.
