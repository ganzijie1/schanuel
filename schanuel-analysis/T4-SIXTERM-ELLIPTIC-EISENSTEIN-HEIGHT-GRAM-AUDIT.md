# T4 six-term elliptic Eisenstein height/Gram audit

## 0. Verdict

For the universal Tate form

```text
E_z: y^2+xy+zy=x^3,
z=t^7/c(t)^3,
c(t)=1-At-bt^2,
```

the corrected class

```text
eta=3{U,V}+7{t,U/V} in CH^2(E,2)
```

has an explicit nonzero elliptic Eisenstein regulator.  The available primary
literature does **not**, however, give it a canonical positive biextension
height whose pullback to the `(A,b)` directions is a strictly positive
`2 x 2` all-place Gram matrix.

There are five independent reasons.

1. The Hodge extension of a `CH^2(E,2)` class has kernel `H^1(E)(2)`, of
   weight `-3`.  The classical Poincare/self-dual biextension curvature
   theorem is for a polarized variation of weight `-1`; it cannot be applied
   after merely calling `eta` an Eisenstein normal function.
2. At a fixed base point `t`, every Hermitian metric pulled back from the
   one-dimensional modular parameter `z` has coefficient Gram of rank at
   most one.
3. The July 2026 version of Burgos Gil--Goswami--Pearlstein's general
   higher-cycle theory does apply to a pair of `CH^2(E,2)` cycles, but its
   first height vanishes in this case by Proposition 5.20.  Its second height
   has no stated positivity theorem, and the authors explicitly describe
   both heights as archimedean components of an as-yet-ununderstood global
   height.
4. The actual class has nonzero rational Eisenstein boundary at the `I_21`
   cusp, so it is not an unramified global motivic class on the elliptic
   surface.  The algebraic regulator does give an admissible higher normal
   function on the punctured base, with this boundary as a nonzero
   singularity, but its height jump is extra data, not a consequence of
   generic-fiber regulator formulae.
5. Known syntomic and `p`-adic elliptic-polylogarithm formulae compute
   realizations/regulators, not the missing nonarchimedean local terms of a
   positive real height.  Their hypotheses also do not cover all of the bad
   places of this pencil.

An **integrated candidate** built from a positive modular density would be
strictly positive because the two tangent functions are independent.  That
is a useful design lemma, not a height theorem: no cited result identifies
that candidate with the height of `eta`, supplies its finite terms, or gives
the normalization required by Common--Roy.

```text
ELLIPTIC_EISENSTEIN_REGULATOR:                 EXPLICIT_NONZERO
CLASSICAL_WEIGHT_MINUS1_BIEXTENSION_APPLIES:   FALSE
POINTWISE_MODULAR_COEFFICIENT_GRAM_RANK:        AT_MOST_ONE
BGGP_2026_HT1_FOR_CH2_E2_ON_A_CURVE:           ZERO
BGGP_2026_HT2_POSITIVITY:                       NOT_PROVED
ALL_PLACE_HIGHER_HEIGHT:                        NOT_CONSTRUCTED
ETA_I21_EISENSTEIN_BOUNDARY:                    NONZERO_+/-7
PUNCTURED_BASE_HIGHER_NORMAL_FUNCTION:           ADMISSIBLE_WITH_SINGULARITY
LEVEL3_ODD_BOUNDARY_KERNEL:                      ZERO
STRICT_CANONICAL_2X2_GRAM:                      NOT_PROVED
SCHANUEL_PROVED:                                FALSE
```

## 1. The exact Hodge type of the fiber class

For a smooth elliptic fiber, the regulator of

```text
eta in CH^2(E,2)=H_M^2(E,Q(2))
```

lies in `H_D^2(E,Q(2))`.  Its extension part is

```text
Ext^1_MHS(Q(0),H^1(E,Q)(2)).                    (1.1)
```

Since `H^1(E)` has weight one, the Tate twist has weight

```text
1-2*2=-3.                                       (1.2)
```

This is an odd polarized variation, but it is not the weight-minus-one
variation appearing in the classical Poincare biextension.  Pearlstein--
Peters explicitly Tate-twist their middle variation to weight `-1` before
stating the self-dual curvature formula.  Such a twist changes the endpoint
types as well; it does not turn (1.1) into a classical biextension with
graded weights `(0,-1,-2)`.

