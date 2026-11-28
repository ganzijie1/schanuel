# T4 multilevel top-Smith Fourier-cancellation barrier audit

Date: 2026-11-27

## 0. Verdict

For a geometric level `c=3^n`, let

```text
Lambda=ker_Z O_(A,B,T),
L_c=R_c(Lambda) subset P_0=Z[Z]_(<=A),
D_c=largest Smith invariant of L_c subset P_0,
ell_c in Hom(P_0,Z),
g_c=(ell_c R_c)/D_c in Hom(Lambda,Z),                (0.1)
```

where `ell_c` is primitive and

```text
gcd ell_c(L_c)=D_c.
```

There is a necessary type correction.  The target-cokernel character

```text
ell_c/D_c mod P_0* in Hom(P_0/L_c,Q/Z)               (0.2)
```

pulls back to the **integer** functional `g_c` on `Lambda`, hence is the
zero character there.  A nontrivial finite source character must instead be
declared as

```text
chi_(c,m):Lambda -> Z/mZ,       P |-> g_c(P) mod m,  (0.3)
```

represented in the shifted source dual by `g_c/m+Lambda*`.  Choosing
`m=D_c` is possible because `g_c` is primitive, but it is a second source
reduction after the target Smith normalization.  The target character (0.2)
may not itself be called `TopSmithShortBodyEscape`.

After this correction, exact seven-level computation at
`(A,B,T)=(3,6,6)` gives primitive rows `g_(3^n)`, `1<=n<=7`, of rational
rank seven.  They have full rank modulo every tested prime `p>=5`, but the
canonical HNF-extracted rows are not Fourier-orthogonal: the squared cosine
between levels `27` and `81` exceeds `0.99`.  Independence gives quotient
rank; it gives neither anisotropic separation nor theta cancellation.

For the two natural Poisson kernels there is an exact sign obstruction.

1. A centered Gaussian has strictly positive Fourier transform.
2. If `h>=0` is supported in `K/2` and
   `f=h*tilde(h)`, then `f>=0`, `supp f subset K`, and
   `fhat=|hhat|^2>=0`.

Hence every shifted-dual coset contributes nonnegative theta mass.  Adding
levels enlarges the joint dual lattice and adds raw nonnegative terms; there
is no cross-level signed block cancellation to exploit.  Correlated rows can
instead create closer linear combinations of characters and worsen shifted
dual separation.

An exact countermodel uses the actual seven normalized top rows.  In source
coordinates `z in Z^22`, put

```text
K_H={z: |z_i|<=H and |g_(3^n)z|<1 for 1<=n<=7},
Gamma=intersection_n ker(g_(3^n) mod m_n).             (0.4)
```

Every lattice point of `K_H` satisfies all seven reads **exactly** equal to
zero, so `K_H intersect Z^22 subset Gamma`, although the rows are independent
and their common exact kernel has rank `15`.  Thus the body contains
arbitrarily many lattice points as `H` grows and every character phase on
them is perfectly coherent.  The literal confluent-exponential top rows,
their independence, and any product of their moduli do not by themselves
force Fourier mixing.

The `3/100` exponent deficit therefore remains.  With positive-definite
kernels it cannot be repaired by cancellation at all.  A signed-Fourier
route would need a new actual-body theorem giving cancellation on the joint
shifted cosets while retaining `f>=0` and `supp f subset K_N`; the top rows
alone cannot provide it.

```text
TARGET_TOP_CHARACTER_PULLBACK_TO_Lambda:                  TRIVIAL
SOURCE_ESCAPE_CHARACTER_REQUIRES_g_c_MOD_m:               TRUE
SEVEN_NORMALIZED_TOP_ROWS_Q_RANK:                         7
CANONICAL_LEVEL_27_81_SQUARED_COSINE:                     >99/100
GAUSSIAN_SHIFTED_THETA_TERMS_HAVE_CROSSLEVEL_CANCELLATION: FALSE
AUTOCORRELATION_BUMP_FOURIER_TRANSFORM:                   NONNEGATIVE
EXPLICIT_TOPROW_ALIGNED_BODY_HAS_ESCAPE:                  FALSE
EXPLICIT_TOPROW_ALIGNED_EXACT_KERNEL_RANK:                15
ROW_INDEPENDENCE_IMPLIES_FOURIER_TRANSVERSALITY:          FALSE
QUOTIENT_PIGEONHOLE_DEFICIT_EXPONENT:                     3/100
SIGNED_ACTUAL_BODY_SMITH_FOURIER_CANCELLATION:            OPEN
SCHANUEL_PROVED:                                           FALSE
```

