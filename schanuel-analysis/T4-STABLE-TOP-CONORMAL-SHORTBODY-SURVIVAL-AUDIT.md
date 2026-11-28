# T4 stable top-conormal short-body survival audit

Date: 2026-11-27

## 0. Verdict

At the fixed level `c=3`, let `a=(a_0,...,a_A)` be the primitive
truncated-log conormal from
`T4-STABLE-RETURN-SMITH-SPECTRUM-AUDIT.md`, and let `m` be its certified
order.  For the saturated origin lattice `Lambda`, put

```text
r(P)=a dot R_3(P),       r(P) in m Z,
tau(P)=r(P)/m in Z.                                      (0.1)
```

There are three different survival assertions.

```text
target conormal nonzero:       tau(P)!=0,
primitive source read nonzero: g(P)!=0,
finite source reduction:       g(P)!=0 mod M,            (0.2)
```

where `g=tau/content(tau(Lambda))` is primitive.  The first two are
equivalent over characteristic zero, but the third is strictly stronger
than exact nonzero for the selected modulus.  Conversely, the target
cokernel character `a/m` pulls back to the integer `tau`, hence is trivial
in `Q/Z` on `Lambda`; a finite source character must separately be declared
as `g/M+Lambda*`.

Neither survival statement follows from the actual Waldschmidt/Roy short
body theorem.  There is an explicit large family of genuine Roy-short
vectors in the exact kernel:

```text
P(Z,W)=(W-3)Q(Z,W).                                    (0.3)
```

Then `R_3(P)=0`, so all reads in (0.2) vanish.  Applying the same
Waldschmidt affine-box construction to `Q` with W-degree `B-1` supplies an
asymptotically full family of such vectors.  Multiplication by `W-3`
changes coefficient height by only a fixed factor, and on the controlled
disk changes logarithmic analytic size by at most `R+O(1)=o(N^u)`.

At the active tuple, the factor family has coefficient rank

```text
(A+1)B=N^(9/5+o(1))
```

and short-space dimension at least

```text
(A+1)B-O(N^(17/10+o(1))).                              (0.4)
```

Thus the entire presently guaranteed short rank can lie in the return-zero
ideal.  Since its codimension `A+1=N^(6/5+o(1))` is smaller than the
uncontrolled Waldschmidt codimension `N^(17/10+o(1))`, dimension theory
cannot force escape from it.

Even after excluding `R_3(P)=0`, exact finite examples contain nonzero
returns in the kernel of the truncated-log conormal.  Hence return survival
and conormal survival are also distinct.

Quotient-aware counting and Poisson summation do not repair the gap at one
level.  The fixed quotient has

```text
log m=T log 2-o(T)=N^(u+o(1)),
```

whereas the analytic partition has `log B_box=N^(2u+o(1))`.  The scalar
exact read has rank one against an uncontrolled short-space codimension of
power `17/10`.  On the dual side, the aligned family (0.3) has character
phase one identically, so no anisotropic separation or Fourier cancellation
is available from the current data.

```text
TARGET_COKERNEL_CHARACTER_PULLBACK_TO_ORIGIN_LATTICE: TRIVIAL
TARGET_INTEGER_READ_AND_FINITE_SOURCE_REDUCTION:      DISTINCT
NONZERO_RETURN_IMPLIES_CONORMAL_NONZERO:              FALSE
W_MINUS_3_SHORT_FAMILY_TARGET_READ:                   ZERO
W_MINUS_3_SHORT_FAMILY_FINITE_SOURCE_CHARACTER:       ZERO
W_MINUS_3_SHORT_FAMILY_RANK_EXPONENT:                 9/5
KNOWN_SHORT_EXCEPTIONAL_CODIMENSION_EXPONENT:         17/10
FIXED_LEVEL_QUOTIENT_COUNT_BEATS_ANALYTIC_CELLS:       FALSE
FIXED_LEVEL_POISSON_TRANSVERSALITY:                    NOT_SUPPLIED
STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:                OPEN
SCHANUEL_PROVED:                                       FALSE
```

## 1. Correctly typed reads

Choose a saturated basis `K_0:Z^r -> Lambda` and write

```text
M_3=R_3 K_0.
```

The conormal theorem gives

```text
a M_3=m tau,       tau in Z^(1xr).                     (1.1)
```

Let

```text
c_tau=gcd(entries(tau)),       g=tau/c_tau.             (1.2)
```

Then `g` is a primitive integer source functional.  The target character

```text
a/m mod Z^(A+1)
```

annihilates the return lattice by construction, because its pullback is
`tau in Hom(Lambda,Z)`.  It cannot itself detect source escape.

There are two legitimate subsequent consumers:

1. use the nonzero integer `tau(P)=c_tau g(P)` in a product formula;
2. choose a new modulus `M` and use the source character
   `g(P) mod M`, represented by `g/M+Lambda*`.

They are not equivalent.  For any `P` with `g(P)=M`, the integer read is
nonzero but the finite source character vanishes.  If the finite source
character is nonzero, then the integer read is necessarily nonzero.

The distinction matters for `StableTopConormalCompression`: its target
divisibility clause supplies (1.1); its survival clause must say whether it
requires `tau(P)!=0` or a named valuation/source residue.  Neither follows
merely from the existence of `a` and `m`.

## 2. Exact algebraic kernels already separate the notions

At `(A,B,T,c)=(2,3,8,3)`, exact saturated-kernel computation gives

```text
a=(315,3996,-17920),       m=16.                       (2.1)
```

The values of `a R_3` on a saturated basis have content `64`, so the
primitive source read is obtained after dividing by `64`, not merely by
the certified modulus `16`.

The source rank is four.  Exact linear algebra produces both:

