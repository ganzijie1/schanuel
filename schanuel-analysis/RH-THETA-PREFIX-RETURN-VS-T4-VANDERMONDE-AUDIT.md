# RH theta prefix return versus the T4 Vandermonde return

Date: 2026-11-27

## 1. Scope and verdict

This audit answers one narrow question: how does the local readable RH chain,
and the determinant ladder in the short RH source, accumulate simulated
multiplicity without losing the whole gain when it returns to a common
comparison?  It then maps that mechanism field by field to the literal T4
packet

```text
M_q z_s = 3 E_s,
M_q|span(z_0,...,z_(r-1)) = 3 I_r,
```

and to the current `CommonRoyCertificate` endpoint.

The answer has three parts.

1. The readable-book local chain never inverts the matrix that produced the
   divisibility.  It uses an integral output correspondence `Z_(v,b)` and the
   exact prefix identity

   ```text
   Z_(v,b) K^[b] = p^P_v(b) K^[b] y_v.                 (1.1)
   ```

   Only the displayed scalar `p^P_v(b)` is divided out, and its valuation is
   charged in that layer.
2. The short-source determinant ladder keeps the terminal object
   high-dimensional.  Its chain Gram is positive and factors into `m`
   one-lift Gram determinants plus a separately bounded transition scalar.
   It is never collapsed through a rank-one evaluation before the covolume
   and product-formula comparison.
3. T4 presently does the opposite at the last step.  Its exact `3 I_r`
   packet is contracted by the fixed node-three evaluation to one row.  A
   multinode repair is invertible only after paying the same Vandermonde
   determinant that created the extra determinant valuation.  This is a
   return-by-inversion, not an integral prefix intertwiner.

Thus the transferable missing object is not another collection of nodes.  It
is an integral prefix ladder on the literal T4 labels, together with a
high-rank alternating Common--Roy consumer.  The unitary theta suppliers that
construct such a ladder in the RH archive do not currently exist for an
arbitrary exponential relation.

```text
RH_BOOK_INTEGRAL_PREFIX_IDENTITY:              SOURCE-ANCHORED
RH_SHORT_CHAIN_GRAM_FACTORIZATION:             SOURCE-ANCHORED
RH_QUADRATIC_EXCHANGE_COST:                    RETAINED, NOT DECLARED FREE
T4_GRADED_PACKET_3I_R:                         ALREADY PROVED
T4_SCALAR_RETURN_RANK_OBSTRUCTION:             ALREADY PROVED
T4_INTEGRAL_PREFIX_LADDER:                     OPEN
T4_HIGH_RANK_COMMONROY_CONSUMER:               OPEN
GATE_I:                                        OPEN
SCHANUEL_PROVED:                               FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. The readable-book mechanism

### 2.1 One layer: genuine gain and genuine costs

The local theta kernel is first put into a Dwork normal form: a single
explicit nonintegral phase times an integral unit.  The determinantal
differential symbol then extracts three factorial families.  B3.18--B3.21
compare their Legendre valuations term by term with:

- the phase denominators;
- collisions and repeated-direction capacity;
- base-`p` digit loss.

This produces an ordinary gain `A_v(b)` and an enhanced gain `B_v(b)`.
Neither is obtained from dimension counting.  Alternation proves that the
same direction cannot be reused inside one determinant.

The coefficient result is upgraded to an inclusion of the whole output
lattice in B3.29--B3.31.  The finite stabilizer/class denominator `d_j` is
subtracted at the corresponding layer.  It is therefore false that every
cost in the theta argument is once-paid.  Phase, collision, digit, exchange,
and actual per-lift norm costs are layer owners.

### 2.2 The exact prefix identity

B3.36 counts source and target lattice neighbours and gives an exact
one-step Gaussian-binomial convolution.  Iteration and coefficient
extraction give B3.38:

```text
Z_(v,b) K^[b] f = p^P_v(b) K^[b](y_v f),              (2.1)
c_(v,b,l) in O,
v_p(c_(v,b,r)) >= E_v.
```

Here `Z_(v,b)` is a polynomial in normalized integral target-neighbour
operators.  The input operator `y_v` preserves the source lattice.  The
coefficient of the identity output term carries the extra `E_v` needed for
the zero-index summand.  The exchange price is the explicit exponent
`P_v(b)`.

The structural point is that (2.1) is integral before division.  There is no
matrix `V_b` whose determinant is first counted as gain and then inverted.
On using (2.1), exactly `P_v(b)` is subtracted.  If `P_v(b)` consumes the
enhancement, the proof retains the ordinary branch instead.

### 2.3 Prefix induction and cost ownership

At distinct places the `y_v` commute.  B3.41 moves the complementary input
operators into the still-integral source and proves, for a choice `C_j` at
layer `j`,

```text
beta_j = sum_(v in C_j) G^+_v(j+1)
       + sum_(v notin C_j) G^0_v(j+1)
       - d_j - sum_(v in C_j) P_v(j+1),               (2.2)

