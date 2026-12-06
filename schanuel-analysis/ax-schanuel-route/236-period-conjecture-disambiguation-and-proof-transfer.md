# Period conjectures: disambiguation, proof anatomy, and transfer

## 1. Bibliographic correction

`arXiv:2611.01273v1` is Yuxin Lin, *Artinian reduction applied to the
Largest Intersection Problem*.  It is not a paper on the Grothendieck period
conjecture.  Its new theorem concerns the maximum zero-dimensional
intersection of linearly independent degree-`d` hypersurfaces and proves the
conjectured formula in the terminal range

```text
binom(m+d,d)-binom(d+2,2) < r <= binom(m+d,d).
```

The two period papers relevant to the present project are instead:

1. Ben Bakker and Jacob Tsimerman, *Functional Transcendence of Periods and
   the Geometric Andre--Grothendieck Period Conjecture*,
   `arXiv:2208.05182v2` (published 2025).
2. Gregorio Baldi, Gal Binyamini, and David Urbanik, *Algebraic Hodge generic
   points are dense*, `arXiv:2606.08882v3` (22 November 2026).

The first proves a function-field theorem.  The second is the genuinely new
2026 arithmetic specialization result, but only for relations of each fixed
degree.

## 2. Bakker--Tsimerman: what is proved

Let `V` be an admissible graded-polarizable integral variation of mixed Hodge
structures on an algebraic base `S`.  The flat comparison maps form a leaf
`Sigma_V` in an algebraic period torsor `Omega_V -> S`.  Its fibre group is
the algebraic monodromy group `G`, and

```text
dim Omega_V - dim S = dim G.
```

### THEOREM (period-torsor Ax--Schanuel)

If an algebraic subvariety `W` of `Omega_V` has a component `U` of
`W intersect Sigma_V` satisfying

```text
codim_W U < dim G,
```

then the projection of `U` to `S` is contained in a proper weak
Mumford--Tate subvariety.

Through Nori motives this implies the geometric Andre--Grothendieck period
conjecture over complex function fields:

```text
trdeg_k K(period functions of M)
    >= dim G_mot(M/C).
```

It does not prove the classical numerical Grothendieck period conjecture over
number fields.

## 3. How the Ax--Schanuel theorem is proved

The paper gives two proofs.

### 3.1 Flat-torsor proof

1. The Zariski closure of the flat leaf is identified with the full
   monodromy orbit, hence is an algebraic flat `G`-torsor.
2. Hodge theory implies that the algebraic monodromy group is *sparse*: every
   proper analytic Lie subgroup lies in a proper algebraic subgroup.
3. A general Ax--Schanuel theorem for flat principal bundles says that an
   intersection with defect smaller than `dim G` forces a drop of algebraic
   monodromy on the projected base.
4. Andre's monodromy criterion converts this drop into containment in a
   proper weak Mumford--Tate locus.

Thus the short proof is a clean composition

```text
atypical flat-leaf intersection
 -> monodromy drop
 -> weak Mumford--Tate exception.
```

### 3.2 O-minimal proof

The second proof inducts on

```text
(dim S, dim W-dim U, -dim U).
```

It parametrizes translates of `W` by a Hilbert scheme, takes the definable
quotient by monodromy, and applies point counting to the definable set of
group elements preserving the intersection dimension.  There are two cases:

1. A semialgebraic curve of translates exists.  Intersecting two distinct
   translates or sweeping by the curve produces a lexicographically smaller
   counterexample.
2. Only finitely many monodromy orbits occur.  Then the projection of `U` is
   definable and algebraic; full monodromy is impossible unless it lies in a
   proper weak Mumford--Tate locus.

This proof is qualitative.  It supplies no arithmetic height estimate at a
fixed algebraic point.

## 4. Exact relation to Schanuel

For multiplicatively independent `alpha_1,...,alpha_n`, take the relative
motive

```text
(G_m, {1,alpha_1,...,alpha_n})
```

over `Q(alpha_1,...,alpha_n)`.  Its periods include
`2*pi*i, log(alpha_1),...,log(alpha_n)`, and its motivic Galois group is an
extension of `G_m` by `G_a^n`, of dimension `n+1`.  The numerical
Andre--Grothendieck conjecture therefore gives

