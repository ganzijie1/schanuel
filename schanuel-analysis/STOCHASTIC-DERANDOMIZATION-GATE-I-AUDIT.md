# Stochastic analysis and deterministic Gate-I certificates

Date: 2026-11-27

## 1. Verdict

Random analysis can be used in the current programme, but only in a sharply
limited role.  It can prove the existence of a sparse weighted frame after an
exact same-object observation family has already been constructed.  A finite
integer frequency vector can then replace the random sample, and its two Gram
inequalities can be checked over the rationals.  The resulting theorem is
deterministic and is eligible for the height ledger.

Randomness cannot construct the missing raw-to-actual map, preserve a primitive
integral class merely from singular values, or turn a high-probability estimate
into the universal all-parameter statement required by Gate I.  In particular,
it does not repair the object obstruction in the current T2--T4 assembly.

For the A2 binary recurrence, a Feynman--Kac/path expansion is exact as a formal
generating function.  Ordinary probability estimates discard parity and hence
cannot prove that a leading coefficient in `F_2` is nonzero.  A useful path
argument must end in a deterministic odd-path certificate, such as a
weight-preserving involution pairing every minimal path except one.

```text
RANDOM FRAME SAMPLING AS A DISCOVERY/EXISTENCE TOOL          VALID
FINITE SAMPLE -> EXACT RATIONAL GRAM CERTIFICATE             PROVED
PROBABILITY REMAINING IN THE FINAL GATE-I CLAIM              INADMISSIBLE
RANDOM FRAME CREATES A RAW->ACTUAL SAME-OBJECT MAP            FALSE
RANDOM SINGULAR VALUES CONTROL PRIMITIVE CONTENT              FALSE
FEYNMAN--KAC FORMAL PATH EXPANSION FOR A2                     VALID
POSITIVE PATH MASS IMPLIES ODD BINARY LEADING COEFFICIENT     FALSE
ODD MINIMAL-PATH INVOLUTION PROVIDER                          SPECIFIED
GATE I / SCHANUEL                                             OPEN
MASULLO_940_PAGE_ROUTE                         EXCLUDED_FALSE_PROOF
```

The Masullo 940-page false proof is not read, cited, or used.

## 2. A finite rational derandomization theorem

Let `b_1,...,b_s in Q^n` and let `p_i>0` be rational with
`sum_i p_i=1`.  Suppose

```text
G=sum_i p_i b_i b_i^T > 0.                                  (2.1)
```

Set the leverage bound

```text
R=max_i b_i^T G^(-1)b_i.                                    (2.2)
```

Sample indices independently with probabilities `p_i`.  For a sample of size
`m`, let `k_i` be the number of occurrences of index `i` and put

```text
G_k=(1/m) sum_i k_i b_i b_i^T.                              (2.3)
```

For `0<epsilon<1`, an elementary sphere-net plus Hoeffding argument gives a
positive probability of

```text
(1-epsilon)G < G_k < (1+epsilon)G                           (2.4)
```

whenever

```text
m > (2 R^2/epsilon^2)(n log 9+log 2).                       (2.5)
```

Indeed, after conjugating by `G^(-1/2)`, every sampled quadratic form on a
unit vector lies in `[0,R]` and has mean one.  Hoeffding at tolerance
`epsilon/2`, followed by a `1/4`-net of size at most `9^n`, has failure
probability at most

```text
2*9^n*exp(-m epsilon^2/(2R^2)) < 1.
```

The standard net inequality then upgrades the scalar estimates to (2.4).
The constant is deliberately elementary rather than optimal.

Positive probability proves that at least one integer vector

```text
k_i>=0,  sum_i k_i=m                                      (2.6)
```

has (2.4).  The lexicographically first such vector is a deterministic
function of the rational input.  More importantly, a proposed `k` is checked
without floating point or probability: clear denominators in

```text
G_k-(1-epsilon)G,   (1+epsilon)G-G_k                       (2.7)
```

and verify positive definiteness by exact rational `LDL^T` or Sylvester
minors.  Thus probability is eliminated before the certificate enters the
proof chain.  The new averaging denominator is only `m`, with logarithmic
height `log m`.

This yields the following provider schema.

```text
ExactRationalFrameDerandomization(N):
  object_key             the actual endpoint/source key;
  based_source           the literal saturated rational lattice;
  candidate_rows b_i     exact maps on that based source;
  probabilities p_i      positive rationals summing to one;
  reference_gram G       exact identity (2.1), positive definite;
  leverage_bound R       exact proof of (2.2);
  epsilon,m              rational epsilon and integer sample bound;
  frequencies k_i        nonnegative integers satisfying (2.6);
  lower_gram_certificate exact positivity of the first matrix in (2.7);
  upper_gram_certificate exact positivity of the second matrix in (2.7);
  owner_intertwining     relation/lowering/window/endpoint labels preserved;
  height_ledger          log m and all row/probability denominators are o(N^u).
```

