# Cutoff-free primorial and the corrected dyadic excess theorem

Date: 2026-11-28

## 0. Verdict

For the raw jet rows

```text
F_h[i,j]=(h)_i j^(h-i),
ell_(k,a)[i,j]=(a)_i j^(a-i+k),                   (0.1)
```

the previously imposed restriction `p>max(m,B)` is unnecessary.  For every
prime `p` satisfying

```text
kp+a<T,                                            (0.2)
```

one has, on every coefficient column `(i,j)`,

```text
F_(kp+a)=ell_(k,a) mod p.                          (0.3)
```

Consequently the cutoff-free squarefree primorial

```text
Pi*_(k,a)=product_(p prime, kp+a<T) p              (0.4)
```

divides both the individual image gcd on the base kernel and every later
successive image gcd.  This absorbs the stable low-prime factor seen in the
exact Smith computations.

Replacing the old cutoff primorial by (0.4) changes a dyadic block baseline
by at most `O(q_b M)`, where `M=max(m,B)`.  At the active scale

```text
q_b=Theta(T/log T),
M log T/T=o(1),                                    (0.5)
```

so `q_b M=o(q_b^2)`.  Globally the change is `O(MT)=o(T^2/log T)`.
Thus the cutoff was not the missing logarithm.

The corrected excess theorem

```text
log(G_b/Pi*_b)+log(N_b/V_b)=O(q_b^2)              (0.6)
```

remains **open**.  The first term still contains possible higher prime
powers and extra successive-kernel Smith factors.  The second is the true
normalized Schur angle loss.  Neither is bounded here by extrapolating the
finite certificates.

```text
CUTOFF_FREE_PRIME_CONGRUENCE:                     PROVED
FULL_SQUAREFREE_PRIMORIAL_DIVISOR:                PROVED
LOW_PRIME_BASELINE_BLOCK_CHARGE:                  o(q_b^2)
LOW_PRIME_BASELINE_GLOBAL_CHARGE:                 o(T^2/log_T)
HIGHER_PRIME_POWER_SUCCESSIVE_SMITH_EXCESS:       OPEN
NORMALIZED_SCHUR_ANGLE_EXCESS:                    OPEN
CORRECTED_EXCESS_BLOCK_O_q2:                      OPEN
GLOBAL_T2_OVER_LOGT_TERMINAL:                     OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Proof of the cutoff-free congruence

Fix a prime `p`, a column `(i,j)` with integer node `0<=j<=B`, and put
`h=kp+a`.  The falling factorial `(X)_i` is a polynomial in `Z[X]`, hence

```text
(kp+a)_i=(a)_i mod p.                              (1.1)
```

If `i<=a`, Fermat gives

```text
j^(kp+a-i)=(j^p)^k j^(a-i)
             =j^(k+a-i) mod p.                    (1.2)
