# T4 generic-LCI integral-descent audit

Date: 2026-11-26

## 1. Verdict

The algebraic core of `T4-GENERIC-LCI-CONORMAL-HASSE-BRIDGE.md` is
correct **over the localized characteristic-zero ring**:

1. a prime of `Q[x_1,...,x_n]` is a complete intersection on a dense
   principal neighbourhood of its generic point;
2. exterior contractions satisfy the stated Cartan identities;
3. the binomial jet matrix is the ordinary-derivative jet functor, so its
   square is zero in every order.

This does not give a resolution of the original integral relation ideal.
The exact descent statement is a saturation theorem.  It records fixed
algebraic data, but it does not by itself give strict finite-window support,
an integral augmented homotopy, or CRC-1.

## 2. Fixed-data denominator and saturation theorem

Let

```text
A = Z[x_1,...,x_n],       A_D = Z[1/D][x_1,...,x_n],
I,J subset A finitely generated ideals,       s in A.
```

Assume

```text
I Q[x,1/s] = J Q[x,1/s].                         (2.1)
```

Then there are fixed integers `D>=1` and `a,b>=0`, depending only on the
displayed ideals and on `s`, such that

```text
s^a I A_D subset J A_D,
s^b J A_D subset I A_D.                          (2.2)
```

Consequently

```text
(I A_D : s^infinity) = (J A_D : s^infinity).     (2.3)
```

Since `A_D` is Noetherian, there is also a fixed `K` for which both
ascending colon chains have stabilized; equivalently their infinite
saturations in (2.3) can be computed using a finite power no larger than
`K` (allowing different stabilization exponents and taking their maximum).

Proof.  For every member of a finite generating set of `I`, (2.1) gives a
power of `s` carrying it into `J_Q`; clear the finitely many rational
denominators and take maxima.  This gives the first inclusion in (2.2).
Interchange `I` and `J` for the second.  The inclusions imply (2.3), and
Noetherianity makes each colon chain stationary.

For the relation prime `p subset Q[x]`, let

```text
P = p intersect A.
```

If `s notin p`, then `P:s^infinity=P`.  Thus, after clearing the fixed
rational coefficient primes,

```text
J A_D:s^infinity = P A_D                         (2.4)
```

for any integral model `J` of the localized regular sequence.  After
enlarging `D` by finitely many primes, generic spreading out also makes the
chosen regular sequence Koszul-regular over `A_D[1/s]`.  These assertions
are fixed-data statements; none depends on the finite-window parameter.

## 3. Why saturation cannot be omitted

Take

```text
A=Z[x,y],      P=(x),      s=y,      J=(xy).
```

Then `P A[1/y]=J A[1/y]`, and `xy` is a regular sequence of length one.
Nevertheless

```text
A/J = Z[x,y]/(xy) != A/P = Z[y],
J:y^infinity = (x)=P.                              (3.1)
```

The Koszul complex on `xy` resolves `A/(xy)`, not `A/(x)`.  Its extra
component is supported on `y=0` and disappears after localization.  This
is a counterexample to any inference that the localized Koszul complex,
merely after clearing rational coefficients, resolves the original ideal.

Accordingly, the phrase "explicit integral signed relation/conormal
complex" in the bridge can only mean that its displayed matrices have
integral coefficients after a fixed coefficient clearing.  It cannot mean
that the complex is already an integral resolution of the unlocalized
relation quotient.

## 4. Four different quantities that must not be conflated

### 4.1 Fixed integer coefficient denominator `D`

`D` records a finite set of rational coefficient primes.  Localizing at
`D` is not a bounded-index operation on growing coefficient lattices.  For
example, multiplication by `D` on `Z^q` becomes an isomorphism over
`Z[1/D]`, while its integral cokernel is `(Z/DZ)^q`.  Its largest Smith
factor is the fixed number `D`, but its determinant/index is `D^q`.

If the derivation itself contains a coefficient `1/D`, iteration may be
worse: `theta=(1/D)d/dx` produces `D^{-r}` in order `r`.  A fixed prime set
therefore does not imply a fixed power of those primes.  A uniform descent
must separately prove that the actual Roy derivation and all comparison
maps have bounded `D`-adic denominator growth.

### 4.2 The inverted polynomial `s`

`s` is a polynomial, not an integer denominator.  The base localized
comparison may use `s^{-kappa}`.  For an arbitrary derivation,

```text
theta(s^{-k}) = -k theta(s) s^{-k-1}.              (4.1)
```

Thus its order-`r` derivative can require a denominator as large as
`s^(kappa+r)`.  The elementary example

```text
s=x,       theta=d/dx,
theta^r(x^-1)=(-1)^r r! x^(-r-1)                  (4.2)
```

shows that this linear growth is real, not an artefact of an estimate.

There is an important qualification.  If the selected `f_i` are polynomial
and only the matrices `J_h(K(f))` are formed, those matrices contain no
`s^{-1}`.  Growing powers of `s` enter when one prolongs localized
comparison maps, exactness witnesses, contractions, or homotopies.  The
bridge does not yet provide such witnesses over the original lattice.

