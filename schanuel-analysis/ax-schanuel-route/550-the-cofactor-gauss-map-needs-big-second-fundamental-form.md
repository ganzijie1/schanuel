# The cofactor Gauss map needs a big second fundamental form

## Status

`EXACT DIFFERENTIAL CRITERION / ROTUND COUNTEREXAMPLE / CONDITIONAL LEAF
THEOREM`.  Let `W` be a defect-one circuit of dimension `d=n-1`, and let

\[
 \omega_i=\frac{dy_i}{y_i}-dx_i.
\]

On the open set where these forms span `Omega_W^1`, their unique relation
defines the logarithmic cofactor map

\[
 \kappa_W:W\dashrightarrow\mathbf P^{n-1}.                \tag{0.1}
\]

Notes 433 and 440 prove that `kappa_W` is nonconstant and that its second
fundamental form is nonzero.  This gives

\[
 \dim\overline{\kappa_W(W)}\ge1.                           \tag{0.2}
\]

It does not give generic finiteness when `n>=3`.  Proper-rank rotundity and
the generically finite rank-`n-1` circuit projections do not improve (0.2).
An explicit smooth, additively free, multiplicatively free, properly rotund
surface has all rank-two circuit projections generically finite while its
cofactor map has one-dimensional image and one-dimensional generic fibres.

A positive-dimensional cofactor fibre supplies a constant **complex or
algebraic linear combination** of logarithmic residual forms.  It is a
weakly special leaf only when an additional rationality theorem turns that
combination into integer characters.  No standard logarithmic Gauss-map or
foliation theorem supplies that rationality for (0.1).

## 1. The cofactor map is not the standard logarithmic Gauss map

On a smooth open `U subset W` there is an exact sequence

\[
 0\longrightarrow\mathcal C\longrightarrow\mathcal O_U^n
 \mathbin{\mathop{\longrightarrow}^{(\omega_i)}}
 \Omega_U^1\longrightarrow0,                              \tag{1.1}
\]

and

\[
 \mathcal C=\kappa_W^*\mathcal O_{\mathbf P^{n-1}}(-1).  \tag{1.2}
\]

The differential of `kappa_W` is the second fundamental form

\[
 \mathrm {II}:\mathcal C\longrightarrow
 \Omega_U^1\otimes(\mathcal O_U^n/\mathcal C).            \tag{1.3}
\]

This is a classifying map for the relation line among the mixed forms
`dlog(y_i)-dx_i`.

By contrast, for `Y subset G_m^N` the ordinary logarithmic tangent Gauss map
is

\[
 \gamma_Y(y)=d(L_{y^{-1}})(T_yY)\in
 \operatorname {Gr}(\dim Y,\operatorname {Lie}G_m^N).     \tag{1.4}
\]

Its fibres keep the whole translated tangent space fixed.  The conormal
Gauss map used by Franecki--Kapranov and Weissauer keeps a covector in the
conormal bundle fixed.  Neither is (0.1): the additive terms `dx_i` are
essential, and fixing one relation among the `omega_i` does not fix `T_wW`.

Therefore the standard implication

```text
positive-dimensional logarithmic tangent-Gauss fibre
    => positive-dimensional group stabilizer
```

cannot be imported for `kappa_W`.

## 2. Exact generic-finiteness criterion

Since both source and target of (0.1) have dimension `d=n-1`, the following
conditions are equivalent:

1. `kappa_W` is generically finite onto its image;
2. `dim kappa_W(W)=d`;
3. `rank(d kappa_W)=d` at the generic point;
4. the top exterior power `wedge^d II` is nonzero at the generic point.

After resolving the rational map on a projective model, put

\[
 L=\kappa_W^*\mathcal O(1)=\mathcal C^\vee.               \tag{2.1}
\]

Then generic finiteness is also equivalent to `L` being big for the linear
series defining `kappa_W`; when the resolved map is a morphism this is
equivalent to