```

Multiplying (1.1) and (1.2) proves (0.3) in these columns.  If `i>a`, then
`(a)_i=0`.  Equation (1.1) says `(kp+a)_i` is divisible by `p`; if
`i>kp+a` it is zero outright.  Thus both sides of (0.3) are again zero
modulo `p`.  No inequality involving `p,m`, or `B` was used.

If `c` lies in

```text
L=intersection_(0<=h<T) ker_Z F_h,                (1.3)
```

then (0.2) and (0.3) imply `ell_(k,a)(c)=0 mod p`.  Distinct primes multiply,
which proves

```text
Pi*_(k,a) divides gcd ell_(k,a)(L).                (1.4)
```

Every successive kernel is a subgroup of `L`.  Restricting an integer
functional to a subgroup can only replace its image by a subgroup.
Therefore its successive image gcd is a multiple of (1.4), proving the
same-object version needed in (0.6).

## 2. Block and global budget

Let `Pi_(k,a)` be the old product restricted to `p>M`.  Chebyshev's bound
gives uniformly

```text
0<=log(Pi*_(k,a)/Pi_(k,a))<=theta(M)=O(M).         (2.1)
```

Every nonempty dyadic frontier block contains

```text
q_b=Theta(T/log T)                                 (2.2)
```

rows.  Hence its added baseline is at most `O(q_bM)`.  Since the active
parameters satisfy

```text
T/M=N^(3/20+o(1)),                                 (2.3)
```

we have `M=o(T/log T)=o(q_b)`, and therefore

```text
q_bM=o(q_b^2).                                     (2.4)
```

There are `Q=Theta(T)` rows in the full staircase, so the global difference
is `O(QM)=O(TM)`.  Dividing by `T^2/log T` gives `O(M log T/T)=o(1)`.

Thus either primorial convention has the same terminal scale.  Convention
(0.4) is cleaner for the corrected excess problem because it removes a
known deterministic component from `G_b/Pi_b`.

## 3. What exact Smith data says, and what it does not say

For individual rows at `a=0`, exact determinantal-divisor computations give

```text
(m,B,T,k)=(4,5,9,1):   g=210, Pi*=210, g/Pi*=1,
(m,B,T,k)=(4,5,9,2):   g=12,  Pi*=6,   g/Pi*=2,
(m,B,T,k)=(6,7,15,2):  g=420, Pi*=210, g/Pi*=2,
(m,B,T,k)=(6,7,15,3):  g=18,  Pi*=6,   g/Pi*=3.   (3.1)
```

The first line explains the low-prime factor formerly labelled extra for
`k=1`.  The later lines also show why the squarefree lemma is not a complete
Smith theorem: prime powers remain.

For `(m,B,T)=(6,7,15)`, first impose
`ell_(1,0),ell_(1,1),ell_(1,2)`.  The subsequent successive gcds of
`ell_(2,0)` and `ell_(3,0)` are respectively

```text
840 and 36,                                         (3.2)
```

twice their individual gcds in (3.1).  This is a fixed exact instance of
successive-kernel amplification.

The desired first term in (0.6) concerns the determinant divisor after all
earlier rows in the block have been imposed.  A successive gcd can exceed
the individual gcd because its domain has shrunk.  Data (3.1) neither bounds
that amplification nor supplies an asymptotic counterexample.

## 4. Exact form of the remaining statement

Put

```text
Pi*_b=product_((k,a) in S_b) Pi*_(k,a),
N_b=product_((k,a) in S_b) ||ell_(k,a)||_2.        (4.1)
```

On the certified short frontier every `log(Pi*/||ell||)` is positive after
fixing the safety constants.  Therefore the exact baseline is

```text
W*_b=log(Pi*_b/N_b),                               (4.2)
```

and there is an identity, not merely an analogy,

```text
log(G_b/V_b)-W*_b
 =log(G_b/Pi*_b)+log(N_b/V_b).                     (4.3)
```

Both terms on the right are nonnegative: `Pi*_b` divides `G_b`, and
Hadamard gives `V_b<=N_b`.  Consequently (0.6) is equivalent to bounding
the corrected combined excess by `O(q_b^2)`; no cancellation between the
Smith and angle terms is available.

The remaining proof must therefore control:

```text
sum_p (v_p(G_b)-v_p(Pi*_b)) log p =O(q_b^2),       (4.4)
log(N_b/V_b)=O(q_b^2).                             (4.5)
```

Finite differences and falling-factorial row bases remain relevant to
(4.4), but their unimodularity alone proves no quantitative bound.
Discrete Sobolev orthogonalization is required for (4.5); a continuous
moment analogy is insufficient in the active high-degree regime.

## 5. First p-adic lift as a twisted-staircase rank problem

For a prime `p>M`, work on the integral coefficient module and put

```text
D=partial_Z+E.
```

Here `partial_Z^p=0`, while `E^p-E` is entrywise divisible by `p` because
the eigenvalues of `E` are the integer nodes `0,...,B`.  All intermediate
binomial coefficients in `(partial_Z+E)^p` are divisible by `p`.  Hence

```text
H_p=(D^p-E)/p                                      (5.1)
```

is an integral endomorphism.  Since `D,E,H_p` commute,

```text
D^(a+kp)-D^aE^k
 =p D^a H_p sum_(r=0)^(k-1) D^(p(k-1-r))E^r.      (5.2)
```

Reducing the divided defect modulo `p` gives the exact first-lift symbol

```text
(D^(a+kp)-D^aE^k)/p
 =k D^aE^(k-1)H_p mod p.                          (5.3)
```

Thus, for `p>M`, extra `p`-adic valuation beyond the certified squarefree
factor is controlled by the rank of an `H_p`-twisted staircase modulo `p`,
after quotienting by the base Krylov rows and respecting earlier block
rows.  A uniform transversality theorem for (5.3) would exclude or bound
high-prime `p^2` amplification.  Such a theorem is not proved here, but
(5.3) is a concrete finite-field target rather than a continuous analogy.

Small primes `p<=M` require separate confluent treatment because
`partial_Z^p` need not vanish and the nodes need not be distinct modulo
`p`.

## 6. Reproduction

Run

```powershell
python computations/check_t4_cutoff_free_primorial_corrected_excess.py
```

The checker verifies (0.3) including primes below both `m` and `B`, verifies
the block/global exponent budget, reproduces the exact Smith data in (3.1),
and checks the integral lift identities (5.1)--(5.3) on fixed small modules.
These checks certify the new lemmas and bookkeeping, not the open estimates
(4.4)--(4.5).
