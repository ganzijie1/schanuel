# Point-to-model arithmetic-height audit

Date: 2026-11-26

## 0. Verdict

`OM-3` is not supplied by Moriwaki height theory, by the existence of a proper
adelic curve, or by inserting a Green kernel into Jensen's formula.  These
frameworks provide the correct global language, but the standard
archimedean measure gives a prescribed complex embedding mass zero.  Giving
that embedding positive mass forces a compensating change at the other
places.  Positivity and height control of that compensation are already a
quantitative transcendence estimate at the prescribed embedding.

There is a rigorous `Q(T)` counterexample to any universal repair with
polynomial complexity loss.  There exists a transcendental `tau` on the unit
circle and integers `q -> infinity` such that

```text
P_q(T) = T^q - 1,
log Mahler(P_q) = 0,
-log |P_q(tau)| > q^q.
```

Thus no construction valid for every transcendental complex embedding can
give that embedding fixed positive atomic mass and compare its resulting
height with the standard model height plus a polynomial in degree.  This does
not rule out a bridge for a specially structured Schanuel endpoint.  It shows
exactly what that bridge must prove rather than assume.

## 1. The precise `OM-3` quantifiers

Let `K/Q` be finitely generated, let `B` be a normal projective arithmetic
model of `K`, and let

```text
sigma : K -> C
```

be the prescribed comparison embedding belonging to the Schanuel tuple.  The
endpoint is not an arbitrary scalar chosen after the height theory: it is one
nonzero Common--Roy determinant `Delta_N in K^x` in a predetermined
finite-dimensional construction space `V_N`.

The missing implication is quantitative and anchored:

```text
known model complexity of Delta_N
  + finite-divisor information on that same Delta_N
  -> a lower bound for |sigma(Delta_N)|
     strong enough to contradict the analytic upper bound.
```

It is not enough to construct some product formula on `K`.  The prescribed
`sigma`, the same `Delta_N`, and the Roy-scale loss all occur under the same
quantifiers.

## 2. What the standard finitely generated-field height actually measures

For a polarization `(B; H_1,...,H_d)` of a field of transcendence degree `d`,
the Chen--Moriwaki realization has

```text
Omega_infinity = B(C)_gen,
d nu_infinity = c1(H_1) wedge ... wedge c1(H_d),
```

and its nonarchimedean places are the prime divisors of `B`, with intersection
weights.  For the usual smooth semipositive metrics, `nu_infinity` is a
continuous volume measure.  Hence

```text
nu_infinity({sigma}) = 0.                                  (2.1)
```

Changing `log|f|_sigma` at this single point changes no Moriwaki integral.
Arithmetic intersection formulas consequently contain an integral over
`B(C)`, not an evaluation functional at `sigma`.

This is not a defect in Moriwaki's construction.  It is how the product
formula on a field of positive transcendence degree is assembled.  It does,
however, invalidate the number-field move that treats a chosen embedding as
one discrete archimedean place of fixed positive weight.

## 3. The explicit `Q(T)` model

Chen--Moriwaki give a proper adelic curve on `Q(T)` with three kinds of
places:

1. closed points of `P^1_Q \ {infinity}`, weighted through Mahler measure;
2. the `p`-adic Gauss norms;
3. evaluations `T -> exp(2*pi*i*t)` for transcendental values on the unit
   circle, with Lebesgue measure in `t`.

For a primitive irreducible polynomial `F`, Jensen's formula gives

```text
M(F) = exp(integral_0^1 log|F(exp(2*pi*i*t))| dt),
```

and the place associated with `F` has the weight needed to cancel this
archimedean average.  Every prescribed `t_0` has Lebesgue mass zero.  Thus the
proper product formula is unchanged if the value of an integrand at `t_0` is
altered, and it cannot recover `|F(exp(2*pi*i*t_0))|`.

This verifies the point-to-model mismatch in the smallest nontrivial
finitely generated field; no higher-dimensional intersection theory is
needed for the counterexample.

## 4. A strong complex-embedding counterexample

### 4.1 Construction of the embedding

For `N >= 1`, let

```text
U_N = union over q >= N and p in Z of
      {x in (0,1) : |x-p/q| < exp(-q^q)/(4*pi*q)}.
```

Each `U_N` is open and dense: every open interval contains a rational `p/q`
with arbitrarily large denominator, and then contains a sufficiently small
interval displayed above.  By Baire's theorem, `intersection_N U_N` is a
dense `G_delta`, hence uncountable.  The exponential algebraic closure
`ecl(emptyset)` is countable: it is covered by the isolated zeros of the
countably many integer Khovanskii systems.  Therefore the set of
`x in (0,1)` for which `exp(2*pi*i*x)` belongs to `ecl(emptyset)` is
countable.  Choose `alpha` in the difference and put