The random proof can establish existence of `frequencies`; the provider itself
contains the exact frequencies and exact inequalities.

## 3. What this does and does not solve for T2--T4

If the candidate rows are already observations of the actual T4 or divided-
square source, (2.4) gives a deterministic near-isometry on that same object.
It can then supply a kernel-positive complement or sparsify a large family of
valid observations.  Since the bound in (2.5) is polynomial whenever `R,n`
are polynomial, the extra frequency denominator has only logarithmic height.

However, the theorem begins with the rows `b_i` on the actual source.  It does
not emit any of the currently missing maps

```text
T4_actual -> Gamma^2(F_T2) -> direct_sum(seven-layer fibres). (3.1)
```

Nor does a frame inequality identify the primitive constant, evaluation row,
saturated quotient, or finite Smith owner.  Therefore random frames can
advance the positive transverse-complement field after (3.1) is built, but
cannot prove `MetrizedAugmentedEndpointBridge` by themselves.

There is a second boundary.  Good real singular values do not control the gcd
of maximal minors.  Hence randomized sign sketches or Johnson--Lindenstrauss
maps do not supply primitive Pluecker content.  The exact finite-place ledger
must be checked separately on the same frequency certificate.

## 4. A2 as a path problem over `F_2`

Write a coefficient-aware transition as a finite or locally finite weighted
directed graph.  A path `pi` has cost `c(pi)` (the `q`-degree) and binary
weight `w(pi)`.  The exact formal Feynman--Kac identity is

```text
[q^d] ell T_j...T_1 x
 = sum_(pi: c(pi)=d) w(pi)  in F_2.                       (4.1)
```

Equation (4.1) is useful because the first nonzero coefficient is a shortest-
path parity.  It also exposes why ordinary stochastic estimates are
insufficient: two paths have positive real mass but sum to zero in `F_2`.
Neither a lower bound on expected path mass nor a small-ball estimate proves
odd parity.

The deterministic replacement is an `OddMinimalPathProvider`:

```text
OddMinimalPathProvider(j):
  exact_transition_graph the moving-window A2 graph for return j;
  drift                  the claimed minimal cost d_j;
  canonical_path         one binary-weight-one path of cost d_j;
  pairing_involution     a fixed-point-free involution on every other
                         binary-weight-one path of cost d_j;
  cost_preservation      paired paths have the same cost and endpoint;
  no_lower_path          every path of cost <d_j has binary weight zero;
  translation_rule       all fields transport from j to j+1, including
                         newly entering external states.
```

The involution proves that the coefficient at `q^(d_j)` is one for every
`j`.  A finite automaton or transfer matrix can encode the pairing.  Random
walk simulation may discover the canonical path and likely pairing rule, but
only the exact involution and all-return translation rule close the theorem.

For the present rho-two orbit, the observed valuation sequence suggests
`d_j=4+j`.  The precision-six identity verifies only the first finite window.
No all-return involution or equivalent leading-form recurrence has yet been
constructed, so `BinaryDoubleHasseStrictness` remains open.

## 5. Classification of permissible stochastic claims

| Claim | Logical status | Gate-I use |
|---|---|---|
| Monte Carlo scan finds no small singular value | heuristic finite evidence | none |
| matrix concentration gives success probability `>0` at fixed `N` | finite existence theorem | only after exact witness extraction |
| exact integer frequencies satisfy rational Gram inequalities | deterministic theorem | usable if same-object and height fields hold |
| random path has positive chance to hit the A2 output | real-probability statement | does not control parity |
| exact odd minimal-path involution for every return | deterministic theorem | usable for all-order leading nonvanishing |
| high probability for each `N` separately | quantifier-incomplete | not a uniform Gate-I provider |

## 6. Current impact

Random analysis supplies a legitimate search and existence mechanism for two
specific tasks:

1. sparsifying an already correctly typed family of actual-source observations
   while preserving its Gram within a rational factor;
2. discovering an A2 shortest-path pairing or finite-state recurrence later
   certified exactly.

It does not currently close either bottleneck.  The next concrete uses are to
apply the rational certificate search to the actual `Gamma^2` observation rows
once the T2 vector-state provider emits them, and to search the variable-
precision A2 graph for a translation-invariant parity involution.

Run

```powershell
python computations/check_stochastic_derandomization_gate_i.py
```

for exact rational Gram-certificate and path-parity checks.