The classical theorem therefore proves neither a height for `eta` nor a
positive coefficient Gram.  This type issue is separate from the already
proved identity of its regulator component with `27 D_E(P)`.

There is a second distinction.  The extension (1.1) is a Deligne/mixed-Hodge
regulator class represented modulo the integral period lattice.  Pairing a
representative with a chosen Betti/de Rham direction produces an
elliptic-dilogarithm regulator value.  It does not canonically choose a real
lift, a dual extension, or a quadratic norm.  Nonvanishing of `27 D_E(P)` is
therefore not positivity of a height.

## 2. What the modular tangent calculation actually proves

The two coefficient derivatives are

```text
f_A(t)=partial_A log z=3t/c(t),
f_b(t)=partial_b log z=3t^2/c(t).               (2.1)
```

They are linearly independent as rational functions.  For distinct regular
points `t_1,t_2`, their evaluation matrix has determinant

```text
det [[f_A(t_1),f_b(t_1)],
     [f_A(t_2),f_b(t_2)]]
 = 9*t_1*t_2*(t_2-t_1)/(c(t_1)c(t_2)),          (2.2)
```

which is nonzero when `t_1 t_2 c(t_1)c(t_2)(t_2-t_1)` is nonzero.

But at one fixed `t`, the pullback of any scalar Hermitian density
`rho(z)|d log z|^2`, with `rho>=0`, is

```text
rho(z(t)) * [f_A(t),f_b(t)]^* [f_A(t),f_b(t)].   (2.3)
```

This matrix is an outer product and has determinant zero.  Thus the
one-dimensionality of `X_1(3)` prevents pointwise strict `2 x 2` positivity.

If a positive measure `dmu(t)` with support containing at least two regular
values were independently supplied, then

```text
G_ij = integral rho(z(t)) f_i(t) conjugate(f_j(t)) dmu(t)  (2.4)
```

would be positive definite whenever `rho>0` on a set on which `t` is not
constant.  Indeed, its quadratic form is the integral of
`rho |alpha f_A+beta f_b|^2`; by (2.1), vanishing on such a set forces
`alpha+beta t=0` identically and hence `alpha=beta=0`.

Equation (2.4) is only a conditional functional-analytic construction.  No
primary source reviewed here identifies the Eisenstein higher height with
this integral, chooses `dmu` canonically, or controls the cusp and orbifold
boundary terms.  In particular, it cannot be entered as an arithmetic gain
in the proof ledger.

## 3. The 2026 higher-cycle height theorem

The newest directly relevant construction is Burgos Gil--Goswami--
Pearlstein, *Height Pairing on Higher Cycles and Mixed Hodge Structures II*,
arXiv:2410.17167v3 (8 July 2026).  It attaches a framed mixed Hodge structure
and two real heights `ht_1,ht_2` to properly intersecting refined cycles

```text
Z in Z^p(X,n)_00, W in Z^q(X,n)_00,
p+q=dim(X)+n+1.                                  (3.1)
```

For `X=E`, `n=2`, and `p=q=2`, condition (3.1) is satisfied.  Proposition
5.20 states that `ht_1(Z,W)=0` whenever `p,q>dim(X)`.  Here

```text
p=q=2 > dim(E)=1,
```

so

```text
ht_1(eta,W)=0                                    (3.2)
```

for every admissible partner `W` in this same typed construction, including
a putative self/dual copy of `eta` after arranging proper intersection.
Consequently `ht_1` cannot produce any positive coefficient Gram.

The second invariant `ht_2` is not covered by Proposition 5.20, so (3.2)
does not prove that every archimedean higher height vanishes.  But the paper
does not prove that `ht_2` is nonnegative or positive definite on cycle
spaces, does not compute it for this `Gamma_1(3)` class, and does not prove
that its `(A,b)` Hessian is (2.4).  More decisively for the present goal, the
authors state that both heights should be regarded as archimedean components
of an as-yet-ununderstood global height.  They also note that the
archimedean component alone is not invariant under rational equivalence.

