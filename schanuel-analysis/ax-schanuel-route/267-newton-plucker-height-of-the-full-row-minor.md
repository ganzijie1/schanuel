# Newton--Plucker height of the full-row collision minor

## 1. Setup

Use the two-frequency subpacket of note 266.  Its rows are indexed by

```text
(q,k),              0<=q<T,       0<=k<n,                 (1.1)
```

and its source columns by the two-dimensional integer frequency box and
the divided confluence order `0<=b<=U`.  Let `g` be the fixed algebraic
`2 x 2` radial/tangent frame on the chosen noncharacteristic chart.

Work throughout with:

1. divided Hasse derivatives in the radial order;
2. falling-factorial Newton bases in both integer frequency coordinates;
3. the fixed Noether standard-monomial lattice on the model of `W`; and
4. the explicit fixed frame and exceptional divisors already isolated in
   notes 241, 251, and 252.

## 2. Exact Newton column change

The tensor binomial transform from point-frequency columns to Newton
columns is integral upper unitriangular.  The divided Stirling transforms
in note 241 are also integral upper unitriangular after the displayed
factorial saturation.  Hence the combined column operation has determinant
one and preserves the primitive row Plucker lattice.

This is an exact change of auxiliary source functions, not only an
associated-graded operation.  A minor in the Newton columns is therefore
a legitimate collision determinant: the analytic lemma is invariant under
a fixed column change and only uses the exponential type of the resulting
entire functions.

## 3. Row coefficient height

After finite differences, a row `(q,k)` is the divided polarization of

```text
(a i+b j)^[q-b0] (c i+d j)^[k]                            (3.1)
```

over the confluence indices `b0<=min(q,U)`.  Every nonzero Newton
coefficient is a polynomial in the entries of `g` of total degree at most
`q+k`, with integral multinomial coefficients in the divided-power
lattice.  Its logarithmic height is therefore

```text
O_W(q+k+U),                                                (3.2)
```

where the `U` term records the largest fixed diagonal/source shift and can
be replaced by `min(q,U)` in the pure moment matrix.

The support of one finite-difference row is polynomial in `q+k+U`; its
Hadamard contribution is only `O(log(q+k+U+2))` and is absorbed below.
In particular, no coefficient estimate contains `(q+k)log n`.  That term
would arise only from evaluating powers at the endpoints before applying
the unimodular Newton transform.

## 4. Full Plucker bound

Let `M=nT`.  Exterior Hadamard, summed row by row, gives

```text
h_Plucker(Row J)
 <= C_W [sum_(q<T,k<n)(q+k+U)+M log(T+n+U+2)]
 <= C_W [nT^2+Tn^2+nTU+nT log(T+n+U+2)].                  (4.1)
```

The fixed Noether sheet change contributes `O_W(Tn^2)` and the exceptional
divisor contributes linearly in the same total row degrees; both are
already present in (4.1).

By note 265 the row rank is `M` in the parameter range of note 266.
Consequently the primitive Plucker vector is nonzero, and at least one
Newton-column coordinate `Delta` is nonzero.  Its scalar height is bounded
by the right side of (4.1), after clearing the same explicit fixed
divisors.

### REDUCTION 4.1 -- PROJECTIVE ROW-LATTICE HEIGHT

In the fixed algebraic/function-field model and after divided-power
saturation, there is a nonzero full-row Newton minor satisfying

```text
h(Delta)
 <= C_W[nT^2+Tn^2+nTU+nT log(T+n+U+2)].                   (4.2)
```

For

```text
U=kappa n,             T=xn,
```

with fixed `kappa`, this becomes

```text
h(Delta)<=C_W nT^2+O_(W,kappa)(nTn),                      (4.3)
```

where `C_W` is independent of `x`.  Thus `C_W=o(log x)` along
`x->infinity`, exactly as required in equation (4.3) of note 254.

### Proof of the projective statement

The exact unitriangular changes in Section 2 preserve primitive Plucker
coordinates.  Equation (3.2) and exterior Hadamard prove (4.1).  Full row
rank supplies a nonzero coordinate.  Standard projective-height comparison
bounds that coordinate by the Plucker height, proving (4.2).  Substitution
of the parameters gives (4.3). `square`

## 5. The missing normalization scalar

The Plucker height in (4.2) is projective: it is unchanged if every row is
multiplied by a common divided-factorial/content scalar.  The analytic
collision lemma, however, bounds the determinant in its actual Taylor
normalization.  Passing from that analytic determinant to a primitive
Plucker coordinate multiplies it by a normalization scalar which can
contain products of `q!` and confluent frequency contents.

Thus (4.2) alone does **not** prove the product-formula lower bound in note
254.  One must additionally prove

```text
log|normalization scalar|_v
=O_W(nT^2+Tn^2+nTU)                                       (5.1)
```

in the same local normalization used by the collision estimate, with no
`nT^2 log n` or `nT^2 log x` remainder.  This is exactly the determinant-
line accounting left open in note 263.  A coefficientwise appeal to
"factorial saturation" is insufficient because projectivization hides
the scalar in (5.1).

## 6. Remaining end-to-end audit

Two points must be checked before declaring the collision contradiction:

1. prove the normalization-scalar estimate (5.1); and
2. identify the resulting function-field coordinate with the analytically
   specialized determinant.

For the second point, generic nonvanishing follows from the principal-
symbol rank, but the argument must track:

1. the localization divisor of the selected coordinate;
2. specialization away from its zero divisor; and
3. the comparison between the algebraic anchor/place in the product
   formula and the complex counterexample germ.

The specialization issue is handled conditionally in note 268.  The
normalization scalar remains an actual frequency/factorial arithmetic
problem.