nu_b(K^[b] Y_L^b F) >= sum_(j<b) beta_j.              (2.3)
```

B3.42 chooses the better branch separately at every place and layer:

```text
T = sum_b [
      sum_(v in V) max(B_v(b)-P_v(b), A_v(b))
      + sum_(v notin V) A_v(b)
    ] - sum_j d_j.                                    (2.4)
```

The initial enlarged lattice prepays only

```text
S_v = sum_b [B_v(b)-P_v(b)-A_v(b)]_+.                 (2.5)
```

B3.43 proves

```text
S_v <= m gamma_p sum_(s in T_v) alpha_(v,s).          (2.6)
```

Equation (2.4), not the slogan "each lift adds multiplicity", is the exact
linear-in-level accounting.  The identity

```text
max(B-P,A) = A + [B-P-A]_+
```

also shows why the enhancement allowance is not charged twice.

## 3. The short-source determinant return

The short source supplies a second, compatible view.  Let `Theta_theta` be
the composite lower chain restricted to the target forms and put

```text
Z(theta) = det(Theta_theta^* Theta_theta).
```

`chainDeterminant_pos` proves this Gram determinant positive from injectivity.
`exists_chainDeterminant_eq_pow_mul_prod_liftDeterminant` and
`exists_div_chainDeterminant_one_eq` prove the exact factorization

```text
Z(theta)/Z(1)
 = [N(Q)^(e/2) product_(1<=i<j<=m) quotientRatio(i,j,theta)]^d
   product_(j=1)^m Z_j(theta^j)/Z_j(1).               (3.1)
```

The Rallis determinants and the repeated twist factors cancel algebraically
between the chain and one-lift formulas.  This is a cancellation of common
factors in one exact Gram identity; it is not inversion of a finite-place
multiplicity matrix.

The iterated seesaw theorem returns the lower chain of a Poincare series to
one upper composite chain up to a nonzero unit-valued scalar and one chain
datum.  Again, it compares two presentations of the same composite period;
it does not project the `d`-dimensional Gram to a scalar evaluation.

### 3.1 The quadratic cost is real

Formula (3.1) contains `binom(m,2)` quotient ratios.  The audited short-source
height bound for the transition scalar is of scale

```text
m^2 t x1,                                               (3.2)
```

and the numerical hierarchy proves

```text
m^2 t x1 <= b.                                          (3.3)
```

It would be incorrect to call this cost free or once-per-chain in a way that
erases its size.  It is one global transition scalar whose logarithmic height
contains quadratically many exchange factors.  The distinction from the
Vandermonde cost is causal:

- the exchange scalar is proved independently and bounded by (3.3);
- it is not the determinant of the map used to create the local gain;
- keeping it does not change the type of the terminal Gram object;
- removing it does not algebraically erase every one-lift factor.

For each one-lift determinant, the short audit records

```text
h(Z_j(1)/Z_j(theta^j))
 <= d k (logB * denominatorBudget - directionAmount). (3.4)
