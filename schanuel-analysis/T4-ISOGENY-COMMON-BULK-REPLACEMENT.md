# Isogeny common-bulk replacement theorem

Date: 2026-11-26

## 1. Purpose and claim boundary

Integral common-bulk cancellation requires unit pivots.  When a rational
comparison has only nonunit integral pivots, the correct replacement is to
cancel it over `Q` and retain its mapping cone as an integral torsion
correction.  This note states the extra hypotheses needed for that correction
to cost one cyclic factor rather than its full (possibly rank-growing) order.

There are three logically separate assertions:

```text
rational cancellation;
integral exponent control;
once-paid passage to one cyclic consumer.
```

None follows from either of the other two alone.

## 2. Denominator clearance is not exponent control

Let `J:C_Q -> D_Q` be a chain equivalence between bounded complexes obtained
from finite free integral complexes, and suppose `F=nJ` is integral.  These
facts imply only that `Cone(F)` is rationally acyclic, hence has finite
homology.  They do not imply

```text
n H_*(Cone(F))=0.                                      (2.1)
```

Already in degree zero, take `C=D=Z`, `J=[m]`, and the valid clearance
`n=1`.  Then `J_Q` is an isomorphism but

```text
H_0(Cone(J)) = Z/mZ.
```

Thus a denominator of a forward comparison does not control the integral
index of that comparison.  A controlled inverse is indispensable.

## 3. Integral exponent theorem

For an integral chain map `F:C->D`, write

```text
K = Cone(F).
```

### Theorem 3.1 (isogeny common-bulk replacement)

Assume that `C,D` are bounded finite free `Z`-complexes and that an integral
degree `+1` map `s:K->K[1]` satisfies

```text
d_K s + s d_K = N id_K                              (3.1)
```

for one positive integer `N`.  Then:

1. `K_Q` is contractible, so `F_Q` is a chain equivalence and rational
   common-bulk cancellation is legitimate;
2. every `H_i(K)` is finite and is annihilated by `N`;
3. retaining `K` over `Z` records exactly the failure of integral based
   cancellation without changing the rational surviving complex.

Proof.  After tensoring (3.1) with `Q`, `s/N` contracts `K_Q`.  On integral
homology the left side of (3.1) induces zero, while the right side induces
multiplication by `N`; hence `N H_i(K)=0`.  A finitely generated abelian group
which becomes zero over `Q` is finite.  QED.

Condition (3.1) is the preferred machine-checkable supplier.  A simple
sufficient condition is an integral chain map `G:D->C` with strict identities

```text
G F = N id_C,              F G = N id_D.             (3.2)
```

Indeed, in the convention `K_i=D_i direct-sum C_(i-1)`, the map
`s(y,x)=(0,Gy)` satisfies (3.1).  Homotopy versions of (3.2) may also be used,
but their homotopies must be assembled into an explicit (3.1); merely knowing
that the induced rational homology maps are inverse is insufficient.

## 4. Exponent does not bound determinant order

Take degree-zero complexes `C=D=Z^r` and `F=N id`.  With `G=id`, (3.2) holds,
but

```text
H_0(Cone(F)) = (Z/NZ)^r,
exponent = N,
order = N^r.                                          (4.1)
```

Consequently an exponent-type denominator or coefficient-height ledger pays
at most `log N`, while a determinant, covolume, or full torsion-order ledger
pays `r log N`.  Calling (4.1) "rank-independent" without naming the ledger is
incorrect.

## 5. Exact once-paid cyclic-consumer condition

Let all torsion corrections which are supposed to share a finite charge be
combined first:

```text
T = direct-sum_(a in A) direct-sum_i H_i(K_a).
```

Assume one integer `N` annihilates `T`.  A
`CyclicConsumerCertificate(T,N)` consists of:

1. one cyclic group `A` and one homomorphism
   `rho:T->A`, used by the final finite-place consumer;
2. an exact identification of the consumer's finite divisor with
   `|im(rho)|` (or its local valuations), rather than with `|T|` or a product
   of per-block images;
3. a proof that `ker(rho)` is invisible to that consumer.  If a determinant
   line is used, this must be a compatible signed exact-complex cancellation
   or a determinant trivialization of the kernel contribution; factorization
   of a set map alone is not enough.

### Theorem 5.1 (once-paid cyclic image)

Under these conditions,

```text
im(rho) is cyclic,       |im(rho)| divides N,          (5.1)
finite charge <= log N.
```

