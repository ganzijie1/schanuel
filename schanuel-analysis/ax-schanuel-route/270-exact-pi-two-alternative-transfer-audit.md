# Exact audit of the two-alternative mechanism in the pi proof

## 1. What the row translation actually supplies

In the OpenAI preprint, rational approximations

```text
|pi-p_i/q_i|<=q_i^(-nu),             nu>2,                (1.1)
```

produce translation errors

```text
epsilon_i=j(2 i p_i/q_i-2 pi i).                          (1.2)
```

After exact expansion, a row with prescribed transverse index `beta` is a
sum of rows indexed by `a>=beta`.  The scalar multiplying such a row obeys

```text
|xi|<=exp{-nu w(a-beta)+H E_tr}.                           (1.3)
```

This factor, not collision, is the second smallness mechanism.

## 2. The genuine dichotomy

Fix a transverse cutoff `AH` and a row fraction `eta`.

1. If at least `eta M` rows have `wa<=AH`, there are few possible indices
   `a`; repeated Taylor degrees give the collision saving.
2. Otherwise more than `(1-eta)M` rows have `wa>AH`; equation (1.3) gives
   the approximation-error saving.

The arithmetic determinant cost contains the main exponent `1-bar b`.
The second alternative beats it by the gap

```text
g=nu(A(1-eta)-theta)-(1-theta).                            (2.1)
```

The proof chooses the dimension, interpolation weights, approximation
denominators, and centers first, and only then lets the polynomial degree
tend to infinity.

## 3. Why irrationality exponent two is critical, not sufficient

Ignoring the arbitrarily small `eta`, the parameter construction requires

```text
nu(A-theta)>1-theta,
A^2<theta,                    0<theta<A<1.                 (3.1)
```

At `nu=2`, the first inequality says

```text
A>(1+theta)/2,                                         (3.2)
```

while the second says `A<sqrt(theta)`.  But

```text
(1+theta)/2>=sqrt(theta)                                  (3.3)
```

with strict inequality for `theta<1`.  Hence no strict parameter gap exists
at exponent two.

The theorem `mu(pi)=2` rules out `nu>2`; it does not provide a usable
`nu>2` family for another transcendence problem.  Ordinary Dirichlet
approximations at exponent two lie exactly on the determinant-content
boundary computed in note 269.

## 4. Missing analogue for Schanuel

The current Schanuel collision model has the low-index collision branch,
but no analogue of (1.3) for high tangent indices.  Algebraic closed-point
specialization gives bounded height and nonvanishing, not exponentially
small translation errors.  Therefore the two alternatives do not cover
the high-index terms with a strict surplus.

A valid transfer would need a theorem of the form

```text
high transverse weight a
 => scalar factor <=exp{-(2+epsilon) weight(a)}            (4.1)
```

or a geometric improvement that changes the right side of (3.1) enough to
make the critical exponent `2` strict.

## 5. Concrete research targets

The plausible sources of such an improvement are now sharply separated:

1. **Defect-weight improvement:** use the negative-predimension equation of
   the counterexample locus to reduce the arithmetic baseline `1-bar b`.
2. **Period-lattice centers:** use independent `2 pi i` translations and
   prove that the counterexample-locus interpolation retains a strict
   codimension surplus after period approximation at exponent two.
3. **Function-field approximation:** construct algebraic sections
   approximating the transcendental generic germ with a slope strictly
   better than the raw confluent determinant line.
4. **Return to the pointed route:** use the rank theorem of note 265 only
   for nonvanishing, while a separate primitive first-survival estimate
   supplies the genuine arithmetic surplus.

Without one of these additions, the `pi` determinant proof cannot be
transferred merely by replacing its centers with points of `W`.

**Subsequent audit.** Note 286 rules out the most direct version of item 1:
thickening both conormal directions gives `T_aT_b=O(V^2)`, so they cannot
both be supercritical, and total-order multiplicity forces `T=O(V)`.
Defect-weight improvement would therefore need a genuinely non-rectangular
arithmetic quotient, not just the second normal jet direction.
