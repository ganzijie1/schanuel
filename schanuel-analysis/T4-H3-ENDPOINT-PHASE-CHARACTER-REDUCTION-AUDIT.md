# Endpoint phase character after the IJCS no-go

Date: 2026-11-28

## 0. Verdict

Let `A=A_s`, `b=(s^h)_(0<=h<N)`,

```text
S=ker_R A,       Lambda=ker_Z A,       P=P_S,
L=Lambda^*=P Z^n.
```

Assume the already proved endpoint-one solvability and choose
`c_0 in Z^n` with `A c_0=-b`.  The minimum-Euclidean-norm real solution
and the actual affine phase are

```text
c_*=-A^t(AA^t)^(-1)b,
delta=c_0-c_*=P c_0 in S/Lambda.                      (0.1)
```

For every dual vector `xi=Pz`, `z in Z^n`, its pairing with the endpoint
phase has the exact arithmetic formula

```text
<xi,delta> = integer + (Az)^t(AA^t)^(-1)b.            (0.2)
```

Thus the global IJCS no-go does not by itself obstruct the endpoint coset.
A short dual vector matters through both its norm and the residue

```text
alpha_s(Pz)=(Az)^t(AA^t)^(-1)b mod Z.                 (0.3)
```

The phase-zero vectors form a sublattice `L_0=ker alpha_s`.  If

```text
q_s=min {q>=1:q A^t(AA^t)^(-1)b in Z^n},             (0.4)
```

then

```text
[L:L_0]=q_s.                                          (0.5)
```

Equation (0.5) is exact, but it does not prove that the exponentially short
vectors forced by the confluent-minor no-go lie in `L_0`.  Small exact
values of `q_s` grow rapidly, so treating this index as negligible would be
unjustified.  The replacement for IJCS must be a phase-filtered theta or
closest-vector estimate, not another phase-blind minimum.

```text
ENDPOINT_MINIMUM_NORM_PHASE_FORMULA:                 PROVED
DUAL_ENDPOINT_CHARACTER_FORMULA:                    PROVED
PHASE_ZERO_SUBLATTICE_INDEX_EQUALS_PHASE_ORDER:      PROVED
CONFLUENT_MINOR_IJCS_NOGO_INDEPENDENTLY_CHECKED:     PASS
SHORT_DUAL_VECTORS_ALL_PHASE_ZERO:                   NOT_PROVED
PHASE_ORDER_EXP_o_S4:                                NOT_PROVED
PHASE_FILTERED_ENDPOINT_CVP_BOUND:                   OPEN
SUBCRITICAL_ENDPOINT_HEIGHT:                        OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact phase formula

Put `M=AA^t`.  Since `A` has full row rank,

```text
A c_*=-b,       c_* in row_R(A),
P=I-A^t M^(-1)A.                                     (1.1)
```

Using `A c_0=-b` gives

```text
P c_0=c_0-A^t M^(-1)A c_0
     =c_0+A^t M^(-1)b
     =c_0-c_* =delta.                                 (1.2)
```

For `xi=Pz`, self-adjointness and idempotence of `P` yield

```text
<xi,delta>
 =<Pz,Pc_0>
 =<z,Pc_0>
 =z^t c_0+(Az)^t M^(-1)b.                            (1.3)
```

The first term is integral, proving (0.2).  The residue is independent of
the chosen integral lift `z`: changing `z` without changing `Pz` changes
the right side by an integer, as is also immediate from the intrinsic
pairing `<xi,delta> mod Z`.

The familiar phase-specific transference lower bound is therefore

```text
dist_infinity(delta,Lambda)
 >= dist(alpha_s(xi),Z)/||xi||_(K^o).                 (1.4)
```

Unlike global covering transference, (1.4) makes clear that a very short
dual vector with zero endpoint character gives no lower obstruction.

## 2. Order and the phase-zero sublattice

The class `delta in S/Lambda` is torsion.  From (1.2), for an integer `q`,

```text
q delta in Lambda
 iff q A^t M^(-1)b in Z^n.                            (2.1)
