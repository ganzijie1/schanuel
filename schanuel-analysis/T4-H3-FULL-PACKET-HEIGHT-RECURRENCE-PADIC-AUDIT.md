# Full-packet height: Hermite--Pade, p-adic, and local Bezout audit

Date: 2026-11-28

## 0. Verdict

The full Kawashima staircase proves endpoint grade one after saturation, but
none of the audited primary sources turns that statement into a representative
of logarithmic height `o(s^2)`.

There is a sharp obstruction to the most direct nearest-neighbour strategy.
If `S_q(t)` is the `s x s` matrix of shifted Kawashima rows at layer `q`, then
the adjacent transfer has the form

```text
S_(q+1)(t) S_q(t)^(-1)=t^(-1)(U_q+t V_q),
```

and its `(1,1)` coefficient is exactly

```text
(U_q+tV_q)_(1,1)=t/(q+1)^s.                         (0.1)
```

Thus any recurrence that clears every full transition matrix separately pays
at least

```text
product_(q=1)^(s-1)(q+1)^s=(s!)^s,
log((s!)^s)=s^2 log s-s^2+O(s log s).               (0.2)
```

This is supercritical.  Prime support restricted to `p<=s` is therefore not a
height bound: the valuations, not the number of primes, are decisive.

```text
FULL_PACKET_ENDPOINT_GRADE_ONE:                     PROVED_PREVIOUSLY
ADJACENT_TRANSFER_TOP_COEFFICIENT:                  ONE_OVER_QPLUS1_TO_S
SEPARATELY_CLEARED_FULL_TRANSITIONS_HEIGHT_O_S2:    FALSE
KAWASHIMA_PUBLISHED_DENOMINATOR_BOUND_O_S2:         FALSE_IN_GROWING_RANK
P_ORDERING_REMOVES_FACTORIAL_POWER:                 FALSE
PRIME_SUPPORT_ALONE_IMPLIES_SHORT_BEZOUT:            FALSE
PRIME_ADAPTIVE_SHORT_LOCAL_BEZOUT:                  OPEN
LOG_HEIGHT_LITTLE_O_S2:                             NOT_PROVED
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact source object

For `1<=q,k<=s`, the row used in the full packet comes from the partial
fraction expansion

```text
1/[ product_(h=0)^(q-1)(x-h)^s (x-q)^k ].           (1.1)
```

Kawashima's Proposition 3.7 gives the exponential Pade row from these partial
fractions.  Proposition 3.8 transports it by `z -> log(1+t)`, and Corollary
3.9 gives the logarithmic polynomial row.  These are exact formulas, not an
analogy with multiple orthogonality.

Kawashima proves normality/perfectness and supplies denominator estimates.
Those results justify the full-packet spanning theorem already recorded in
`T4-H3-KAWASHIMA-FULL-PACKET-PRIME-ADAPTIVE-AUDIT.md`.  They do not state a
short integral saturation theorem.

Primary source:

- M. Kawashima, *Pade approximations for products of functions*, Proposition
  3.7, Proposition 3.8, Corollary 3.9, and Lemma 4.2,
  <https://arxiv.org/abs/2511.10057>.

## 2. Exact nearest-neighbour denominator obstruction

Take the `k=1` row of (1.1).  At the newest root `x=q`, its simple-pole
coefficient is

```text
c_q=1/product_(h=0)^(q-1)(q-h)^s=1/(q!)^s.          (2.1)
```

After the logarithmic transform and multiplication by `t^(s-q)`, this is
exactly the degree-`s`, channel-zero boundary coefficient.  Boundary
triangularity says that the `k=1` row is the only row whose first pivot occurs
in that channel.  Comparing the highest boundary term at layers `q` and
`q+1` therefore gives

```text
(t S_(q+1)S_q^(-1))_(1,1)
 =t [1/((q+1)!)^s]/[1/(q!)^s]
 =t/(q+1)^s.                                        (2.2)
