# Semi-infinite Plucker and fusion-product audit

## 1. The located proof technology

Feigin and Makedonskyi, *Semi-infinite Plucker relations and Weyl modules*,
construct the homogeneous coordinate ring of a type-A semi-infinite flag
variety, identify it with a direct sum of dual global Weyl modules, and give a
monomial basis and character formula:

https://arxiv.org/abs/1709.05674

The most relevant part is their proof of Proposition 3.14. It has the exact
shape missing from the orbit-minor problem:

1. order basis labels by multisets of lowering operators;
2. expand proposed fusion-basis elements in a Plucker/tensor basis;
3. discard lower and non-dense summands by triangularity;
4. recursively prove that the dense transition matrix is nondegenerate;
5. factor the next determinant as a power of the preceding determinant times
   local transition determinants.

Their semi-infinite Plucker relations provide global straightening across
current degrees. This is precisely the mechanism capable of cancelling local
block contents which do not cancel under independent inversion.

Chari and Venkatesh, *Demazure modules, Fusion products and Q-systems*, prove
parameter independence and monomial-basis/short-exact-sequence results for
current-algebra fusion products, including the `sl_2` case:

https://arxiv.org/abs/1305.2523

## 2. Match with the orbit calculation

The following features line up:

- orbit-node coefficients are exponential-polynomial evaluation functions;
- distinct spectral ratios give parameter-independent computed ranks;
- collision at `q=1` lowers the raw evaluation rank;
- the additive-degree Rees filtration is analogous to the current-degree
  fusion filtration;
- the target basis is indexed by colored excursions/flag monomials;
- ordinary Plucker relations must perform exchanges globally;
- Casoratian factors play the role of nondegenerate evaluation-parameter
  transition matrices.

The exact `A=1` determinant `-q^8(q-1)^25` is a finite instance of this
transition-matrix pattern.

## 3. Why the theorem cannot yet be cited as the proof

No current-algebra module has yet been identified whose relevant weight space
is exactly the orbit-minor coefficient span. In particular:

1. the substitution `Z=mU+V` on the quadratic curve is not yet expressed as
   a standard current-algebra evaluation action;
2. the flag Hilbert series `C=1+2zC^2+zC^3+z^2C^4` has not been matched to a
   Weyl/Demazure character specialization;
3. the orbit column right stabilizer is scalar from `A=2`, so any module
   action exists only after passing to exterior relations;
4. the cited results are over fields/complex representations and do not by
   themselves give the integral localization needed for the adelic budget.

Therefore fusion-product parameter independence is a proof template and a
candidate identification, not a completed lemma.

## 4. Concrete adaptation target

Construct a finite analogue of the Feigin--Makedonskyi transition basis:

```text
colored flag excursion B
    -> a linear combination F(B) of orbit maximal minors.
```

Order `B` by the first additive layer where its tail inequality is strict.
The desired expansion has the form

```text
F(B) = structural_unit(B) * x^B
       + lower flag monomials,                            (1)
```

over the localization by `q(q-1)` and Euler factors. Dense transition blocks
in (1) should be the exponential-polynomial Casoratians. The four cases in

```text
C = 1 + 2zC^2 + zC^3 + z^2C^4
```

are the candidate induction branches for the labels `B`.

Proving (1) gives the needed global Plucker straightening, avoids blockwise
content multiplication, and directly establishes localized surjectivity of
the coefficient map.

There is now evidence that one fixed family `F(B)` may be too strong.  At
`A=2`, a 211-minor basis selected at `q=2` loses rank at `q=-1`, although the
full minor map remains surjective; a basis selected at `q=-1` covers that
point.  The invariant target is therefore the unit Fitting ideal generated
by several transition charts.  See `PLUCKER-CHART-COVER-TARGET.md`.

The flag target itself now has a local `sl_2` refinement. At a path step of
total block exponent `t`, its `t+1` colors are the standard monomial basis of
`Sym^t(K^2)`. Filtering by excursion height decomposes the target into these
local symmetric-power blocks, which are the precise candidates for the
evaluation-module transition matrices in Proposition 3.14. See
`FLAG-HEIGHT-TRANSFER-RECURRENCE.md`.

There is also a more concrete standard-monomial label. The flag dimensions
are exactly the linear-extension numbers of the A3 periodic-wall tableaux:
`2 x 2n` tableaux with vertical comparisons removed in every even column.
Both families pass through the same constrained-Dyck-path model. Adjacent
swaps of incomparable tableau cells are natural candidates for the required
Plucker straightening moves; see `PERIODIC-WALL-TABLEAU-INTERFACE.md`.
