# Fixed global resolution and Hasse descent for an arbitrary relation prime

Date: 2026-11-28

## 0. Verdict

The support obstruction in the localized generic-LCI route is avoidable on
the relation factor.  For each fixed characteristic-zero relation prime one
may choose one finite polynomial free resolution over `Q[x]`, clear its
coefficient denominators once, and apply the ordinary Hasse-jet functor to
the complete resolution.  The resulting integral block matrices:

```text
have square zero in every order;
are literal prefixes as the jet cutoff grows;
have no localization-polynomial denominator s^(-h);
increase polynomial support only by a fixed amount;
retain a primitive lowest-jet relation augmentation;
have relation-side logarithmic coefficient cost O_p(h log(h+2)).
```

This closes the former `O(h deg s)` support displacement on the relation
complex.  It does not by itself identify its rows with the production
four-face labels or with the raw Roy analytic rows.  Those are still the
same-object/UAR and relative-DROC interfaces.

```text
FIXED_GLOBAL_FREE_RESOLUTION_FOR_RELATION_PRIME:       PROVED
ONE_TIME_INTEGER_COEFFICIENT_CLEARING:                 PROVED
ALL_ORDER_HASSE_COMPLEX_SQUARE_ZERO:                   PROVED
JET_PREFIX_COMPATIBILITY:                              PROVED
LOCALIZATION_POLYNOMIAL_POWER_s_TO_h_USED:             FALSE
STRICT_RELATION_SUPPORT_WITH_FIXED_PADDING:            PROVED
LOWEST_JET_PRIMITIVE_AUGMENTATION:                     PROVED
RELATION_COEFFICIENT_HEIGHT_SUBCRITICAL:                PROVED
FILTERED_DETERMINANT_LINE_REPEATS_BASE_LINE:            PROVED
ACTUAL_PRODUCTION_LABEL_ATTACHMENT:                     OPEN
RAW_ROY_ROW_ATTACHMENT:                                 OPEN
UAR:                                                    OPEN
SCHANUEL_PROVED:                                        FALSE
```

## 1. A fixed global resolution

Let

```text
R_Q=Q[x_1,...,x_n],       p subset R_Q a prime.
```

By Hilbert's syzygy theorem, the fixed finitely generated module `R_Q/p`
has a finite based free resolution

```text
0 -> F_l -> ... -> F_1 -> F_0 -> R_Q/p -> 0,          (1.1)
```

where every differential `d_i` is a matrix of polynomials in `R_Q`.  Choose
the resolution once, after the hypothetical relation prime has been fixed
and before the asymptotic Roy parameter is sent to infinity.

Clear the finitely many rational coefficients in all displayed matrices.
Multiplying differentials by fixed nonzero integers preserves

```text
d_(i-1)d_i=0                                         (1.2)
```

and does not change kernels or images after tensoring with `Q`.  Thus one
obtains integer polynomial matrices `C_i` forming a rationally exact complex.
Its integral homology modules are finitely generated and vanish after
tensoring with `Q`; hence one fixed integer `D_p` annihilates all of them.
Equivalently, the displayed complex is exact over `Z[1/D_p][x]`.

The ranks, polynomial degrees, coefficient denominator primes and the
integer `D_p` depend on the fixed relation prime, but not on the growing jet
cutoff or Roy parameter.

## 2. Hasse prolongation of a based complex

Let `theta` be the ambient Roy derivation on the polynomial ring.  For a
polynomial matrix `C`, define its order-`h` ordinary Hasse block by

```text
J_h(C)[r,b]=binom(r,b) theta^(r-b)C,
0<=b<=r<h,                                           (2.1)
```

and zero for `b>r`.  The Leibniz formula gives

```text
J_h(C_(i-1)) J_h(C_i)=J_h(C_(i-1)C_i)=0.            (2.2)
```

Indeed, the `(r,b)` block on the left is

```text
sum_(b<=a<=r) binom(r,a)binom(a,b)
 theta^(r-a)C_(i-1) theta^(a-b)C_i
=binom(r,b) theta^(r-b)(C_(i-1)C_i).                 (2.3)
```