## 1. Target Smith character versus source escape character

Choose a saturated integer basis `K_0:Z^r -> Lambda`.  The specialization
matrix in this basis is

```text
M_c=R_c K_0:P source Z^r -> P_0.                       (1.1)
```

By definition of the selected largest Smith row,

```text
ell_c M_c=D_c g_c,       g_c in Z^(1xr),
gcd(entries(g_c))=1.                                    (1.2)
```

The target character (0.2) evaluated on `M_c z` is

```text
(ell_c/D_c)(M_c z)=g_c z in Z.                         (1.3)
```

It is therefore zero in `Q/Z` for every source vector.  This is not a
smallness issue; it is the defining annihilator property of the target
cokernel character.

To form a finite-index kernel in `Lambda`, one may reduce the primitive
integer functional `g_c` modulo a separately specified `m`.  Its kernel has
index `m`, and the nonzero source characters are represented by

```text
a g_c/m+Lambda*,       1<=a<m.                         (1.4)
```

If `m=D_c`, a nonzero value of `chi_(c,D_c)` proves that
`ell_c R_c(P)` is divisible by `D_c` but not by `D_c^2`.  This is a valid
valuation-one target, but it must be stated that way.  The first `D_c` in
(1.2) has already normalized the target image; the second appearance as a
source modulus is not the pullback of (0.2).

For several levels, the joint source quotient is

```text
Z^r / intersection_n ker(g_n mod m_n),                (1.5)
```

and its dual is generated by the shifted classes `g_n/m_n+Z^r`.  This is
the correctly typed lattice for `SmithFourierTransversality`.

## 2. Exact multilevel rows

At `(A,B,T)=(3,6,6)`, the origin lattice has rank

```text
r=(A+1)(B+1)-T=22.                                    (2.1)
```

For `c=3,9,27,81,243,729,2187`, exact HNF/Smith extraction gives seven
rows satisfying (1.2).  Every `g_c` is primitive, and

```text
rank_Q [g_3;g_9;...;g_2187]=7.                        (2.2)
```

Their ranks modulo the small primes in the checker are

```text
p=2,3: rank 4,
p=5,7,11,13,17,19,23,29,31: rank 7.                  (2.3)
```

Thus good-prime joint characters really can have the expected seven
independent finite directions.  The obstruction below is not a hidden rank
drop.

However, the canonical HNF representatives are strongly correlated.  If
`u=g_27` and `v=g_81`, exact integer arithmetic gives

```text
(u dot v)^2/(||u||^2 ||v||^2)>99/100.                 (2.4)
```

This numerical angle is a diagnostic, not a basis-invariant theorem: a
Smith generator can be changed by allowed integral representatives.  Its
safe conclusion is only that the canonical confluent/HNF extraction does
not itself emit an orthogonal or tight Fourier packet.  The invariant facts
are (2.2), (2.3), and the shifted-coset lattice (1.5).

## 3. Positive-definite Poisson kernels have no block cancellation

Let `Gamma subset Lambda` be the joint source kernel and let
`H=Gamma*/Lambda*`.  For a Gaussian adapted by a real operator `D`, every
shifted theta term is

```text
Theta_(alpha+Lambda*)(D)
 =sum_(y in alpha+Lambda*) exp(-pi||Dy||^2)>0.          (3.1)
```

Consequently

```text
sum_(0!=alpha in H) Theta_(alpha+Lambda*)(D)           (3.2)
```

contains no signed cross-level cancellation.  Passing to a smaller joint
kernel enlarges `Gamma*`, so it appends raw nonnegative terms.  The
normalizing quotient order also changes, and must still be kept in the full
Poisson identity; row correlation supplies no favorable sign.

The same obstruction holds for compact support.  Choose any nonnegative
smooth `h` supported in `K/2` and set

```text
tilde(h)(x)=h(-x),       f=h*tilde(h).                 (3.3)
```