```

Multiplying (3.4) over `j=1,...,m` yields the favorable term

```text
mainAmount = m k directionAmount.                      (3.5)
```

The quadratic transition resource (3.3) and the linear repetition (3.5) are
balanced in different parameter slots.  The final common-covolume comparison
cancels the common main term and proves

```text
m * totalRemainder <= f * a * logB^5.                  (3.6)
```

Since `m_sq_mem_Icc` gives

```text
x <= m^2 <= 4x,                                        (3.7)
```

division by `m` yields the square-root improvement.  Thus `m^2` is an
availability/transition budget and `m` is the number of certified repeated
factors.  A proposed Schanuel transfer must prove both inequalities on its
own parameters; setting `m=sqrt(resource)` by analogy proves nothing.

### 3.2 Large residue fields and unit-separated directions

There is a second mechanism in the RH sources that must not be hidden.  The
local phase calculation is not performed only over `Z_p`.  Definition B3.05
uses the unramified Witt ring

```text
W(F_(p^n')) / W(F_(p^2)),
```

with `n'` even, and chooses trace-dual bases.  B3.08 uses the same bases in
the Dwork phase reduction.  Because this is an unramified extension, the
trace pairing is perfect over the base DVR: the change to trace-dual
coordinates has unit determinant.  Distinct residue letters may likewise be
represented by Teichmuller lifts whose pairwise differences are units.  The
short source makes that latter fact literal in
`CupOrthogonalityBounds.lean` (`isUnit_letterTeich_sub`).

Consequently RH does benefit from many locally independent directions with
no Vandermonde `p`-valuation.  But this is not how the prefix is returned.
The roles are separate:

```text
unramified trace/Teichmuller coordinates
    -> unit-cost local separation and derivative capacity;

Hecke neighbour convolution and (2.1)
    -> cumulative integral prefix return.
```

The residue degree and Frobenius-orbit length are not absent from the global
argument.  They determine the number of embedding positions, the host field,
the orbit errors and prices, and the synchronized parameter inequalities.
What is absent is a local `p`-adic discriminant charge: an unramified local
extension has unit relative discriminant.

This distinction opens a legitimate T4 branch.  Over `Z_3`, at most three
evaluation nodes can have pairwise unit differences.  To obtain `r` such
nodes one can base change to an unramified DVR with residue field `F_(3^f)`,
where necessarily

```text
f >= ceil(log_3 r).                                    (3.8)
```

Choosing distinct residue classes and Teichmuller lifts makes the
Vandermonde determinant a 3-adic unit.  Thus unramified unit nodes can remove
the *local* `v_3(det V)` repayment in (4.4).  They do not by themselves close
the T4 return:

- the current fixed evaluation remains rank one;
- the Roy small-value theorem has not been proved simultaneously at these
  algebraic nodes;
- the literal relation descent, four-face labels and weighted metric have
  not been base-changed and returned on one object;
- a global coefficient field realizing the local extension introduces
  degree, all-conjugate height, integral-basis and discriminant bookkeeping;
- norm or restriction of scalars back to `Z` must be shown to preserve a
  nonzero determinant certificate and the product-formula margin;
- the oriented rational constant certificate is still `a_q=3`, not `3^r`.

The phrase "field/discriminant cost" therefore needs precision.  The local
3-adic discriminant cost is zero for an unramified extension.  The unproved
cost is global: coefficient-field degree, absolute discriminant, heights of
all conjugates, integral trace/norm comparison and the resulting weighted
Gram.  None may be assumed subcritical merely from (3.8).

## 4. Why the T4 Vandermonde return pays back the gain

The current literal T4 packet already has the correct associated-graded
shape:

```text
M_q z_s = 3 E_s,
det(M_q|Z_r -> Y_r) = 3^r.                             (4.1)
```

This proves independent grade contributions before evaluation.  The
constant-line certificate nevertheless remains

```text
im(M_q) intersect Q E_0 = 3 Z E_0,
a_q = 3,                                                (4.2)
```

and must never be replaced by `3^r`.

The fixed Common--Roy evaluation satisfies

```text
lambda_3(E_s)=3^s,
lambda_3 M_q[z_0 ... z_(r-1)] = [3,3^2,...,3^r].       (4.3)
```

For `r>=2`, its top exterior power is zero.  No source shear or random source
combination changes that target-rank obstruction.

Using distinct evaluation nodes replaces (4.3) by `3V`, where `V` is a
Vandermonde matrix.  But the based return is

```text
adj(V) (3V) = 3 det(V) I.                              (4.4)
```

Dividing by `det(V)` recovers `3I` and pays exactly the interpolation
determinant.  Keeping `det(V)` changes the terminal object to a rank-`r`
resultant certificate.  This is why the multinode construction cannot mimic
(2.1): it has no integral output correspondence that returns all grades while
preserving the existing scalar endpoint.

Random node selection can improve conditioning or avoid a zero minor.  It
cannot alter (4.4), raise the rank of (4.3), or prove that the new resultant
is the literal Common--Roy product-formula object.

The unramified-unit-node refinement is the one exception to the statement
that (4.4) necessarily repays a positive 3-adic valuation: if all node
differences are units, `v_3(det V)=0`.  It still changes the coefficient
field and terminal consumer.  Therefore it is a promising supplier search,
not a repair of the existing scalar `CommonRoyCertificate`.

## 5. Field-by-field migration map

| RH field | Exact role | Current T4/Common--Roy field | Status |
|---|---|---|---|
| `Lambda_0,...,Lambda_m` | one integral chain | literal production/four-face lattices by window and filtration | partial; filtered leakage totalization still required |
| `K_j`, `K^[b]` | composable lift and its prefix | static `M_q` with translated grade packet `z_s -> 3E_s` | `M_q` exists; composable prefix maps do not |
| `y_v` | commuting integral input correspondence | candidate production translation/lowering on `z_s` | translation exists on the packet; full relation/lowering preservation open |
| `Z_(v,b)` | integral target polynomial | no literal T4 output correspondence | open |
| `p^P_v(b)` | exact price divided at one prefix | any clearing/return scalar | must be supplied and charged; no candidate identity yet |
| `A_v,B_v` | ordinary/enhanced local gain | grade factor `3` plus prospective Hasse/conormal gain | `3I_r` alone is finite gain, not a cumulative scalar return |
| `d_j` | actual class/stabilizer loss | Smith, saturation, collar, four-face and leakage cost | partially audited, not totalized on the consumer |
| injective theta prefix | nonzero every level | determinant `3^r` before evaluation | closed on the selected packet only |
| chain Gram `Z(theta)` | high-rank positive endpoint | actual T2/`Gamma^2` weighted Gram plus complement | provider under construction; same-object bridge open |
| covolume/product formula | consumes the same high-rank Gram | current scalar Common--Roy evaluation | wrong rank for `r>=2` |
| one terminal constant line | retained once | `a_q=3` | closed and must remain once |

The table isolates the central correction.  `3I_r` supplies an associated-
graded determinant, but it is not yet the analogue of the RH composite
`K^[r]`.  The RH consumer sees the full Gram determinant; the current
Common--Roy consumer sees only `lambda_3`.

## 6. Minimal transferable provider

The smallest useful new record is the following.  It is intentionally
stronger than a multinode nonvanishing statement and weaker than importing
the unitary theta theory.

```text
T4IntegralPrefixReturnProvider(N,m)

IPR-1  Object key:
       one hypothetical relation prime, one production/four-face label set,
       one integral basis, one evaluation family and one weighted metric.

IPR-2  Filtered chain:
       saturated lattices H_0,...,H_m and composable based maps K_j, whose
       associated-graded selected blocks are the literal 3I blocks.

IPR-3  Input action:
       commuting integral maps y_v preserving the relation ideal, Roy orbit,
       primitive constant and all labels.

IPR-4  Integral prefix identity:
       integral target operators Z_(v,b) and explicit integers P_v(b) with
       Z_(v,b) K^[b] = 3^P_v(b) K^[b] y_v for every prefix.

IPR-5  Coefficient/cost ledger:
       integral coefficients, the identity-term valuation, collision,
       phase, leakage, Smith, saturation and exceptional-prime ownership.

IPR-6  Prefix nonvanishing:
       injectivity or a positive Gram determinant on every actual prefix.

IPR-7  High-rank return consumer:
       a based alternating map on det(H_m) (or the proved Gamma^2 weighted
       endpoint plus a transverse complement), not the rank-one lambda_3,
       with controlled finite content and Archimedean height.

IPR-8  Budget:
       the literal product-formula margin after all layerwise and global
       costs is positive; the constant certificate a_q=3 occurs once.
```

The genuinely minimal new identity is IPR-4.  Without it, separate grade
divisibilities justify a determinant statement before evaluation but do not
give one cumulative returned inequality.  IPR-7 is independently necessary:
even a perfect prefix identity cannot pass through a rank-one terminal map
with nonzero top exterior power.

An alternative implementation of IPR-7 may use an
`UnramifiedUnitNodeProvider`.  Its minimum fields are: a global coefficient
field with a place of residue degree `f`, `r<=3^f` integral nodes distinct
modulo that place, simultaneous Roy smallness at every node and every complex
embedding, an integral norm/trace return, the actual weighted Gram after
restriction of scalars, and a complete degree/discriminant/height ledger.
Unit Vandermonde alone supplies none of the last four fields.

## 7. RH-specific suppliers that do not migrate by renaming

The following sources construct the RH provider but have no current map to
arbitrary algebraic logarithm labels:

- positive-definite unitary dual pairs and the Weil representation;
- Rallis inner-product identities and sharp-data injectivity;
- seesaw/Siegel--Weil exchange and stable-range descent;
- Gaussian counting of lattice neighbours producing B3.36;
- Hecke algebras preserving the declared integral lattices;
- one simultaneous `m`-fold anticyclotomic twist for all levels;
- Selmer/Ribet/Kisin denominator bounds and false-lift separation;
- Frobenius-orbit fillings and the synchronized global host;
- automorphic covolumes consumed by the final product formula.

Portable methodology consists only of the typed pattern: Dwork phase normal
form, alternating capacity, integral prefix intertwining, exact Gram
factorization, simultaneous parameter choice, and same-object terminal
consumption.  Each missing Schanuel supplier must be built and proved.

## 8. Consequence for the active route

The useful conclusion is narrower but sharper than "use multilevel theta".

1. Keep the literal `3I_r` packet as the associated-graded seed.
2. Do not spend effort adding scalar evaluation nodes unless a new resultant
   product-formula consumer is built simultaneously.
3. Search for an integral correspondence algebra on translated production
   grades that can satisfy IPR-4; filtered triangular Spencer/four-face
   totalization is part of this search.
4. Keep the terminal object high-rank and attach it to the actual
   T2/`Gamma^2` weighted metric with a positive complement.
5. Optimize `m` only after an actual quadratic transition bound and a linear
   per-grade net gain are on the same normalization.

This identifies a concrete research target.  It does not close Gate I and
does not prove Schanuel's conjecture.

## 9. Source anchors

Readable book:

- `sources/rh-lean-roadmap/docs/src/book/main.tex`, B3.18--B3.21;
- the same file, B3.29--B3.31 and B3.36--B3.43;
- appendix proofs `prf:B3.39`, `prf:B3.41`, `prf:B3.42`, `prf:B3.43`.

Short source:

- `sources/grh-lean-short/grh-lean-main/grh/src/New/Determinant/Chain/NormOfChain.lean`;
- `sources/grh-lean-short/grh-lean-main/grh/src/New/UpperBound/Seesaw/SeesawIdentity.lean`;
- `sources/grh-lean-short/grh-lean-main/grh/src/New/Reduction/Data/Sizes.lean`;
- `sources/grh-lean-short/grh-lean-main/grh/src/New/Reduction/MainInequality.lean`.
- `sources/grh-lean-short/grh-lean-main/grh/src/New/Congruences/Lifting/CupOrthogonalityBounds.lean`.

T4 comparison:

- `T4-ACTUAL-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md`;
- `T4-ACTUAL-MULTINODE-VANDERMONDE-RETURN-AUDIT.md`;
- `T4-ACTUAL-ENDPOINT-FINITE-SKI-AUDIT.md`;
- `T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md`.

Reproduce the low-memory source-anchor and algebra audit with

```powershell
python computations/check_rh_theta_prefix_return_vs_t4_vandermonde.py
```
