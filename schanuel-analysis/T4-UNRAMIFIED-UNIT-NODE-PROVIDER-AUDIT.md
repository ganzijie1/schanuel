# T4 unramified unit-node provider: local theorem and global cost audit

Date: 2026-11-27

## 1. Verdict

The unramified-node idea removes the precise local defect that made the
integer-node Vandermonde unusable.  Let `R/O_(Q_3)` be the unramified DVR of
residue degree `f`, and let `tau_0,...,tau_(r-1)` be integral lifts of distinct
elements of `F_(3^f)`, with `r<=3^f`.  Then

```text
Delta(tau)=product_(i<j)(tau_j-tau_i) in R^x,
det(3V_tau)=3^r Delta(tau),
v_3(det(3V_tau))=r.                                  (1.1)
```

Thus all `r` copies of the literal T4 packet `M_q z_s=3E_s` survive locally;
there is no Vandermonde repayment at the distinguished 3-adic place.

This local theorem globalizes with degree exactly `f=ceil(log_3 r)`, small
generators and subcritical *candidate* height exponents.  It does not yet
close Gate I.  Simultaneous Roy smallness at every conjugate, the actual
relation-descended weighted Gram, and a return from its high-rank norm
determinant to the declared rational consumer have not been proved.

```text
UNRAMIFIED_UNIT_VANDERMONDE: PROVED
GLOBAL_DEGREE_F_REALIZATION: PROVED
LOCAL_3_ADIC_DISCRIMINANT_COST: ZERO
EXACT_GLOBAL_TEICHMULLER_REQUIREMENT: REJECTED_AS_UNNECESSARY
T4_PACKET_BASE_CHANGE: PROVED
SAME_OBJECT_MULTICONJUGATE_ROY_SMALLNESS: OPEN
SAME_OBJECT_WEIGHTED_GRAM: OPEN
RETURN_TO_RATIONAL_A_Q_EQUALS_3: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Strict local theorem

Let `R` be a complete unramified DVR over `Z_3`, with maximal ideal `3R`
and residue field `k=F_(3^f)`.  Choose `r<=3^f` elements `tau_i in R` whose
residues are pairwise distinct.  Every difference `tau_j-tau_i` has nonzero
residue and is therefore a unit.  For

```text
V_tau=(tau_i^s)_(0<=i,s<r)
```

the Vandermonde identity gives

```text
det V_tau=Delta(tau) in R^x.                          (2.1)
```

On the actual T4 shifted packet,

```text
Lambda_tau M_q [z_0 ... z_(r-1)] = 3V_tau,
```

so (1.1) follows.  Conversely, reducing modulo `3` shows that pairwise unit
differences require pairwise distinct residues; hence `r<=3^f` is necessary.
The minimum residue degree is exactly

```text
f_min=ceil(log_3 r).                                  (2.2)
```

Teichmuller lifts are one canonical choice, but multiplicativity is not used
in (2.1).  Arbitrary integral representatives of distinct residues suffice.
This distinction is important globally.

## 3. Degree-`f` global realization

Choose a monic irreducible polynomial `bar P in F_3[X]` of degree `f` and
lift its coefficients to `{-1,0,1}` to obtain `P in Z[X]`.  If `alpha` is a
root and `K=Q(alpha)`, then reduction modulo 3 proves

```text
[K:Q]=f.
```

Finite fields are perfect, so `gcd(bar P,bar P')=1`; hence
`3` does not divide `disc(P)`.  It follows simultaneously that 3 does not
divide `[O_K:Z[alpha]]`, and Dedekind factorization gives one prime
`mathfrak p|3` with

```text
e(mathfrak p/3)=1,  f(mathfrak p/3)=f,
K_mathfrak_p/Q_3 unramified of degree f.              (3.1)
```

For each coefficient vector `a=(a_0,...,a_(f-1)) in {-1,0,1}^f`, put

```text
tau_a=sum_(j<f) a_j alpha^j.
```

These give all `3^f` residues.  Any `r` of them are global algebraic integers
with pairwise `mathfrak p`-unit differences.  Exact local Teichmuller lifts
are therefore unnecessary.  Requiring all of them to be global
Teichmuller roots would force the coefficient field to contain
`mu_(3^f-1)` and can raise its degree to at least `phi(3^f-1)`, destroying
the logarithmic-degree advantage.

## 4. Discriminant and all-conjugate heights

The coefficient lift satisfies `||P||_2<=sqrt(f+1)`.  Mahler's discriminant
bound gives

```text
|D_K| <= |disc(P)|
      <= f^f M(P)^(2f-2)
      <= f^f (f+1)^(f-1),                            (4.1)
log |D_K|=O(f log(f+1)).
```

Cauchy's root bound gives `|sigma(alpha)|<=2` for every embedding.  Hence

```text
|sigma(tau_a)| < 2^f,
h(tau_a)=O(f),
log |sigma(Delta)|=O(f r^2),
log |Norm_(K/Q) Delta|=O(f^2 r^2).                   (4.2)
```

The Minkowski covolume introduced by restricting a rank-`r` lattice from
`O_K` to `Z` has logarithmic discriminant contribution

```text
O(r log |D_K|)=O(r f log(f+1)).                       (4.3)
```

There is no local 3-adic discriminant charge: (4.1) is a global
Archimedean/other-prime ledger, while (3.1) is etale at 3.

## 5. Norm and restriction of scalars

Over `K`, the selected determinant is

```text
det_K(3V_tau)=3^r Delta.
```

After restriction of scalars its rational determinant is exactly

```text
det_Q Res_(K/Q)(3V_tau)
 =Norm_(K/Q)(3^r Delta)
 =3^(fr) Norm_(K/Q)(Delta).                           (5.1)
```

Because `Delta` is a `mathfrak p`-unit and `mathfrak p` is the only prime
above 3, `3` does not divide `Norm Delta`; therefore (5.1) has exact
3-adic valuation `fr`.  This is the restriction-of-scalars version of `r`
independent copies over a degree-`f` coefficient field, not an extra factor
of `f` per original rational dimension.

The based return over `O_K` is

```text
adj(V_tau)(3V_tau)=3 Delta I_r.                       (5.2)
```

Locally at `mathfrak p`, `Delta` may be inverted at no cost.  Globally,
inverting it localizes at every prime dividing `(Delta)` and incurs the
height in (4.2).  Keeping (5.1) instead produces a new norm-resultant
certificate.  Neither operation identifies its top exterior line with the
old oriented scalar line

```text
im(M_q) intersect Q E_0=3 Z E_0,  a_q=3.             (5.3)
```

Thus unit nodes remove the local repayment but do not solve the terminal
consumer mismatch.

## 6. Relation descent and weighted Gram

Since `O_K` is a free, hence flat, `Z`-module, tensoring the literal T4
complex preserves all integral identities already proved on the selected
packet, including `M_q z_s=3E_s`; the constant quotient becomes
`O_K/3O_K`.  The combinatorial four-face and filtered maps also base-change.

What does not follow by flatness is the analytic evaluation theorem.  A
valid provider must prove on one object that:

1. all rows `lambda_(tau_i)` lie in the same relation-descended Roy box;
2. the required smallness holds after every embedding `sigma:K->C`, or one
   distinguished small embedding dominates explicit bounds for all others;
3. the positive metric is the direct sum of conjugate Hermitian metrics,
   with its `D_K` covolume included;
4. the actual T2/`Gamma^2` map and transverse complement are compatible with
   restriction of scalars;
5. its determinant is consumed before any projection to the rank-one row.

A trace bilinear form is not automatically positive when `K` has complex
places.  The sum-of-conjugate Hermitian Gram is the correct positive object.
No current record constructs this same-object Gram.

## 7. Acceptance exponents

Put

```text
r=N^(rho+o(1)),  f=ceil(log_3 r)=N^o(1),
(t0,s1,u)=(6/5,33/50,27/20).
```

Then (4.1)--(4.3) give

```text
field degree                         N^o(1),
log discriminant                    N^o(1),
node logarithmic height             N^o(1),
restricted lattice discriminant     N^(rho+o(1)),
log |Norm Delta|                    N^(2rho+o(1)),
full-window maximum row height      N^(t0+o(1)).       (7.1)
```

If the high-rank consumer pays only the selected determinant and the maximum
full-window row height, the sufficient raw inequalities are

```text
t0<u,  2rho<u,
rho < 27/40.                                         (7.2)
```

The intended `rho=s1=33/50` passes narrowly:

```text
2s1=33/25 < 27/20=u.                                 (7.3)
```

This is the optimistic, high-rank same-object regime.  If instead the
weighted comparison pays `r` full-window row norms independently, its cost
is `N^(t0+rho+o(1))`, and the safe condition becomes

```text
t0+rho<u,
rho < u-t0 = 3/20.                                   (7.4)
```

Then `rho=s1` fails.  Consequently the open weighted-Gram construction is
not a bookkeeping detail: it decides between the usable bounds (7.2) and
(7.4).  The local unit theorem alone cannot choose the favorable regime.

## 8. Minimal provider and conclusion

An `UnramifiedUnitNodeProvider(N,r)` is accepted only with:

```text
UUN-1  K, mathfrak p|3, [K:Q]=f=ceil(log_3 r), e=1, residue degree f;
UUN-2  r global integral nodes, pairwise distinct modulo mathfrak p;
UUN-3  literal T4 packet and relation/four-face descent after base change;
UUN-4  simultaneous all-conjugate Roy smallness on those exact rows;
UUN-5  positive conjugate weighted Gram and actual T2/Gamma^2 complement;
UUN-6  integral norm/resultant consumer, with Delta and D_K paid once;
UUN-7  a proved choice between (7.2) and (7.4), not an assumed one;
UUN-8  a typed return to the declared rational product-formula endpoint.
```

This audit proves UUN-1, UUN-2 and the algebraic base-change part of UUN-3.
It proves that the global raw exponents can fit the present window if UUN-4
through UUN-8 realize the selected-packet regime.  It does not supply those
analytic and metrized fields and therefore does not prove Schanuel's
conjecture.

## 9. Reproduction

Run:

```powershell
python computations/check_t4_unramified_unit_node_provider.py
```

The checker constructs small irreducible residue polynomials through degree
six, verifies nonzero discriminant modulo 3, enumerates residue-separated
nodes, checks the exact minimal degree, proves a concrete restriction-of-
scalars determinant identity, and checks both acceptance thresholds.