The paper's own polylogarithm examples confirm that `ht_2` is a signed
period, not a norm: Example 2.28 expresses it through the single-valued
polylogarithms `D_b(z)`.  For even `b`, these change sign under complex
conjugation.  Thus no general semipositivity principle for `ht_2` can be
extracted from the definition; positivity for this particular Eisenstein
family would be a new theorem.

This new paper expands the category in which the missing object may live,
but does not close the positivity or all-place gates.

## 4. Why the known global and p-adic theories do not fill the gap

### 4.1 Higher arithmetic intersection

Burgos Gil--Goswami's *Higher Arithmetic Intersection Theory* constructs a
global higher height pairing for complementary higher cycles whose **real
regulator class is zero**.  The present class was selected precisely because
its real Eisenstein regulator and rank-two derivative are nonzero.  It is
therefore outside the stated zero-regulator height domain unless a new
complementary cycle-level cancellation is constructed.  No such cancellation
or dual owner is currently available.

### 4.2 Syntomic and p-adic elliptic polylogarithms

Kings and Bannai--Kings describe syntomic/etale realizations of Eisenstein
classes over ordinary modular loci.  Bannai--Kobayashi--Tsuji give explicit
`p`-adic elliptic-polylogarithm specializations for CM elliptic curves with
good reduction above an unramified prime `p>=5`.  These are regulator or
realization formulae.  They do not assert that their values are local terms
of a real, sign-positive biextension height for (1.1).

The six-term pencil is generically non-CM and requires simultaneous control
at its bad primes (in particular `2,3,7` and the discriminant prime recorded
in the fibration ledger).  The cited CM/good-reduction or ordinary-locus
formulae therefore cannot be summed into the required global height.

The effectiveness theorem for height jumps of Burgos Gil--Holmes--de Jong is
also not a substitute: it assumes a variation of polarized Hodge structures
of weight `-1` and type `(-1,0),(0,-1)`, whereas (1.1) has kernel weight
`-3`.

### 4.3 The nonzero `I_21` Eisenstein boundary

The separate regular-model calculation at `t=0` gives

```text
partial_0(eta)=+/-7 Phi_1 != 0,                       (4.1)
```

in the rational winding quotient of the localization target.  Equivalently,
on each of the 21 components the tame symbol is, up to a two-primary sign,
the seventh power of an oriented component coordinate.  Hence `eta` does
not extend across the `I_21` fiber even rationally, and multiplying it by a
nonzero integer does not remove the obstruction.

This is exactly the kind of cusp integrality obstruction computed by
Schappacher--Scholl for Eisenstein symbols.  It is also compatible with the
modular parameter: near `t=0`, `c(0)=1` and

```text
ord_t(z)=ord_t(t^7/c^3)=7,
```

so the map to the modular cusp has ramification seven.  The exact
normalization relating the Schappacher--Scholl `B_3` boundary to the explicit
winding `7` is not identified, because the decomposable correction in `eta`
also contributes.  Only nonvanishing is used here.

Equation (4.1) has two precise consequences for heights.

1. The generic-fiber normal function cannot be treated as a regular global
   motivic section over the compactified `t`-line.
2. A nonzero boundary does not violate logarithmic admissibility.  The
   standard algebraic higher-cycle regulator supplies, after a multiple if
   necessary, an admissible higher normal function on the punctured disk;
   (4.1) is its nonzero singularity.  Its Lear/height jump still has to be
   constructed and computed in the relevant higher-weight theory.  The
   weight-minus-one effectiveness theorem does not apply to the
   weight-minus-three middle in (1.1), so neither the sign nor the size of
   this jump is currently known.

Thus (4.1) is not a prospective positive finite contribution; at present it
is an uncancelled localization obstruction.  A viable owner must add a
second generic-fiber symbol with boundary `-/+7 Phi_1` while preserving the
cup identity and the rank-two derivative.

There is also a strict level-three limitation.  On the three torsion
sections `O,P,-P`, inversion splits the degree-zero divisor space into the
even line `(-2,1,1)` and odd line `(0,1,-1)`.  Schappacher--Scholl's `B_3`
boundary vanishes on the even line and is nonzero on the odd line because

