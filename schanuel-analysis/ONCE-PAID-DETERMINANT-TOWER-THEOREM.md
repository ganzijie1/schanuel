# Once-paid determinant tower theorem and Schanuel endpoint contract

Date: 2026-11-26

## 1. Claim boundary

This note extracts a theorem that is independent of theta functions, CM fields,
Shimura varieties, period lattices and the RH cover providers.  Those objects may
instantiate the contract, but none occurs in its hypotheses.

The theorem is a genuine telescoping statement.  It does not manufacture a common
determinant line from vector-space isomorphisms, and it does not turn fixed numerical
rank checks into a uniform terminal estimate.  Its value is to isolate exactly what
T4 and T2 must supply before RH's once-paid determinant methodology can be used in a
Schanuel contradiction.

## 2. Abstract data

Fix a finite chain `0,...,m`.  An `OncePaidDeterminantTower` consists of:

1. a rational space `W`, a single saturated lattice `L` in `W`, and its primitive
   based line `Lambda = det(L)`;
2. for every level `i`, a presentation of this same `L`, a positive metric `g_i` on
   `W_R`, and a normalized height `H_i`;
3. based transition maps whose finite index and archimedean Gram terms are computed
   on `Lambda`, with additive determinant increment `delta_i`;
4. a strictly decreasing grade on every nonterminal transition, so the displayed
   terminal level is reached without a stagnating branch;
5. a nonnegative joint-energy charge `e_i`, a bad-rank share `beta_i` in `[0,1]`,
   and a loss bound `M_i` for the bad quotient;
6. one terminal estimate `H_m <= T`.

The same-object condition in item 1 is literal.  It may be replaced by proved based
isometries carrying the primitive line, distinguished class and consumer functional.
An abstract isomorphism, equality of rank, equality of Smith factors or integral
unimodularity without metric control is not enough.

## 3. Provider hypotheses

For `0 <= i < m`, require the local consumer inequality

```text
H_i <= H_(i+1) + delta_i + c_E * e_i + beta_i * M_i.       (3.1)
```

Require four global certificates:

```text
DET-COCYCLE:   sum_i delta_i
             = deg(Lambda,g_m)-deg(Lambda,g_0) <= D;

JOINT-ENERGY:  sum_i e_i <= E;

BAD-RANK:      sum_i beta_i*M_i <= B;

TERMINAL:      H_m <= T.                                  (3.2)
```

`DET-COCYCLE` must be proved from the common based determinant line.  At every
transition, the finite index and Gram ratio use the same basis change.  The cocycle
then turns all intermediate changes into the two endpoint metrics.  Merely assuming
separate per-level bounds and summing them is not an implementation of this field.

`JOINT-ENERGY` is likewise a single norm-square or trace budget for the entire
family of descent maps.  The hypothesis is not satisfied by multiplying one local
inverse norm at every level.  `BAD-RANK` permits large behaviour on a small quotient,
but charges its rank share times an actual loss bound.  Small rank alone is not a
bound when `M_i` is unknown.

## 4. The theorem

**OncePaidDeterminantTower theorem.**  Under (3.1)--(3.2),

```text
H_0 <= T + D + c_E*E + B.                               (4.1)
```

In particular, the right side contains no extra factor `m` multiplying `D`, `E`,
or `T`.

**Proof.**  Sum (3.1) over `i=0,...,m-1`.  The height terms telescope to
`H_0-H_m`.  Substitute the determinant cocycle, joint-energy, bad-rank and terminal
bounds in (3.2).  This gives (4.1).  The determinant statement is what identifies
the sum of local finite/Gram changes with one endpoint difference; without it,
the algebra proves only a sum of unrelated local charges.  QED.

The same proof works for a finite well-founded branching tower after weighting each
edge by its occupation mass.  Then `TERMINAL` and the three budgets are weighted
sums.  No symmetry conclusion follows from a common kernel or stagnation unless a
separate equivariance/rigidity theorem classifies it.

## 5. Asymptotic Schanuel-use corollary

Let the tower depend on the Roy parameter `N`, and let `u` be the small-value
exponent.  If the same actual certificate family satisfies

```text
T_N + D_N + c_E*E_N + B_N = o(N^u),                   (5.1)
```

then its initial normalized height is `H_0(N)=o(N^u)`.  A polynomial tower length is
harmless only when (3.2) is already a joint bound; polynomial length does not turn a
fixed local loss into an once-paid loss.

This corollary supplies a height input to `CommonRoyCertificate`.  It is not the Roy
product-formula contradiction itself.  The primitive constant, evaluation smallness,
finite divisor and the metric height must still refer to one augmented endpoint map.

## 6. Exact relation to II2 and III2

The reusable RH contributions are:

- II2: saturation-first quotient, primitive exterior line, paired finite-index/Gram
  accounting, affine-normalized slope and threshold/corank averaging;
- III2: strict good-cover progress, a single row/cover/component quantifier order,
  joint descent energy, bad-rank dilution and a terminal/interior split;
- the cross-layer determinant package: one charge owner for finite index, Gram,
  field normalization, frame defect, descent energy and bad rank.

The nonportable providers are theta/period lattices, totally-complex place pairing,
Petersson or Tamagawa normalization, compactification/top-Chern proportionality,
Hilbert--Samuel input, and the RH `L3` consumer.  None can be used to satisfy a field
of `OncePaidDeterminantTower` on the Schanuel side.

III2 itself has not yet supplied its full chain-indexed determinant cocycle.  Thus
this theorem formalizes the missing interface identified by the RH audit; it does
not retroactively mark III2 complete.

## 7. T4 fixed-packet hypothesis check