Proof.  The image is a subgroup of a cyclic group, hence cyclic.  It is also a
quotient of `T`, so its exponent divides `N`.  The order of a finite cyclic
group equals its exponent, proving (5.1).  Items 2--3 identify this group,
rather than the full torsion correction, with the actual charge.  QED.

For a tower, "the same consumer" means a single map from the direct sum of all
corrections to one cyclic target.  Separate maps to a product of cyclic groups
can cost one factor per stage.  If the annihilators are `N_a`, the corresponding
single bound is `lcm_a(N_a)`, provided the combined image is still cyclic.

### 5.2 Minimality in the finite-order consumer model

Suppose, by definition of the downstream product-formula ledger, its finite
correction is `log |Q|` for a finite group `Q` functorially read from `T`.
Then the minimal semantic interface for a *cyclic once-paid `N` charge* is
exactly

```text
T ->> Q,       Q cyclic,       |Q| divides N.          (5.2)
```

The nullhomotopy (3.1) is not part of this minimal semantic statement; it is a
strong, explicit chain-level certificate that the source `T` is `N`-torsion.
Conversely, (5.2) cannot be inferred from exponent control without identifying
the actual consumer quotient.  Nor may an independently chosen cyclic quotient
replace `Q`: the quotient in (5.2) must be the group whose order the final
finite-place formula really uses.

The hypotheses in items 2--3 are necessary in substance.  In (4.1), projection
onto the first coordinate gives a surjection to `Z/NZ`, but its kernel has
order `N^(r-1)`.  If the determinant ledger reads all of `T`, the charge remains
`r log N`; the existence of a cyclic quotient does not erase the kernel.

## 6. Replacement interface for a surviving endpoint

An integral endpoint may therefore retain `K` while the rational endpoint
uses the cancelled complex, provided the following typed fields are emitted:

```text
ICBR-1  integral bounded free complexes C,D and chain map F;
ICBR-2  an explicit N-nullhomotopy (3.1) of Cone(F);
ICBR-3  the rational cancellation and maps to/from the surviving endpoint;
ICBR-4  one augmentation/evaluation map on the retained integral object;
ICBR-5  one cyclic consumer rho for all retained torsion corrections;
ICBR-6  exact consumer factorization and kernel invisibility/trivialization;
ICBR-7  metric comparison on the same rational cancellation maps.
```

`ICBR-2` controls exponent, `ICBR-5--6` control finite charge, and `ICBR-7`
controls the archimedean cost.  No one field can substitute for another.

## 7. Status of the current B/R comparison

`T4-COMBINED-BR-CHAIN-COMPARISON.md` emits integral square-zero cones for
`6J` and proves that the minimal forward comparison denominator exponent is
three.  It does not presently emit:

```text
an integral s with d s+s d=3 id (or 6 id) on those cones;
the homology and Smith groups of the full cones;
one combined map from those groups to the actual cyclic constant consumer;
a proof that the kernel is absent from the finite determinant ledger.
```

Therefore the existing result supplies a candidate for `ICBR-1`, but
`ICBR-2` and `ICBR-5--6` remain open.  In particular, the number three cannot
yet be entered as an once-paid finite determinant charge for the actual
post-common-bulk endpoint.  No post-cancellation `P,C,R`, CommonRoy
certificate, CRC-1, Gate I, or Schanuel conclusion is claimed here.

### 7.1 Subsequent exact cone audit

`T4-ISOGENY-CONE-TORSION-AUDIT.md` has since tested the emitted full cones at
`q=1,2`.  The result is stronger than merely failing to find (3.1): for both
clearances `3` and `6`, the cones have free `H_1,H_2`, so their rational
complexes are not contractible.  Their finite parts also contain 3-primary
`H_0` and independent 2-primary `H_1`, with total torsion exponent `24` in
the tested windows.  Evaluation sees only a cyclic `Z/3` quotient and has a
large kernel.

Consequently the current full cones do not satisfy the rational-cancellation
premise of Theorem 3.1 and cannot instantiate `ICBR-2` or `ICBR-5--6`.  A new
supplier would first have to split off the free homology and then prove that
the residual evaluation kernel is invisible in the determinant line.  The
finite `q=1,2` computation is not an all-window theorem.

## 8. Verification

Run

```text
python computations/t4_isogeny_common_bulk_replacement.py
```

The checker verifies the strict two-sided-inverse contraction, the rank-growing
order counterexample, a genuine single cyclic image, the nontrivial invisible
kernel obligation, and the failure of denominator-only exponent control.