### 4.3 The evaluated scalar `s(z)`

At the selected point, `s(z)!=0`.  Evaluation of an order-`r` localized
term can introduce the analytic factor

```text
|s(z)|^(-kappa-r).
```

Since `z` is complex, this is generally not an arithmetic denominator and
has no Smith-factor interpretation.  For fixed `s,z` its logarithmic cost
is `O(r)`; (4.2), with ordinary rather than divided derivatives, adds
`log(r!)=O(r log r)`.  Hence this analytic cost can be subcritical without
settling integral saturation.

### 4.4 Finite-window growth

Clearing `s^(kappa+h)` increases polynomial degree by

```text
(kappa+h) deg(s) = O_s(h).                          (4.3)
```

For the current scales

```text
T=N^(6/5),       h=N^(32/25),       U=N^(27/20),
```

the evaluated height `O(h log h)` remains below the Roy exponent because
`32/25 < 27/20`.  But the support enlargement `O(h)` is not absorbed by a
degree window `O(T)`, because `32/25 > 6/5`.  The ratio grows as `N^(2/25)`.
Therefore the localized bridge does not prove strict same-window
adjacency.  That would require, for example, a polynomial comparison with
no `s` denominators, a derivation satisfying `theta(s)=0`, a larger
certified window, or a separate reduction theorem that removes (4.3).

## 5. Audit of the bridge claims

| Claim | Status | Exact scope |
|---|---|---|
| Generic principal-open complete intersection | proved | Possibly enlarge the one localization so equality and regularity both hold |
| Cartan commutator and contraction signs | proved | Over any coefficient ring carrying the derivation |
| All-order binomial jet square-zero | proved | Ordinary derivatives; the binomial matrix is the jet of composition |
| Koszul resolution | proved locally | Resolution of `(R/p)_s`, not of the original integral quotient |
| Fixed arithmetic prime set | proved after spreading out | Does not bound powers or growing lattice index |
| Fixed `s`-saturation exponent for the base ideals | proved | Noetherian fixed-data theorem |
| Fixed denominator for prolonged localized homotopies | false in general | Counterexample (4.2) needs `s^(h+1)` |
| Subcritical evaluated height | conditionally consistent | `O(h log h)=o(N^u)` for the current exponents |
| Strict finite-window support after descent | open | Current naive clearing costs `O(h)>O(T)` |
| Original integral augmented resolution / CRC-1 | open | Not implied by localization or saturation equality |

The Stacks Project's local-complete-intersection criterion (Tag `00SC`)
supports the principal-open complete-intersection step, and its
Koszul-regularity result (Tag `062F`) supports local Koszul exactness.  They
do not assert the integral finite-window descent needed here.

## 6. Exact computational certificate

`computations/t4_generic_lci_integral_descent_audit.py` verifies the two
counterexample families, the derivative denominator formula through order
12, the distinction between largest Smith factor and determinant under
rank growth, and all three current exponent comparisons.  These checks are
illustrations of the general proofs above, not substitutes for them.

## 7. The two honest descent routes

There are two mathematically valid ways to continue, but they solve
different parts of the problem.

**Localized Koszul route.**  Retain the short exterior complex over
`A_D[1/s]`.  Its signs and non-tangent faces remain canonical.  Any
comparison, contraction, or augmentation using `s^{-1}` must then be
prolonged as a localized map, with the denominator, evaluated norm, and
window effects in Section 4 explicitly owned.  Formula (4.2) shows that a
fixed-denominator assertion is unavailable without extra structure.

**Saturate-first polynomial route.**  Compute the fixed ideal
`P_D=J_D:s^K` once and choose a finite polynomial presentation/resolution
of that fixed module.  Its matrices have fixed polynomial degrees, so
ordinary differentiation does not create powers of `s^{-1}` and does not
force the `O(h deg(s))` clearing displacement.  However, this resolution
need not be Koszul or carry the canonical exterior contraction.  Constructing
its based Hasse lifts, augmentation, and returned-face compatibility is
exactly the arbitrary-resolution problem that the localized bridge was
intended to avoid.

Thus saturation is not an impossibility result.  It is a precise tradeoff:
one may keep the canonical local Koszul algebra and pay for localized
comparison data, or keep polynomial finite-window support and re-prove the
global based coherence.  A successful hybrid would have to construct a
polynomial mapping cone for the fixed `s`-torsion correction and prove its
evaluation-compatible augmented contraction without differentiating a
polynomial inverse of `s`.

## 8. Consequence for the proof programme

The generic-LCI bridge is a valid localized algebraic simplification.  The
strongest unconditional descent output is (2.2)--(2.4): fixed coefficient
prime support plus fixed base-ideal saturation data.  To attach it to the
actual endpoint one still needs an integral, evaluation-compatible
comparison/augmentation whose denominator powers and window displacement
are controlled uniformly in `h`.  Until that object is constructed, this
audit advances the owner ledger but does not close the returned block,
CRC-1, CommonRoy Gate I, or Schanuel.