Convexity and symmetry give `supp f subset K`, while

```text
fhat(xi)=hhat(xi) conjugate(hhat(xi))=|hhat(xi)|^2>=0. (3.4)
```

Thus the most natural compactly supported positive test function also has
no signed block cancellation.  This is stronger than taking absolute values
prematurely: the signs are literally nonnegative before any estimate.

A nonnegative `f` can have a sign-changing Fourier transform, so (3.4) is
not an impossibility theorem for every bump.  But any successful signed
route must construct such an `f_N` from the actual Waldschmidt body and
prove cancellation on the actual joint cosets.  Gaussian transference,
smoothing parameters, autocorrelation bumps and theta-tail positivity do not
supply that theorem.

## 4. Exact aligned-body countermodel from the real top rows

Let the seven rows in Section 2 act on `Z^22`, choose arbitrary moduli
`m_n>=2`, and define (0.4).  Since each `g_n z` is an integer,

```text
|g_n z|<1  implies  g_n z=0.                          (4.1)
```

Therefore every point of `K_H intersect Z^22` belongs to `Gamma`.  This
remains true even if the moduli are pairwise coprime and the joint quotient
has the full product order.  Indeed, primitivity of every row makes each
single congruence surjective, and distinct-prime congruences combine by the
Chinese remainder theorem.

The exact common kernel of the seven rows has rank

```text
22-7=15.                                               (4.2)
```

It contains a nonzero integral vector `v`.  Hence `K_H` contains every
multiple `kv` with `|k| max_i|v_i|<=H`; the number of confined lattice
points tends to infinity with `H`.  On all of them every joint character
phase equals one.  This is maximal coherence, not random mixing.

The polar of (0.4) contains the vertices `g_n` belonging to its thin strips;
the shifted source character `g_n/m_n` has polar gauge at most `1/m_n`.
Thus the countermodel simultaneously has:

- literal normalized top-Smith rows from geometric levels;
- independent good-prime quotient directions;
- arbitrarily many lattice points;
- extremely short shifted-dual characters;
- no quotient escape.

It does not assert that the actual Waldschmidt body equals `K_H`.  It proves
that the confluent row formula, independence, modulus product and standard
Fourier machinery are insufficient without an actual-body transversality
theorem.

## 5. The `3/100` ledger and the size of the missing cancellation

The optimistic all-real-level quotient order satisfies

```text
log q_joint <=N^(u+2s1+o(1)),                         (5.1)
```

while the Waldschmidt analytic cell count has

```text
log B_box=N^(2u+o(1)).                                (5.2)
```

For

```text
u=27/20,       s1=33/50,
2u-(u+2s1)=u-2s1=3/100.                               (5.3)
```

This is a small **power-exponent** gap, not a missing polynomial factor.
The naive ratio is

```text
B_box/q_joint
 >=exp(N^(2u+o(1))-N^(u+2s1+o(1)))
 =exp(N^(2u+o(1))).                                   (5.4)
```

Thus a Fourier replacement for quotient pigeonholing must yield
stretched-exponential cancellation at the dominant analytic-cell scale.
The seven-row finite example and positivity theorem show that neither row
rank nor positive-definite theta blocks can provide it.

## 6. Correct next interface

The remaining positive target is:

```text
SignedActualBodySmithFourierCancellation(N):
  construct f_N>=0 with supp(f_N) subset K_N such that
  fhat_N has a proved signed cancellation on the joint shifted cosets
  generated by g_(3^n)/m_n,
  after all character collisions, close combinations, boundary tails and
  target-to-source Smith normalizations are charged once, and obtain the
  stretched-exponential saving required by (5.4).             (6.1)
```

Alternatively, `QuotientConormalSubcriticality` can bypass signed
cancellation by proving direct anisotropic separation plus a nonzero pairing
with the actual Roy vector.  Neither theorem follows from the current
multilevel top-Smith data.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_multilevel_topsmith_fourier_cancellation_barrier.py
```

The checker reconstructs all seven normalized source rows, verifies the
target/source character distinction, rational and finite-field ranks, the
canonical correlation, the rank-15 exact common kernel, coherent character
phases, autocorrelation Fourier positivity in a finite model, and the
`3/100` exponent ledger.