```

This proves (0.1) for every `s,q`; the finite matrices in the checker only
verify the indexing convention.  Equation (0.2) follows from Stirling.

Mahler's transfer-matrix theory for perfect systems proves that adjacent
Pade systems are related by polynomial matrices and gives determinant
identities.  It does not bound the bit height of a primitive integral
normalization.  Formula (2.2) shows why that missing arithmetic statement is
substantial in the present growing-rank regime.

Primary source:

- K. Mahler, *Perfect systems*, Compositio Math. 19 (1968), 95--166,
  especially the transfer matrices introduced in the opening summary,
  <https://www.numdam.org/item/CM_1968__19_2_95_0/>.

## 3. Why general nearest-neighbour recurrences do not repair it

Van Assche proves nearest-neighbour recurrences for normal multiple
orthogonal systems.  Their coefficients are ratios of moment determinants,
and compatibility is expressed by partial difference equations.  This gives
an algebraic propagation law once normality is known.  It gives no integral
coefficient-height or `p`-adic valuation estimate for those determinant
ratios.  Moreover, the present number of functions is `s`, so a theorem with
constants depending on the number of measures is not uniform enough.

The theory can organize the packet but cannot replace the missing valuation
bound.  In particular, zero-curvature/path-independence does not imply that
the denominators in (2.2) cancel in a marked grade-one representative.

Primary source:

- W. Van Assche, *The nearest neighbor recurrence coefficients for multiple
  orthogonal polynomials*, J. Approx. Theory 163 (2011), 1427--1448,
  <https://arxiv.org/abs/1104.3778>.

## 4. Published denominator control is supercritical here

In Kawashima's Lemma 4.2, the common denominator contains, in the one-block
logarithmic specialization, a factor of the form

```text
(n+2)!^s d_(n+1)^s.                                 (4.1)
```

The paper uses fixed function rank while the approximation parameter grows.
Our diagonal regime has both `n=Theta(s)` and rank `s`.  Consequently even
the factorial part alone has

```text
log((n+2)!^s)=Theta(s^2 log s),                     (4.2)
```

not `o(s^2)`.  This estimate is a valid common denominator, but it is not the
primitive denominator after saturation across the full packet.

Bhargava's `p`-ordering formalism gives the intrinsic local factorials for
integer-valued interpolation.  On consecutive integers the relevant
factorial is the ordinary factorial; with confluence `s`, its valuation is
multiplied by `s`.  Thus `p`-orderings explain the factor

```text
s v_p(q!)                                             (4.3)
```

in (2.1); they do not cancel it.  They become useful only after one proves
that a particular cross-row saturated combination avoids paying the full
local factorial.

Primary source:

- M. Bhargava, *P-orderings and polynomial functions on arbitrary subsets of
  Dedekind rings*, J. reine angew. Math. 490 (1997), 101--127,
  <https://eudml.org/doc/153942>.

## 5. Prime-adaptive local Bezout: exact interface and missing estimate

Let integral packet generators have endpoint coordinates `g_1,...,g_M`.
Full-packet grade one says

```text
gcd(g_1,...,g_M)=1.                                  (5.1)
```

Equivalently, for every prime `p` at least one local generator is a `p`-adic
unit after saturation.  This is an ideal statement.  It does not bound the
coefficients `u_i` in

```text
sum_i u_i g_i=1.                                     (5.2)
```

Prime support alone cannot do so.  Even the two-generator family

```text
g_1=2^A,    g_2=3^A
```

has grade one and support in two fixed primes.  If
`u 2^A+v 3^A=1`, then `v!=0`; the reverse triangle inequality gives

```text
|u| 2^A >= 3^A-1,
```

after choosing the smaller of the two signs.  Thus every Bezout inverse has
`Theta(A)` bits.  Taking `A=Theta(s^2)` already exhausts the target budget.
Hence one needs valuation bounds, not merely a list of relevant primes.

The exact sufficient statement still missing is the following.

```text
Short marked local-Bezout theorem.

For every p<=s, select cross-layer packet combinations whose endpoint ideal
is Z_p and whose primitive coefficient vector has local normalization cost
lambda_p(s), in a way compatible under CRT, such that

  sum_(p<=s) lambda_p(s) log p=o(s^2)

and the Archimedean norm of the glued representative is exp(o(s^2)). (5.3)
```

The local Smith recurrence from the preceding audit proves that the final
endpoint exponent is zero.  It does not prove (5.3).  The canonical full
transition route fails by (0.2), so a successful proof must exploit
cross-row content cancellation before clearing denominators.  Clearing each
row, each layer, or each transition separately irreversibly loses that gain.

## 6. Precise conclusion

Hermite--Pade perfectness and nearest-neighbour recurrence supply the correct
algebraic skeleton.  `p`-adic denominator theory identifies the local
factorial obstruction.  Neither supplies the short marked saturation needed
for the affine grade-one fiber.

The viable next calculation is not a larger global Smith form.  It is a
fraction-free adjacent-layer elimination that records, for each prime, the
content cancelled **between rows before normalization**.  A proof must show
that the surviving marked valuation ledger satisfies (5.3).  Until then,
full-packet grade one does not imply `log H=o(s^2)`.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_full_packet_height_recurrence_padic.py
```

The checker uses `O(s)` memory for the all-`s` identities.  It verifies
(2.1), the degree counts, Stirling-scale growth, and the exact small transfer
matrices only for indexing calibration.  Finite data are not used as an
asymptotic theorem.