```text
B_3(0)=0, B_3(1/3)=1/27, B_3(2/3)=-1/27.
```

The detected regulator `27D_E(P)` is odd.  Hence within the rational odd
level-three Eisenstein sector, boundary cancellation also cancels the
detected regulator.  Any successful correction must use a decomposable,
higher-level, regulator-kernel, or non-Eisenstein class.  The argument does
not exclude those larger `K2` sectors.

## 5. Exact remaining theorem

The viable Eisenstein route now has a sharper target.  It must construct:

1. a second framed higher cycle or a canonical dual of `eta` in the correct
   `CH^2(E,2)` family category;
2. a nonzero `ht_2`-type or new self-dual height and a proof that its
   coefficient Hessian equals, or dominates, a positive integral such as
   (2.4);
3. vertical extensions at `I_21`, `IV*`, and all seven `I_1` fibers;
4. compatible finite local terms at every bad place and a product formula;
5. an explicit lower eigenvalue after the integral lattice indices `3,7,49`
   and the symmetric-theta Smith cost; and
6. a same-owner comparison to the Common--Roy endpoint.

Until these are proved, the modular rank-two derivative remains genuine and
useful, but it is not a positive arithmetic Gram.

## 6. Primary sources

- G. Pearlstein and C. Peters, *Differential Geometry of the Mixed Hodge
  Metric*, especially the weight-`-1` twist and the self-dual biextension
  curvature formula in Section 8:
  <https://arxiv.org/abs/1407.4082>.
- J. I. Burgos Gil, D. Holmes and R. de Jong, *Singularities of the
  Biextension Metric for Families of Abelian Varieties*, Theorem 1.5:
  <https://arxiv.org/abs/1604.00686>.
- J. I. Burgos Gil, S. Goswami and G. Pearlstein, *Height Pairing on Higher
  Cycles and Mixed Hodge Structures II*, Proposition 5.20 and the discussion
  of the missing global height in the introduction:
  <https://arxiv.org/abs/2410.17167>.
- J. I. Burgos Gil and S. Goswami, *Higher Arithmetic Intersection Theory*:
  <https://arxiv.org/abs/1712.10150>.
- K. Bannai, S. Kobayashi and T. Tsuji, *On the de Rham and p-adic
  Realizations of the Elliptic Polylogarithm for CM Elliptic Curves*:
  <https://www.numdam.org/articles/10.24033/asens.2119/>.
- G. Kings, *Eisenstein Classes, Elliptic Soule Elements and the l-adic
  Elliptic Polylogarithm*:
  <https://arxiv.org/abs/1304.7161>.
- K. Bannai and G. Kings, *p-adic Elliptic Polylogarithm, p-adic Eisenstein
  Series and Katz Measure*:
  <https://arxiv.org/abs/0707.3747>.
- J. Sprang, *The Syntomic Realization of the Elliptic Polylogarithm via the
  Poincare Bundle*:
  <https://arxiv.org/abs/1802.04999>.
- N. Schappacher and A. J. Scholl, *The Boundary of the Eisenstein Symbol*
  (including the published correction to Proposition 3.2):
  <https://archive.mpim-bonn.mpg.de/id/eprint/3116/> and
  <https://www.dpmms.cam.ac.uk/~ajs1005/preprints/bdy_of_eisenstein_corr.html>.
- P. Brosnan, G. Pearlstein and C. Schnell, *The Locus of Hodge Classes in
  an Admissible Variation of Mixed Hodge Structure*, especially the
  higher-Chow regulator construction of admissible higher normal functions:
  <https://math.umd.edu/~pbrosnan/Papers/bps.pdf>.

## 7. Reproducibility

Run

```text
python computations/check_t4_sixterm_elliptic_eisenstein_height_gram.py
python computations/check_t4_sixterm_eta_i21_vertical.py
```

The checker verifies the Hodge weight, the higher-cycle dimension condition,
the forced `ht_1` vanishing, pointwise rank one, the two-point determinant,
and a positive discrete integrated Gram at two regular sample points.  The
second checker verifies the independent 21-component calculation and the
nonzero winding boundary `+/-7`.