- a source vector with `R_3(P)!=0` and `a R_3(P)=0`;
- a source vector with `a R_3(P)!=0`.

Therefore the conormal is a genuine nonzero functional, but it is not
injective on nonzero returns.  Full rational rank of `R_3(Lambda)` does not
repair a scalar contraction.

The primitive read also separates exact and modular survival.  If `e` is a
source vector with `g(e)!=0`, then `M e` has nonzero exact read but zero
read modulo `M`.  Thus a product-formula integer and a finite quotient class
must never be substituted for one another.

## 3. A genuine Roy-short family in the exact kernel

Let `Q` have bidegree at most `(A,B-1)` and put (0.3).  The coefficient map
`Q |->P` is integral and injective, with

```text
H(P)<=4H(Q).                                           (3.1)
```

On the exponential curve,

```text
F_P(z)=(exp(z)-3)F_Q(z).                               (3.2)
```

For `|z|<=R`,

```text
log|exp(z)-3|<=R+O(1).                                 (3.3)
```

The active radius has exponent `s1=33/50`, while `u=27/20`; hence

```text
R=N^(33/50+o(1))=o(N^u).                              (3.4)
```

Run Waldschmidt's affine-box construction for `Q` with the usual slightly
stronger target `U+O(R)`.  Equations (3.1)--(3.4) then place `P` in the same
coefficient and Roy-small body after the standard margin adjustment.  The
integer origin jets vanish through the usual
`T=N^(u-o(1))` range by the same Cauchy/integrality argument used for the
unrestricted construction.

The source rank for `Q` is

```text
L_Q=(A+1)B=N^(t0+t1+o(1))=N^(9/5+o(1)).               (3.5)
```

The multivector box lemma therefore gives

```text
dim S_Q>=L_Q-O(U^2/Delta)
       =N^(9/5+o(1))-O(N^(17/10+o(1))).                (3.6)
```

Multiplication by `W-3` preserves independence.  Every resulting vector
satisfies

```text
R_3(P)=0,       tau(P)=g(P)=0.                         (3.7)
```

This is stronger than an abstract thin-axis countermodel: it uses the same
exponential curve, disk norm, coefficient height and origin-integrality
mechanism as the actual auxiliary construction.

It does not prove that **all** Roy-short vectors have zero read.  It proves
that the current existence and rank theorem can select an entire large
family with zero read, so it cannot certify the desired existential
survival without an additional transverse selection argument.

## 4. Why dimension and fixed-level counting stop

Let `S_short` be a short span supplied by the affine-box theorem.  Its only
uniform positional information is

```text
codim S_short<=C_N=N^(17/10+o(1)).                     (4.1)
```

The kernel of one exact conormal has codimension one, and the ideal
`(W-3)` has codimension `A+1=N^(6/5+o(1))`.  Both fit entirely inside the
uncontrolled complement allowed by (4.1).  In particular,

```text
1 < N^(6/5) < N^(17/10).                               (4.2)
```

For finite source reduction, partitioning the original coefficient cube by
the quotient as well as by analytic cells can force a mixed cell only if
the quotient supplies at least the analytic-cell entropy.  At one fixed
level the optimistic orders are

```text
log M_source<=N^(u+o(1)),
log B_box=N^(2u+o(1)).                                 (4.3)
```

Thus the quotient is exponentially too small on the logarithmic scale.
This is the fixed-level version of the multilevel quotient-pigeonhole
barrier; there is no `3/100` near miss here.

For exact nonzero rather than modular survival, the largest occupied
analytic cell is only known to have affine codimension at most `C_N`.
A single functional cannot prevent that whole cell from lying in its
kernel.  Counting distinct scalar values assumes precisely the missing
distribution of the read within that cell.

## 5. Poisson and polar restatement

For a declared source modulus `M`, the relevant shifted-dual class is

```text
g/M+Lambda*.                                           (5.1)
```

The return-zero family (3.7) has phase

```text
exp(2 pi i g(P)/M)=1                                   (5.2)
```

at every one of its short points.  Hence neither random phases nor a large
finite order can be inferred from the body.

The polar perspective says the same thing.  If the body is thin in the
conormal direction, `g/M` is a short polar character and certifies
confinement.  Standard transference can expose that character but cannot
turn it into a primal point with nonzero phase.  A Gaussian or
autocorrelation Poisson kernel has nonnegative shifted theta terms, so no
automatic signed cancellation removes the aligned coset mass.

The truncated-log coefficient-height problem and survival are independent:
even a future `o(T)` representative would not by itself show that the
actual short body leaves its kernel.

## 6. Exact remaining theorem

The minimal positive interface is

```text
StableTopConormalShortBodySurvival(N):
  construct one actual Waldschmidt/Roy-short P_N such that
  tau_N(P_N)!=0.                                       (6.1)
```

If the final product formula needs exact first-level valuation rather than
mere nonzero, it must ask separately for

```text
PrimitiveSourceResidueSurvival(N):
  g_N(P_N)!=0 mod M_N                                  (6.2)
```

for a named modulus and with its finite ownership charged once.  A viable
proof of (6.1) or (6.2) must add one of:

1. a quotient-aware affine-box discrepancy theorem on the actual occupied
   cells;
2. an actual-body Fourier transversality estimate for (5.1);
3. a structural theorem excluding concentration in `(W-3)` and in the
   larger hyperplane `ker tau`;
4. a joint construction imposing a nonzero affine target while retaining
   Roy smallness and subcritical height.

No current theorem supplies any of these.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_stable_top_conormal_shortbody_survival.py
```

The checker verifies the target/source normalization, the exact-versus-
modular distinction, nonzero-return conormal kernels, the `(W-3)` origin-
kernel family, and all active exponent inequalities.

