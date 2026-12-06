# Why the geometric period theorem does not specialize the cylinder

## Status

- `THEOREM` (Bakker--Tsimerman): the Andre--Grothendieck inequality holds
  for periods as meromorphic functions over complex function fields.
- `APPLICATION`: the universal toric 1-motive on `Y` has no unexpected
  algebraic-coefficient **functional** relation among its logarithms.
- `BARRIER`: this does not exclude a `Qbar`-rational logarithm line above
  one numerical generic point of `Y`.

## 1. The exact theorem

Let `k` be the function field of a complex algebraic variety, let

```text
k subset K subset k_gamma^an,       K/k finitely generated,
```

and let `M` be a Nori motive over `K`.  Bakker--Tsimerman, Theorem 4.25,
prove

```text
trdeg_k K(period functions of M)
    >= dim G_mot(M/C).                                  (1.1)
```

The target field `k_gamma^an` is a field of meromorphic germs.  In
particular, the constants of the theorem are already `C`; (1.1) measures
variation of functions, not algebraic independence of their values at one
complex embedding.

Their geometric input is Theorem 1.3.  For an admissible variation `V` on
`S`, let `Sigma_V` be its flat comparison leaf in the algebraic period
torsor `Omega_V`, whose relative dimension is the algebraic monodromy
dimension `dim G`.  If `U` is a component of `W intersect Sigma_V` and

```text
codim_W U < dim G,                                      (1.2)
```

then the projection of `U` is contained in a proper weak Mumford--Tate
subvariety.  The proof is therefore a functional Ax--Schanuel theorem: an
intersection persisting along an analytic set forces monodromy to drop.

## 2. What it proves for the universal toric 1-motive

On a dense open part of `Y subset G_m^m`, consider

```text
M_univ=[Z -> G_m^m],             1 |-> t=(t_1,...,t_m).
```

After passing to a simply connected analytic open set, its comparison
matrix contains branches

```text
ell_i(t)=log t_i.
```

If algebraic numbers `c_i` satisfied

```text
sum_i c_i ell_i(t)=0                                 (2.1)
```

as a meromorphic identity, differentiation would give

```text
sum_i c_i dt_i/t_i=0.
```

Thus `Y` would have a constant logarithmic conormal, and exponentiating
the corresponding rational relations when they are motivic puts `Y` in a
proper torus coset.  The period-torsor theorem packages the same conclusion
as a monodromy drop.  This is the functional statement that is already
available.

## 3. The cylinder relation is not functional

The remaining cylinder of Note 288 consists of

```text
x=alpha a,          a in Qbar^m with Q-independent coordinates,
y=exp(x),           y generic in Y over Qbar,
dim Y=m-2,          Stab(Y) finite.                       (3.1)
```

At the selected embedding `Qbar(Y) -> C`, `t |-> y`, the chosen logarithm
column obeys

```text
a_j x_i-a_i x_j=0.                                      (3.2)
```

But (3.2) is not an identity among the functions `log t_i` on an analytic
open part of `Y`.  Replacing the numerical generic point `y` by the
function-field generic point `t` therefore destroys precisely the relation
that must be excluded.

There is no specialization map fixing the complex constants

```text
C(Y) -> C
```

that sends the transcendental coordinate functions injectively to the
numbers `y_i`: every element of the target is already a constant over `C`.
The actual embedding `Qbar(Y) -> C` fixes only `Qbar`, and is exactly the
arithmetic embedding appearing in the still-conjectural numerical
Andre--Grothendieck statement.

## 4. Why genericity of `y` does not spread the relation

Algebraic genericity says that every polynomial over `Qbar` vanishing at
`y` vanishes on `Y`.  It says nothing analogous for analytic functions such
as

```text
t |-> a_j log(t_i)-a_i log(t_j).
```

Such a function may vanish at an isolated point whose coordinates are
generic over `Qbar`.  Proving that this cannot happen in the configuration
(3.1) is the numerical transcendence problem, not a consequence of the
definition of a generic algebraic point.

Equivalently, in the exponential graph consider

```text
W=L_a x Y,       L_a=C a subset G_a^m.
```

Then `dim W=m-1`, and `(x,y)` is an isolated component of
`W intersect Graph(exp)`.  Functional Ax--Schanuel controls analytic
families of such intersections.  For a zero-dimensional component, the
period-torsor conclusion can shrink the projected base to the point itself;
this is a vacuous monodromy drop and gives no height or field-degree
restriction on `(x,y)`.

## 5. Bounded-degree specialization does not bridge the gap

The 2026 Baldi--Binyamini--Urbanik theorem used in Note 236 produces many
algebraic fibres with no exceptional relation up to each fixed degree.
It neither treats the prescribed transcendental generic embedding (3.1)
nor supplies one fibre simultaneously good in all degrees.  Hence it cannot
specialize (1.1) to (3.2).

A usable specialization theorem here would have to say substantially more:

```text
for every Qbar-generic embedding Qbar(Y) -> C,
the comparison point of M_univ has no new Qbar-linear relation. (5.1)
```

For the toric 1-motive, (5.1) is Target 3.1 of Note 288 and is already a
special case of the numerical generalized period conjecture equivalent to
the desired Schanuel statement.

## 6. Consequence for the proof route

The Bakker--Tsimerman theorem fully validates the geometric half of the
route:

```text
positive-dimensional period relation
 -> monodromy drop
 -> torus-coset / stabilizer structure.
```

Notes 246, 281, and 284 have already exhausted that output.  The residual
point is deliberately zero-dimensional and finite-stabilizer, so another
geometric period-domain theorem of the same functional form cannot finish
it.  The next input must be one of:

1. an arithmetic specialization theorem of the strength (5.1); or
2. a direct product-formula/height estimate forbidding the isolated point.

This confirms, rather than removes, the coefficient obstruction of Note
288.

## References

- B. Bakker and J. Tsimerman, *Functional Transcendence of Periods and the
  Geometric Andre--Grothendieck Period Conjecture*, Forum Math. Sigma 13
  (2025), e97; arXiv:2208.05182v2, especially Theorems 1.3 and 4.25.
- G. Baldi, G. Binyamini, and D. Urbanik, *Algebraic Hodge generic points
  are dense*, arXiv:2606.08882v3 (2026); see Note 236 for the quantified
  specialization statement.
- `288-toric-one-motive-coefficient-obstruction.md`.