```text
trdeg_Q Q(alpha_i,log(alpha_i):1<=i<=n) >= n,
```

which is Schanuel in multiplicative form.

### BARRIER

Bakker--Tsimerman prove the function-field analogue of this statement.  The
passage from a Zariski-dense analytic section to one prescribed numerical
point is exactly the missing arithmetic specialization step; it cannot be
obtained by simply evaluating the functional theorem.

## 5. Baldi--Binyamini--Urbanik: the new 2026 result

For a quasi-projective family over a number field, algebraic points with the
generic Mumford--Tate group are analytically dense.  Under a large-monodromy
condition, for every fixed `delta`, algebraic fibres whose period matrices
have no exceptional relation of degree at most `delta` are also dense.  On
appropriate curves the authors obtain density-one statements and bounded
field degree.

### Proof mechanism

1. The Gauss--Manin connection is represented by a `G`-operator.
2. Logarithmic local solutions are tensorized with a nilpotent logarithm
   system so that their log-free coefficients become genuine `G`-functions.
3. An `N`-fold shifted self-product turns `N` hypothetical exceptional
   relations into codimension `N`.
4. Eliminating the fixed comparison matrix loses at most `n^2` dimensions;
   projecting to the log-free `G`-function vector loses at most one more.
   Taking `N=n^2+2` leaves a nontrivial bounded-degree relation.
5. The Bombieri--Andre height theorem excludes that relation at sufficiently
   small rational arguments of sufficiently large height.

The decisive ledger is

```text
N - n^2 - 1 > 0.
```

### QUANTIFIER BOUNDARY

The theorem says

```text
for each fixed delta, a dense set S_delta is good up to degree delta.
```

It does not produce a prescribed fibre, nor one algebraic fibre known to lie
in every `S_delta`.  Therefore it is not a proof of the full numerical period
conjecture.

## 6. Transfer to the present Schanuel route

### USEFUL

The period papers validate three structural choices already present here:

1. Work on the full comparison/trajectory torsor rather than only with ratios
   of period or exponential coordinates.
2. Interpret an excessive intersection as a drop of the algebraic symmetry
   group; this matches the exact radial-envelope classification in note 227.
3. Use several centres/self-products so that codimension survives elimination
   of comparison parameters; this is the period analogue of note 229.

Lin's paper contributes a different tool: Artinian reduction, Gorenstein
quotients, and Macaulay growth control terminal Hilbert tails.  Notes 213--214
show that it cannot directly close our terminal Ferrers problem because the
natural pre-crossing row space is not an ideal; the defect is precisely the
top-edge module.

### NOT YET TRANSFERABLE

The Bombieri--Andre theorem applies to fixed `G`-functions and fixed relation
degree.  Our exponential auxiliary is an `E`-function system whose rank and
terminal degree grow.  Moreover the current obstruction is a saturated
near-full Plucker/Smith slope, not the existence of one bounded-degree scalar
relation.  Consequently neither period paper proves Target 4.2 of note 229 or
the terminal Ferrers matching left by note 235.

### SHARP LESSON

The geometric part of the Schanuel strategy is now closely parallel to the
proved function-field period theorem.  The missing step is arithmetic, not a
new period-domain geometry theorem:

```text
large terminal image
+ matched lower-set integral model
+ uniform saturated partial-minor height
=> numerical specialization contradiction.
```

## 7. November 2026 E-function update

Adamczewski--Faverjon, *The Siegel--Shidlovskii Method Revisited*,
`arXiv:2611.02907`, proves a general Siegel--Lang type algebraic
independence measure for an arbitrary algebraically independent subfamily
of values of a fixed E-function differential system at an algebraic point.
Its useful proof innovation is to insert all functional relations as fixed
rows of the preparation matrix and use Pade rows only for the small-value
part.

This does not directly address the algebraic-direction core

```text
alpha, exp(a_1 alpha),...,exp(a_m alpha),
```

because a counterexample has transcendental `alpha`, and our auxiliary
system and truncation degree grow with the parameters.  The constants in
the E-function measure are not uniform in such a growing system.  Note 241
nevertheless imports the preparation-matrix architecture: quotient the
fixed envelope relations first, then factor the active Laurent-frequency
rows through Newton/Pascal coordinates.  The remaining issue is the global
pointed Rees boundary map, not an unavailable scalar E-value estimate.