```text
tau = exp(2*pi*i*alpha).
```

Then `tau` is transcendental and, more strongly,
`tau notin ecl(emptyset)`.  For infinitely many pairs `(p,q)`, the
elementary inequality `|exp(i y)-1| <= |y|` gives

```text
0 < |tau^q - 1|
    <= 2*pi*q*|alpha-p/q|
    < (1/2) exp(-q^q).                                   (4.1)
```

The strict lower inequality follows because a transcendental `tau` is not a
root of unity.

### 4.2 Comparison with model complexity

Set `P_q(T)=T^q-1`.  It is monic, all its roots lie on the unit circle, and
therefore

```text
deg(P_q)=q,
M(P_q)=1,
log M(P_q)=0,
log max_coefficient(P_q)=0,
log l1_coefficient_norm(P_q)=log 2.                       (4.2)
```

Equations (4.1)--(4.2) imply

```text
-log|sigma_tau(P_q)| > q^q + log 2.                       (4.3)
```

Consequently, for this complex embedding there is no estimate

```text
-log|sigma_tau(P)| <= C(1 + deg(P) + log M(P) + h_coeff(P))^A   (4.4)
```

valid for all nonzero `P in Z[T]`, for fixed `C,A`.

The conclusion is deliberately limited.  It disproves a universal
point-to-model theorem for arbitrary transcendental embeddings.  It does not
show that the actual Schanuel comparison embedding has the pathology above;
proving that it does not is itself a transcendence-measure obligation.

## 5. Audit of an atomic proper adelic curve

Let `S=(K,Omega,nu)` be any proper adelic curve and suppose the prescribed
absolute value `|.|_sigma` occurs as an atom of mass `w>0`.  Properness gives,
for `f in K^x`,

```text
0 = integral_Omega log|f|_omega d nu(omega).
```

When `|sigma(f)|<1`, separating the atom and discarding negative terms gives

```text
w(-log|sigma(f)|)
  <= integral_Omega log^+|f|_omega d nu(omega)
   = h_S(1:f).                                             (5.1)
```

Therefore an atomic proper adelic curve would solve `OM-3` only together with
a comparison bound for `h_S(1:f)`.  Applying (5.1) to the polynomials in
section 4 shows that no fixed positive `w` can coexist, uniformly for every
transcendental `sigma`, with a polynomial comparison to the standard
Moriwaki/Mahler complexity.

The obstruction is also visible directly in the `Q(T)` compactification.  If
one adds `w delta_tau` to the archimedean measure, the product formula for an
irreducible polynomial `F` acquires `w log|F(tau)|`.  Cancelling it by changing
the weight of the `F`-adic place requires a correction containing that same
number.  Keeping all place weights nonnegative requires a uniform lower bound
for `log|F(tau)|`.  The `lambda deg(F)` twisted compactification can absorb a
linear degree loss, but section 4 defeats every fixed polynomial loss.

Thus "adelic curves are flexible" is not an `OM-3` theorem.  The needed
positivity and comparison estimate cannot be inferred from properness.

## 6. Audit of Green-current and Jensen repairs

### 6.1 What the analytic identity can do

On a compact Riemann surface, a normalized Green function at `tau` satisfies,
up to the chosen `dd^c` convention,

```text
dd^c g_tau + delta_tau = mu.
```

Pairing this identity with the Poincare--Lelong current of a rational function
rewrites `log|f(tau)|` as an average term plus a potential evaluated on the
zero and pole divisor of `f`.  Poisson--Jensen formulas are the corresponding
one-variable identity.  They can therefore insert the designated evaluation
exactly.

### 6.2 Why this is not yet a height bound

The divisor-potential correction is not an error of bounded sign or bounded
size.  It records how close the zeros of `f` lie to `tau`.  For
`f=P_q=T^q-1` in section 4, that correction has size greater than `q^q` while
the Mahler measure is zero.  Jensen supplies an equality whose missing term is
the original small-value problem; it supplies no polynomial upper bound for
that term.

There is also an algebraicity issue in standard arithmetic Chow theory.
Gillet--Soule arithmetic cycles are pairs `(Z,g_Z)` with `Z` an algebraic
cycle and `g_Z` a Green current for `Z`.  A transcendental complex point
`tau` is not a closed algebraic point of `P^1_Q`.  Although the analytic
current `delta_tau` and a Green kernel exist, they do not by themselves form
the Green component of an algebraic arithmetic cycle over `Q`.  One may work
with a singular metric or an enlarged analytic formalism, but admissibility,
positivity, and comparison with the model height then become new theorems.

Hence the three proposed repairs have the following status:

| proposed supplier | valid output | missing output for `OM-3` |
|---|---|---|
| Moriwaki polarization | proper product formula and integrated model height | positive mass at the prescribed embedding |
| arbitrary proper adelic curve | inequality (5.1) if an atom and comparison are supplied | non-circular construction and controlled comparison height |
| Green current / Jensen | exact evaluation identity with divisor potential | a Roy-scale bound for that potential |

## 7. Minimal sufficient bridge theorem

The following is the weakest clean adelic statement that would close the
point-to-model step without hiding the desired estimate in the construction.

### `AnchoredFiniteSpaceAdelicization`

For each `N`, let `V_N subset K` be the predetermined finite-dimensional
space from which the actual endpoint `Delta_N` is constructed.  From

```text
(B, sigma, V_N, the integral lattice and degree/height bounds),
```

and **without querying the values `|sigma(f)|` for `f in V_N`**, construct a
proper adelic curve `S_N` on `K` such that:

```text
A1  S_N contains the absolute value induced by sigma as an atom of mass
    w_N > 0;

A2  for every nonzero f in V_N,
      h_S_N(1:f) <= A_N H_B,V_N(f) + L_N;

A3  the data S_N,w_N,A_N,L_N are uniform over V_N and are constructed before
    Delta_N is selected;

A4  for the actual endpoint,
      (A_N H_B,V_N(Delta_N)+L_N)/w_N
         <= C N^(u-epsilon),
    with the exponent required by the Common--Roy contradiction.
```

Here `H_B,V_N` must be an independently defined model/lattice height; it may
not contain `-log|sigma(f)|` or a Green potential singular at `sigma`.

### Proof that the theorem is sufficient

Apply properness to the nonzero `Delta_N`.  If its designated value is below
one, (5.1), then A2 and A4 give

```text
-log|sigma(Delta_N)|
  <= h_S_N(1:Delta_N)/w_N
  <= C N^(u-epsilon).
```

Equivalently,

```text
|sigma(Delta_N)| >= exp(-C N^(u-epsilon)),
```

which is the anchored lower bound needed to contradict a stronger analytic
upper bound.  No conjecture is used in this implication.

A3 is essential.  Without it, one can define the compensating weights using
`log|sigma(Delta_N)|`; the resulting product formula merely restates the
unknown value and is circular.  Uniformity only on `V_N`, rather than all of
`K`, is the meaningful weakening left open by the `Q(T)` counterexample.

## 8. Consequences for the one-motive theta route

1. The usual Moriwaki height closes the global-model language but not `OM-3`.
2. A positive-measure neighborhood does not repair the problem at Roy scale;
   the mass shrinks with the small value, as shown independently in
   `ANCHORED-MASS-DILUTION-BARRIER.md`.
3. A universal atomic construction for arbitrary complex embeddings is false
   even for `Q(T)`.
4. The counterexample point in Section 4 can be chosen outside
   `ecl(emptyset)`.  It therefore does not refute a theorem restricted to the
   Khovanskii-certified points containing every essential Schanuel
   counterexample.  This is a strict quantifier distinction, not positive
   evidence that the restricted theorem is true.
5. The viable target is a certificate-dependent structure theorem for the
   particular Common--Roy spaces `V_N`: a fixed nonsingular Khovanskii
   certificate together with theta/one-motive identities must force a
   uniform evaluation inequality on that finite family.  Constants may
   depend on the fixed certificate, but the Roy-scale exponent and the
   construction-before-selection clause A3 must remain uniform in `N`.
6. Such a theorem would be a genuine new transcendence estimate.  It cannot
   be cited as a routine consequence of Arakelov geometry, Jensen's formula,
   the generalized period conjecture, or Schanuel's conjecture.

Current status: `OM-3` remains open.  The audit narrows it to
`AnchoredFiniteSpaceAdelicization` and proves that the unrestricted version is
false.

## 9. Primary sources

- A. Moriwaki, *Arithmetic height functions over finitely generated fields*,
  [arXiv:math/9809016](https://arxiv.org/abs/math/9809016).
- H. Chen and A. Moriwaki, *Arakelov Geometry over Adelic Curves*, especially
  Chapter 3, Sections 3.1--3.2.6 and the `Q(T)` example in Section 3.2.5,
  [author PDF](https://webusers.imj-prg.fr/~huayi.chen/Recherche/adelic_curve.pdf).
- H. Chen and A. Moriwaki, *Arithmetic intersection theory over adelic
  curves*, Sections 2.1, 2.3, 2.8 and 4.5,
  [author PDF](https://chenhuayi.lab.westlake.edu.cn/Recherche/Intersection_Adelic_Curves.pdf).
- H. Gillet and C. Soule, *Arithmetic intersection theory*, Publ. Math. IHES
  72 (1990), Sections 1 and 3,
  [Numdam PDF](https://www.numdam.org/item/PMIHES_1990__72__93_0.pdf).
