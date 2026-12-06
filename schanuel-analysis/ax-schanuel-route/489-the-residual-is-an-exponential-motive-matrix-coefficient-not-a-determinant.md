# The residual is an exponential-motive matrix coefficient, not a determinant

## Status

`IMPORTED`: exponential Nori motives provide Betti, de Rham, comparison,
`D`-module, and `ell`-adic realizations for algebraic potentials.
`THEOREM` identifying `y exp(-x)-1` as a framed matrix coefficient over the
circuit function field.  `BARRIER` to turning that coefficient into a full
period determinant or an adelic Fitting morphism.

## 1. Correction to the irregular-object boundary

Fresan--Jossen construct a neutral `Q`-linear Tannakian category of
exponential motives.  For a variety with regular potential `(X,f)`, its Betti
realization is rapid-decay cohomology, its de Rham realization is exponentially
twisted algebraic de Rham cohomology, and there is a comparison isomorphism.
Their theory also has `D`-module and `ell`-adic realizations.

Thus Note 488's missing object is not an archimedean exponential motive as
such.  That category already exists.  The missing structure is an **integral,
framed, relative arithmetic realization** converting one selected period
matrix coefficient into a finite-place Fitting morphism.

## 2. The residual as an explicit period coordinate

Let `W` be the defect-one circuit and put

\[
 K=\overline{\mathbf Q}(W).                                      \tag{2.1}
\]

For a coordinate `x_i in K`, the exponential motive of a point with
potential `-x_i` is a rank-one object `E^(-x_i)` whose comparison period at
the selected complex embedding is

\[
 \operatorname{per}(E^{-x_i})=e^{-x_i}.                           \tag{2.2}
\]

In the direct sum

\[
 M_i=E^{-x_i}\oplus\mathbf 1,                                    \tag{2.3}
\]

pair the de Rham vector `(y_i,-1)` with the Betti covector `(1,1)`.  The
resulting framed comparison coefficient is

\[
 F_i=y_i e^{-x_i}-1=e^{h_i}-1.                                   \tag{2.4}
\]

At the selected exponential-graph point, `F_i(p)=0`; moreover

\[
 dF_i|_p=dh_i=\omega_i.                                           \tag{2.5}
\]

Hence both the first residual and, after contraction with the moving cofactor,
the quadratic form of Note 440 occur inside the period matrix of an explicit
relative exponential motive.  The analytic cone (4.2) of Note 488 is the
vanishing of this framed coefficient.

## 3. Why it cannot be a full period determinant

The comparison map

\[
 \operatorname{comp}:M_{i,B}\otimes\mathbf C
 \mathbin{\widetilde\longrightarrow}
 M_{i,dR}\otimes_K\mathbf C                                      \tag{3.1}
\]

is an isomorphism at every embedding.  In full Betti and de Rham bases its
determinant is nonzero.  Algebraic changes of either basis multiply that
determinant by nonzero algebraic scalars; they can never turn it into the
vanishing scalar (2.4).

Therefore `F_i` is necessarily one of the following equivalent objects:

1. a matrix coefficient between selected nonbasis vectors;
2. a Pluecker coordinate of a rectangular framed period map; or
3. a bordered minor which omits complementary comparison directions.

The determinant functor completes the missing directions and restores a
nonzero comparison determinant, exactly as complete Hasse jets restore the
Cartier pivots in the finite-place calculations.  This is the period-category
version of the splitting barriers in Notes 461, 474, and 488.

## 4. What the existing realizations do not supply

The exponential-motive category gives a rational Betti space, a `K`-de Rham
space, and their complex period pairing.  Its `ell`-adic realization records
exponential sums after reduction.  These facts do not provide:

1. a single integral comparison lattice whose determinant has finite-place
   valuations matching the complex coefficient (2.4);
2. a canonical Betti path/covector selecting `(1,1)` after continuation to
   the isolated point `p`;
3. a coherent motivic morphism equal to multiplication by `F_i`; or
4. a product formula for a period matrix coefficient at the transcendental
   embedding `K -> C` defined by `p`.

The vanishing of one coefficient of an invertible period matrix does not make
the motive singular and creates no torsion cohomology.  Turning it into a cone
would require promoting a period relation at one embedding to a motivic
morphism; that is precisely an exponential-period specialization statement,
not a formal consequence of the category.

## 5. Refined coupling target

The theta reservoir should be coupled not to the determinant of `M_i`, but to
the framed rectangular comparison map containing the rows (2.4).  The exact
target is:

### TARGET 5.1 (framed exponential-period Fitting bridge)

Construct a source-saturated rectangular map over the circuit function field
whose complex Pluecker coordinate contains the selected coefficients
`F_i=e^(h_i)-1`, whose theta/Kronecker block is the full-rank reservoir of
Note 485, and whose local integral models have Fitting norms governed by the
Katz--Mahler matrices of Note 487.  Completing the rectangular map must not
restore a unit minor independent of the selected residual.

This formulation supplies the previously missing common category: both the
residual and theta block are period/connection objects.  It also identifies
the new obstruction exactly: preserve a selected **matrix coefficient** under
adelic saturation, rather than asking an ordinary determinant line to remember
an extension.

## 6. Relation to Schanuel

An exponential-period conjecture strong enough to say that the isolated
vanishing (2.4) comes from a motivic subobject would already contain a major
part of the numerical specialization problem and cannot be assumed.  The
purpose of Target 5.1 is instead to seek the narrower quantitative statement
needed by the Ax--Schanuel interpolation ledger, using the special defect-one
circuit and the already-proved theta rank rather than a general period
conjecture.