Therefore `J_h(F_bullet)` is a based complex for every `h`.  Its first `h`
jet blocks occur literally as the upper-left prefix of `J_(h+1)`.  No choice
of syzygy preimages is repeated at higher order.

Filter by jet order.  The associated graded complex is the direct sum of
`h` copies of the original based complex.  It follows that the prolonged
complex remains exact over `Z[1/D_p][x]`.  At the determinant-line level,
the filtered determinant is canonically

```text
det J_h(F_bullet)=det(F_bullet)^(tensor h).           (2.4)
```

Thus the fixed arithmetic determinant owner is repeated linearly in `h`;
off-diagonal derivative blocks do not create an additional determinant
owner.  This statement concerns the determinant line.  It does not claim
that every individual integral Smith exponent is unchanged.

## 3. Support and height

Let `delta_p` be the maximum polynomial degree of an entry of the fixed
resolution.  For the filtration-nonincreasing Roy derivation, every
`theta^a C_i` remains in the same fixed polynomial-degree window, up to the
already declared fixed relation padding.  Hence

```text
support degree of J_h(C_i) <= delta_p,               (3.1)
```

relative to its jet block labels.  In particular, there is no factor
`s^(kappa+h)` and no support displacement `O(h deg s)`.

Repeated differentiation, binomial coefficients and the fixed matrix sizes
give

```text
log(1+||J_h(C_i)||_1)=O_p(h log(h+2)+T),             (3.2)
```

where `T` is the already present production filtration contribution.  At
the active schedule

```text
T=N^(6/5+o(1)),  h=N^(32/25+o(1)),  u=27/20,
```

both powers in (3.2) are strictly below `u`.  Repetition of the fixed
coefficient-prime determinant line costs `O_p(h)`, also subcritical.

This is the precise advantage over differentiating a localized homotopy:
the global resolution is selected once and contains no inverse polynomial.

## 4. Primitive relation augmentation

Take `F_0=R_Q` in (1.1), as one may for the cyclic module `R_Q/p`.  The
entries of `C_1` lie in `p` and therefore vanish at the selected relation
point.  In the evaluated jet matrix, the lowest target jet row consequently
kills `J_h(C_1)`.  If `E_h` is its coordinate vector and `lambda_h` its
coordinate covector, then

```text
lambda_h J_h(C_1)=0,       lambda_h(E_h)=1.          (4.1)
```

Both are literal integral basis vectors and are preserved under every
prefix inclusion.  Hence the relation-only endpoint has the primitive owner
split required by the abstract rank-one DROC stabilization.

The complete production endpoint still satisfies `M_q z_q=3E_q`, so (4.1)
must be used relatively; it cannot be promoted to an absolute augmentation
of the full actual endpoint.

## 5. What this removes and what remains

This construction removes the dichotomy in the earlier integral-descent
audit.  One need not choose between a compact localized Koszul complex with
`s^(-h)` and an unspecified recursive global lift.  A fixed global free
resolution has a completely explicit Hasse prolongation, and (2.2) supplies
all higher coherence without division.

The remaining steps are typed rather than algebraically recursive:

1. tensor the fixed prolonged resolution with the actual production and
   signed four-face complexes in their declared bases;
2. identify the transported six-term DROC row with a subcritical combination
   of raw Roy orbit-jet rows;
3. verify the relative owner-three congruence on the resulting actual row;
4. carry the same object through the weighted Gram/product-formula endpoint.

The existing graph-conormal cocycle and relative-DROC theorem solve the
finite algebra once these based attachments are supplied.  This report does
not assert those attachments, and therefore does not claim UAR or Schanuel.

## 6. Reproduction

Run

```powershell
python computations/check_t4_fixed_global_resolution_hasse_descent.py
```

The checker uses a fixed Hilbert--Burch complex with three generators and
two syzygies, verifies all prolonged products through order five, checks
literal prefix inclusion, and verifies the scalar filtered determinant
identity.  These are finite witnesses for the universal Leibniz proof, not
an exhaustive computation over relation primes.