\[
 c_1(L)^d>0.                                               \tag{2.2}
\]

Note 440 proves only `II != 0`, equivalently `rank(d kappa_W)>=1`.  On a
curve this is enough, so for `n=2` the nonconstant cofactor map is
generically finite.  For `n>=3`, the missing statement is the full-rank or
bigness assertion (2.2).

Proper-rank rotundity controls the ranks of

\[
 d[M]|_{T_wW}:T_wW\longrightarrow T_{[M](w)}G_r           \tag{2.3}
\]

for fixed integer matrices `M`.  It does not control derivatives of the
kernel line in (1.1), hence gives no exterior-power bound on `II`.

## 3. A properly rotund counterexample

It is enough to work in arity three.  Choose vectors

\[
 \alpha,\beta,\gamma\in\overline{\mathbf Q}^{\,3}
\]

such that

\[
 \alpha\cdot\gamma=\beta\cdot\gamma=0,                   \tag{3.1}
\]

the coordinates of `alpha` are linearly independent over `Q`, and the
coordinates of `gamma` are linearly independent over `Q`.  For example take

\[
 \alpha=(1,\sqrt2,\sqrt3),\qquad
 \gamma=(-\sqrt2-\sqrt{15},1,\sqrt5),                    \tag{3.2}
\]

and `beta=gamma cross alpha`.  Then (3.1) holds, and

\[
 \operatorname {span}_{\overline{\mathbf Q}}
 \{\alpha,\beta\}=\gamma^\perp
\]

contains no nonzero rational vector.

Let `a_1,a_2,a_3` be distinct algebraic numbers.  On the open subset of the
additive hyperplane

\[
 H=\{x:\alpha\cdot x=0\}\simeq\mathbf A^2               \tag{3.3}
\]

where the following functions are nonzero, put

\[
 \ell=\beta\cdot x,
 \qquad y_i=\ell-a_i\quad(1\le i\le3),                    \tag{3.4}
\]

and let `W` be their graph in `G_a^3 times G_m^3`.

### Proposition 3.1

The variety `W` has all of the following properties.

1. `W` is smooth and irreducible of dimension two.
2. It is additively free and multiplicatively free.
3. For every integer matrix `M` of rank `r<3`,
   `dim [M](W)>=r`.
4. Every rank-two map `[M]|_W` is generically finite.
5. The forms `omega_i` have generic rank two, but `kappa_W` factors through
   `ell:W->A^1`; it is nonconstant and has one-dimensional generic fibres.

### Proof

The first assertion is immediate from the graph construction.  A rational
linear form constant on `H` would be proportional to `alpha`; the
`Q`-linear independence of the coordinates of `alpha` excludes this, so
`W` is additively free.  If

\[
 \prod_i(\ell-a_i)^{m_i}
\]

is constant, its divisors at the three distinct points `a_i` give every
`m_i=0`; hence `W` is multiplicatively free.

Let `M` have rank `r<3`.  If the restriction of its additive part to `H`
had rank less than `r`, the rational row space of `M` would contain the
normal line `Qbar alpha`.  This would put `alpha` in a proper rational
subspace of `Qbar^3`, contrary to the independence of its coordinates.
Thus `Mx` already has image dimension `r`, proving proper-rank rotundity.
For `r=2` this equals `dim W`, so the restriction is generically finite.

Put

\[
 r(\ell)=\left(\frac1{\ell-a_1},
                 \frac1{\ell-a_2},
                 \frac1{\ell-a_3}\right).               \tag{3.5}
\]

Then

\[
 \omega_i=r_i(\ell)d\ell-dx_i.                            \tag{3.6}
\]

A direct calculation gives a kernel generator

\[
 c(\ell)=
 (r(\ell)\cdot\alpha)\beta+
 (1-r(\ell)\cdot\beta)\alpha.                            \tag{3.7}
\]

Indeed `r dot c=r dot alpha`, and therefore