| Tower field | Fixed actual T4 evidence | Status for Schanuel use |
|---|---|---|
| integral endpoint | actual-labelled `M: Z^1164 -> Z^144` and primitive constant `E` | closed for this packet |
| saturated rank-one quotient | `ker([M|-E])/(ker M,0)`, image ideal `3Z E` | closed for this packet |
| finite determinant data | exact Smith group, constant factor `3`, common-bulk cancellation | closed for this packet only |
| raw Euclidean metric | exact leverage `32317/420660` and quotient Gram `32317/46740` | closed on the displayed metric |
| finite raw T2 pullback | controlled maps with `C=0`, constant augmentation and exact raw pullback | closed on this packet |
| all-cutoff common lattice | actual returned faces and arbitrary-relation bases for every `N` | open |
| chain determinant cocycle | one `Lambda_N` with compatible adjacent-window transitions | open |
| weighted T2 metric | all-parameter falling/Birkhoff Gram on that same source | open |
| joint energy | one subcritical condition-number/Gram budget for all transitions | open |
| bad-rank share | fixed exact rank may set a local bad share to zero, but gives no uniform tower certificate | open uniformly |
| terminal estimate | exact fixed raw leverage exists; all-`B` weighted reciprocal-height bound does not | open uniformly |
| Roy consumer binding | same augmented map carries primitive constant, evaluation row and full-box small values | open |

The literal all-`q` attachment has a uniformly coercive standard Euclidean Gram, but
its rank `2q`, absent distinguished constant and different metric prevent it from
serving as the T2 terminal object.  Its bounded inverse is not `JOINT-ENERGY` for the
actual augmented CommonRoy family.

## 8. T2 terminal hypothesis check

T2 supplies substantial structure: rational stable-frame surjectivity, explicit
weighted falling coordinates, exact fixed-parameter Gram/leverage calculations,
uniform bottom annihilation statements, a 45-dimensional joint mode-colour closure,
and finite all-`B` rank reductions.

It does not yet supply the theorem needed in (3.2): on the actual all-parameter
endpoint and its stated weighted metric, the distinguished terminal covector must be
transverse with polynomial reciprocal height.  Fixed `B` scans, matching Smith
exponents, formal gauges and rank closure do not imply this estimate.

The minimal T2 provider is therefore:

```text
WeightedTerminalEstimate(N):
  an explicit positive Gram G_T2,N on the actual stabilized source,
  an exact primitive terminal coordinate e_N,
  e_N in image(D_T2,N),
  min {x^T G_T2,N x : D_T2,N x=e_N} <= exp(o(N^u)),
  with the reciprocal transversality denominator <= exp(o(N^u)).        (8.1)
```

Both the upper norm and reciprocal transversality clauses are needed: a small vector
in a changing rational chart does not control the height of its primitive exterior
coordinate.

## 9. Minimal CommonRoy bridge

After (8.1), one further hypothesis is necessary and sufficient to connect the
current T4 finite packet to the T2 terminal budget:

```text
MetrizedAugmentedEndpointBridge(N,p):
  S_N,T_N intertwine the actual T4 augmented endpoint and D_T2,N;
  S_N,T_N preserve the primitive constant and evaluation functional;
  their finite cokernel exponent divides the already charged D_fin(N);
  the pullback of G_T2,N is the metric used on the T4 quotient;
  log cond(S_N)+log cond(T_N)=o(N^u);
  all maps descend through the saturated relation quotient and returned faces.
                                                                    (9.1)
```

For a nonsplit endpoint, (9.1) may be supplied by the controlled-isogeny equation

```text
d_N C_N = P_N X'_N + Y'_N R_N,       d_N divides D_fin(N),
lambda_raw Y'_N + d_N lambda_ext = 0,
log(1+norm_1 X'_N)+log(1+norm_1 Y'_N)=o(N^u).          (9.2)
```

The finite actual packet proves a raw, split instance of this pattern.  It does not
prove the all-parameter weighted instance.  For arbitrary relation primes, one also
needs a bounded tangent connection or based division algorithm; primality, strict
support and Smith exponents alone do not provide (9.2).

Thus the smallest honest missing package is exactly two named providers:
`WeightedTerminalEstimate` and `MetrizedAugmentedEndpointBridge`.  Once they are
proved on the same family, their transition distortion becomes `E_N`, the existing
finite divisor becomes the once-paid determinant endpoint term `D_N`, fixed-rank
defects enter `B_N`, and (4.1) is directly consumable by Gate I.

## 10. Failure certificates

Reject an instantiation if it:

1. uses a different saturation, primitive constant or evaluation row at two levels;
2. pairs finite Smith data from one basis with a Gram bound from another without a
   based transition and its condition number;
3. replaces the weighted T2 metric by the raw Euclidean metric;
4. multiplies a local inverse norm at every level instead of proving joint energy;
5. declares bad rank harmless without bounding the loss on the bad quotient;
6. treats fixed `B`, fixed `q` or one evaluated relation prime as uniform in `N,p`;
7. counts a denominator already present in `D_fin` a second time in the metric bridge;
8. imports theta, period, CM, Petersson or compactification providers;
9. infers a Schanuel contradiction from (4.1) without binding the Roy small-value
   columns and product-formula consumer to the same augmented map.

## 11. Low-memory audit

`computations/once_paid_determinant_tower_audit.py` checks the theorem statement,
the two minimal missing providers and fixed anchors in the RH determinant, III2, T4
actual quotient, controlled-isogeny, T2/T4 endpoint and Schanuel gate documents.  It
does not scan the full corpus or invoke Lean.
