# Minimum 2-adic basis and the fundamental-circuit parity packet

## 0. Result

Let `J` be any rank-`T` integer matrix with `D>T`, and let

```text
K_Z=ker(J:Z^D -> Z^T).
```

Choose a nonsingular `T`-column basis `B` minimizing
`v_2(det J_B)` among all nonsingular column bases.  For every nonbasis
column `e`, take the primitive integral fundamental circuit `q_e` supported
on `B union {e}`.  Then

```text
q_e[e] is odd,
q_e[f]=0 for distinct nonbasis columns e,f.             (0.1)
```

Consequently the `D-T` vectors `q_e` reduce to a basis of
`K_Z/2K_Z`.  Their integral span has odd index in `K_Z`.  Thus a
2-saturated primitive parity staircase always exists, even when every raw
maximal minor is even.

This removes `PrimitiveSupportExchange` as an existence requirement for
the parity packet.  It does not bound the Archimedean/Roy height of the
fundamental circuits or their reduced basis, so it does not prove the
marked affine Siegel estimate.

## 1. Proof

Fix a nonbasis column `e`.  The unnormalized fundamental circuit has
coordinates

```text
c_e[e]=det J_B,
c_e[b]=+/- det J_(B-b+e) for b in B,                  (1.1)
```

and zero elsewhere.  Let `g_e` be the gcd of its nonzero coordinates and
put `q_e=c_e/g_e`.  By the minimality of `B`,

```text
v_2(det J_(B-b+e)) >= v_2(det J_B)                    (1.2)
```

whenever the exchanged determinant is nonzero.  Therefore

```text
v_2(g_e)=v_2(det J_B),                                (1.3)
```

and `q_e[e]=det J_B/g_e` is odd.  No other fundamental circuit `q_f`
has a nonzero `e`-coordinate.  Restricting the circuit-coordinate matrix
to the nonbasis rows therefore gives a diagonal matrix with odd diagonal.
The reductions of the `q_e` are linearly independent over `F_2`.

Because `K_Z` is saturated in `Z^D`, it is free of rank `D-T`, and
`K_Z/2K_Z` has dimension `D-T`.  The independent reductions hence form a
basis.  Equivalently, the index of their span in `K_Z` is odd.  QED.

The proof works prime by prime: a basis minimizing `v_p(det)` yields a
`p`-saturated fundamental-circuit packet.  A single basis need not minimize
at several primes simultaneously.

## 2. Application to the active exponential jets

For `A,B>=1`, the raw exponential-jet matrix has mod-two rank at most four.
Thus when `T>4` every raw `T`-minor is even.  This does not obstruct the
theorem: the common minimal power of two is divided out separately in each
primitive fundamental circuit, after which its distinguished nonbasis
coordinate is odd.

This explains precisely why searching for a raw odd Pluecker chart was too
strong.  It also avoids the scalar-diamond/internal-deletion ambiguity:
one need not predict where a profile circuit has odd support.  The selected
global minimum basis fixes one distinct odd pivot for every nonbasis column.

## 3. What remains metric

Write `d=D-T`.  The packet proves

```text
span_Z{q_e} tensor Z_2 = K_Z tensor Z_2.              (3.1)
```

It gives no useful bound for `max ||q_e||_Roy`.  Cramer's formula shows that
the remaining coefficients are Pluecker ratios

```text
det J_(B-b+e) / g_e.                                  (3.2)
```

Their 2-adic valuations are controlled by exchange margins, but their real
absolute values can still be large.  Moreover the packet can have a large
odd global index even though its 2-adic index is one.

The corrected next theorem is therefore not parity support exchange.  It is
an adelic basis-selection theorem:

```text
RoyMetrizedMinimumBasis:
  choose a 2-adically minimum basis B such that all fundamental Pluecker
  ratios, after the literal Roy column gauge, obey a uniform hereditary
  height bound under the restrictions/contractions used by the HN flag.
                                                               (3.3)
```

This is exactly the gauge-fixed forced-basis margin `tau` isolated in the
valuated-matroid audit, now attached to an explicit parity packet.  If (3.3)
supplies the all-quotient bound required by Bost, the packet simultaneously
preserves the marked mod-two class.

### 3.1 Hereditary finite-place existence

The theorem is representation-theoretic and may be reapplied after every
deletion, contraction, saturated restriction, or quotient that is again
presented as the kernel of an integer matrix.  Choosing a fresh
minimum-`v_2` basis there gives a 2-saturated fundamental-circuit frame with
zero Bockstein-closure depth.  Hence

```text
HEREDITARY_2SATURATED_FRAME_EXISTENCE: PROVED.        (3.4)
```

This does not give a coherent HN frame.  The minimizing bases can jump
between adjacent quotients, and the transition matrices can have critical
Roy height.  What remains is

```text
CoherentMetrizedHNFrame:
  select or compare these local minimum bases with o(N) total transition
  height while retaining the same marker and quotient metrics.       (3.5)
```

Thus profile Bockstein closure is needed only when one insists on the
profile-generated lattice; finite-place frame existence itself is general.

## 4. Exact finite audit

The checker uses the exponential-jet instance `(A,B,T)=(2,2,5)`.  Its raw
mod-two rank is four, hence every raw maximal minor is even.  It enumerates
all maximal minors, selects a minimum-valuation basis, constructs every
primitive fundamental circuit, and verifies the diagonal odd pivots and
full `D-T` mod-two rank.

Run:

```powershell
python computations/check_t4_minimum_2adic_basis_fundamental_circuit_packet.py
```

## 5. Status

```text
MINIMUM_2ADIC_BASIS_EXISTS:                         PROVED
FUNDAMENTAL_CIRCUIT_DISTINGUISHED_PIVOTS_ODD:       PROVED
FUNDAMENTAL_CIRCUIT_PACKET_ODD_SATURATION:          PROVED
HEREDITARY_2SATURATED_FRAME_EXISTENCE:              PROVED
RAW_ODD_PLUECKER_CHART_REQUIRED:                    FALSE
PRIMITIVE_SUPPORT_EXCHANGE_REQUIRED_FOR_EXISTENCE:  FALSE
ROY_METRIZED_MINIMUM_BASIS:                         OPEN
COHERENT_METRIZED_HN_FRAME:                         OPEN
ACTIVE_MARKED_SHORT_PACKET:                         OPEN
SCHANUEL_PROVED:                                    FALSE
```