\[
 (r\cdot c)\beta-c=-(1-r\cdot\beta)\alpha,               \tag{3.8}
\]

which vanishes as a one-form on `H`.  Generically this is the unique
relation, so the `omega_i` have rank two.  Formula (3.7) shows that `kappa_W`
factors through `ell` and its image lies in the projective line
`P(span{alpha,beta})`.

The map is nonconstant.  If the ratio of the two coefficients in (3.7)
were constant `lambda`, one would have an identity of rational functions

\[
 \sum_i\frac{\alpha_i+\lambda\beta_i}{\ell-a_i}=\lambda.  \tag{3.9}
\]

Taking `ell` to infinity gives `lambda=0`, and then residues at the distinct
`a_i` give `alpha_i=0`, a contradiction.  Hence the image has dimension
one and the generic fibre has dimension one. `\square`

This example already satisfies the finite circuit-projection conclusions of
Note 408.  Thus neither those finite covers nor freeness repair the failure
of generic finiteness.

## 4. A cofactor fibre need not be weakly special

In the example, a generic cofactor fibre is a component of

\[
 \ell=\ell_0.
\]

Its additive tangent line is annihilated by `alpha` and `beta`, hence is the
line spanned by `gamma`.  Since the coordinates of `gamma` are
`Q`-linearly independent, no nonzero integer additive character is constant
on that fibre.  Although every `y_i` is constant there, there is no nonzero
integer vector `m` for which both

\[
 m\cdot x=\text{constant},\qquad y^m=\text{constant}      \tag{4.1}
\]

hold.  The fibre is therefore not an exponential weakly special leaf.

The general differential obstruction is equally clear.  On an irreducible
cofactor fibre `F`, choose a projective chart in which the constant cofactor
line is represented by a constant vector `c`.  Then

\[
 \sum_i c_i\left(\frac{dy_i}{y_i}-dx_i\right)=0
 \quad\text{in }\Omega^1_{k(F)/k}.                        \tag{4.2}
\]

Analytically this integrates locally to

\[
 \sum_i c_i(\log y_i-x_i)=\text{constant}.                \tag{4.3}
\]

For arbitrary `c`, (4.3) is multivalued and nonalgebraic.  It is not an
algebraic character relation.

### Proposition 4.1 (rational cofactor fibres are special)

If the constant line of `F` is generated by a nonzero integer vector `m`,
then

\[
 m\cdot x=\text{constant},\qquad y^m=\text{constant on }F.\tag{4.4}
\]

If `F` contains a point `(a,e^a)`, the two constants are paired by
`y^m=e^{m dot a}`, so `F` lies in the corresponding exponential weakly
special locus.

### Proof

Equation (4.2) becomes `dlog(y^m)=d(m dot x)`.  On a normal projective model
of `k(F)`, an exact differential has a pole one order worse than its
primitive, whereas a logarithmic differential has only simple poles.
The pole comparison of Note 431 forces `m dot x` to be constant; then
`dlog(y^m)=0`, so `y^m` is constant in characteristic zero. `\square`

Proposition 4.1 is only conditional.  Positive-dimensional fibres of
`kappa_W` do not force their moving image point in `P^(n-1)` to be rational.
Proper-rank rotundity gives no such rationality, and the counterexample has
been arranged so that the generic fibre has none.

## 5. What the standard theorems actually say

The surrounding Gauss-map literature gives strong theorems for differently
typed maps.

1. Abramovich proves that a semiabelian subvariety modulo its connected
   stabilizer is of logarithmic general type.  His finite ordinary Gauss-map
   theorem is stated for smooth subvarieties of abelian varieties, where
   completeness is essential.
2. For a torus subvariety, the direct theorem recorded in Note 284 says that
   its ordinary logarithmic tangent Gauss map is generically finite exactly
   when its connected toric stabilizer is trivial.  It can still have
   exceptional positive-dimensional fibres.