```

Indeed, the right side makes `q delta=q c_0+q A^tM^(-1)b` integral, and
`A delta=0`; the converse follows by subtracting `q c_0`.

The standard perfect pairing

```text
L x (S/Lambda) -> R/Z
```

identifies `alpha_s` with evaluation at `delta`.  A torsion point of exact
order `q_s` induces a character with image the cyclic group of order
`q_s`.  The first isomorphism theorem proves

```text
L/L_0 isomorphic to image(alpha_s),
[L:L_0]=q_s.                                          (2.2)
```

Consequently

```text
det(L_0)=q_s det(L)=q_s/sqrt(det H_s).                (2.3)
```

Minkowski only gives

```text
lambda_1(L_0)
 <=sqrt(k) q_s^(1/k) det(H_s)^(-1/(2k)).              (2.4)
```

The new factor `q_s^(1/k)` is decisive.  To force an exponentially short
phase-zero vector from the previous minor ratio one would need a sufficiently
strong upper bound on `log q_s`; no such bound has been proved.

## 3. Exact small values

Direct rational calculation of (0.4) gives

| `s` | `q_s` |
|---:|---:|
| 2 | `5` |
| 3 | `1023` |
| 4 | `138842996452314994` |
| 5 | `74188849629404855532105452864567274534240` |

Their exact prime factorizations are

```text
s=2: 5,
s=3: 3 * 11 * 31,
s=4: 2 * 7 * 2509513 * 3951904967,
s=5: 2^5 * 3 * 5 * 17 * 97 * 54532081 * 113809009
     * 15102471718309743253.
```

Already at `s=4,5`, the phase order contains large primes unrelated to a
small-prime factorial cutoff.  Consequently the endpoint phase cannot be
handled solely by the previously isolated small-prime Bockstein ledger.
The relevant finite object is the full discriminant/character module induced
by `A^t(AA^t)^(-1)b`, with its complete primary decomposition.

These values are diagnostics, not an asymptotic theorem.  In particular,
they rule out silently assigning the phase-zero sublattice bounded or
polynomial index.  Computations through `s=8` are consistent with
`log q_s` having fourth-power scale, but the sample is too small and
irregular to claim a constant or even a proved order of growth.

## 4. The correct Fourier object

For `t>0`, Poisson summation expresses the shifted Gaussian mass as

```text
sum_(lambda in Lambda) exp(-pi||lambda-delta||_2^2/t^2)
 =t^k/det(Lambda)
  sum_(xi in L) exp(-pi t^2||xi||_2^2)
                 exp(2 pi i alpha_s(xi)).             (4.1)
```

The left side is real and positive; conjugate dual vectors combine into
cosines on the right.  A global smoothing argument discards the phases and
therefore pays for the exponentially short vectors proved by the IJCS
no-go.  A phase-specific argument must retain the factors
`exp(2 pi i alpha_s(xi))` and prove a quantitative lower bound strong enough
to put Gaussian mass near the endpoint phase.

The minimal new data are therefore not another determinant:

1. the number and norms of short vectors in every residue class of
   `alpha_s:L->(1/q_s)Z/Z`;
2. cancellation or reinforcement of their phase-weighted theta sum;
3. a tail estimate converting that mass into an infinity-norm closest
   vector bound.

## 5. Why phase blindness is genuinely insufficient

In one dimension let `Lambda=M Z`, so `Lambda^*=M^(-1)Z` has arbitrarily
short nonzero vectors as `M` grows.  For phase `delta=0`, the affine distance
to `Lambda` is zero.  For `delta=M/2`, it is `M/2`.  The lattice, its total
determinant, and every phase-blind dual minimum are identical in the two
cases; only the character values differ.

This elementary example is why the proven global-covering no-go does not
settle the endpoint problem in either direction.

## 6. Next rigorous target

The next useful calculation is to construct short vectors from the two-minor
argument with enough arithmetic control to evaluate (0.3), or to bound the
phase-filtered theta sum directly.  A merely existential Minkowski vector
cannot decide whether the bad direction is visible to the endpoint phase.

No endpoint height theorem, and therefore no Schanuel proof, follows from
the present reduction.