3. Madani--Nisse define the generalized logarithmic Gauss map in arbitrary
   codimension and identify critical loci of logarithm/argument maps.  This
   does not identify the mixed cofactor map (0.1) or make its fibres group
   cosets.
4. Franecki--Kapranov attach a Gaussian degree to conormal cycles in a
   semiabelian variety and relate it to Euler characteristics.  Their map
   lives on a conormal Lagrangian, not on the relation line (1.1).
5. Weissauer proves for abelian varieties that nondominance of the conormal
   Gauss map is equivalent to invariance under a positive-dimensional
   abelian subvariety.  Again both properness and the conormal typing differ
   from the present mixed additive--multiplicative map.

None of these results proves `wedge^d II != 0` for `kappa_W`.

## 6. Exact image-dimension statement and remaining conjectures

For the actual minimal Schanuel circuit, the currently proved bounds are

\[
 1\le\dim\overline{\kappa_W(W)}\le n-1.                   \tag{6.1}
\]

The lower bound is Note 433; it is the strongest one implied by presently
available circuit geometry.  When `n=2`, it gives generic finiteness.  For
`n>=3`, Proposition 3.1 shows that proper-rank rotundity, freeness, and all
rank-`n-1` finite projections do not force a larger lower bound.

The following would be genuinely new inputs rather than consequences of
rotundity.

### Conjecture A (big cofactor line)

For a minimal Schanuel counterexample circuit,

\[
 \kappa_W^*\mathcal O(1)\text{ is big},                   \tag{6.2}
\]

equivalently `kappa_W` is generically finite.

### Conjecture B (rational degeneration)

If the generic cofactor fibre is positive-dimensional, then it contains a
positive-dimensional subvariety on which the cofactor relation is generated
by an integer vector.

Conjecture B plus Proposition 4.1 would produce a weakly special
subvariety, after which lower-arity minimality could become relevant.  The
counterexample shows Conjecture B is false for general properly rotund free
circuits; it would need an additional hypothesis specific to a generic
point on the exponential graph.

A more modest, exactly typed target is to prove

\[
 \operatorname {rank}(II)\ge q
 \quad\text{or equivalently}\quad
 \bigwedge^qII\ne0                                        \tag{6.3}
\]

from a new arithmetic or Hodge-theoretic structure.  This would give
`dim kappa_W(W)>=q`.  The finite circuit projections alone do not interact
with (6.3).

## 7. Effect on the exceptional-intersection route

The cofactor map remains useful, but only in its proved range.

1. Its nonconstancy supplies a moving algebraic carrier and a curve with
   two-sided height comparison, as in Note 433.
2. Its nonzero second fundamental form supplies the quadratic residual
   symbol of Note 440.
3. Restricting to a curve on which `kappa_W` moves makes the cofactor map
   finite on that curve, regardless of higher-dimensional generic fibres.
4. No present theorem turns a generic cofactor fibre into a weakly special
   leaf or gives a degree-`n-1` cofactor norm.

Thus the safe geometric input to the theta/interpolation program is the
moving cofactor **curve**, not a generically finite cofactor map on all of
`W`.  Any argument needing full-dimensional cofactor variation must state
(6.2) or (6.3) as an additional theorem and cannot attribute it to
proper-rank rotundity.

## 8. Verdict

`PROVED`: `kappa_W` is nonconstant, its image has dimension at least one,
and a rational constant cofactor fibre is contained in a weakly special
level set.

`DISPROVED FROM ROTUNDITY`: proper-rank rotundity, additive and
multiplicative freeness, and all finite circuit projections do not imply
that `kappa_W` is generically finite, nor that a positive-dimensional fibre
is weakly special.

`OPEN FOR THE MINIMAL COUNTEREXAMPLE`: bigness of the cofactor line, any
image-dimension lower bound greater than one, and rational degeneration of
positive-dimensional generic fibres.  These require structure beyond the
known finite-projection geometry.
