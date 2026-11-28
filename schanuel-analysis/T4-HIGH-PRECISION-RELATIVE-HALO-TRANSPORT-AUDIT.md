# T4 high-precision relative-halo transport audit

Date: 2026-11-28

## 0. Verdict

The high-precision derivative-orbit packet does not require paying a second
full factorial on top of the old precision-`T` packet.  In the active
construction

```text
L=nu+1=T+2r.
```

The change from `u_i^(T)` to `u_i^(L)` is supported on only the `2r` new
coefficient layers `T,...,L-1`.  Put

```text
F_T=(T-1)!,       F_L=(L-1)!,
R_(T,L)=F_L/F_T=product_(k=T)^(L-1) k.              (0.1)
```

Then there is an exact integral relative-halo identity

```text
F_L u_i^(L)
 =R_(T,L) F_T u_i^(T)
  +sum_(n=T)^(L-1) [F_L i! s(n,i)/n!] X^n.         (0.2)
```

Every bracket in (0.2) is an integer.  Relative to a common old `F_T` owner,
the additional denominator ratio is therefore only `R_(T,L)`, with
logarithmic exterior cost

```text
O(r^2 log(T+r)+r A log(A+1)).                       (0.3)
```

Its first term has power `6/5`, and the formally `F_T`-normalized transition
has power at most `9/5`, below the rank-`r` gain power `39/20`.  The latter
statement is conditional: it requires extending the same old `F_T` lattice
owner to the new halo cells.  In the ordinary integral monomial basis the
halo entries in (0.2) still contain `F_T`; their absolute height is not
bounded by (0.3) from the identity alone.

This does not solve or automatically reuse the old factorial owner.  If the
old packet still pays
`F_T` independently on all `r` rows, its cost remains `rT log T`, critical
or supercritical.  Formula (0.2) proves that raising precision introduces no
new critical factorial; it isolates the only remaining factorial problem as
the already existing old-precision determinant-line clearing.

```text
PRECISION_GAP L-T:                                  2r
RELATIVE HALO SUPPORT:                              [T,T+2r)
INTEGRAL RELATIVE-HALO IDENTITY:                    PROVED
INCREMENTAL DENOMINATOR COST:                       O(r^2 log T)
F_T-NORMALIZED STIRLING/TRANSITION HEIGHT:          O(r A log A+r^2 log T)
NORMALIZED INCREMENTAL COST SUBCRITICAL:            CONDITIONAL_ON_COMMON_OWNER
ORDINARY INTEGRAL HALO HEIGHT SUBCRITICAL:          OPEN
SELECTED p>L REMAINS A UNIT IN THE TRANSPORT:       PROVED
OLD F_T^r CLEARING OWNED/CANCELLED:                 OPEN
LITERAL BASED T4/T2 HALO MAP AND GRAM:              OPEN
SCHANUEL PROVED:                                    FALSE
```

## 1. Exact relative identity

For signed Stirling numbers of the first kind,

```text
u_i^(K)(X)=sum_(n=i)^(K-1) i! s(n,i) X^n/n!.
```

Consequently `u_i^(L)-u_i^(T)` has no coefficient below degree `T`, and
multiplication by `F_L` gives the second term of (0.2).  Since `n!` divides
`F_L` for `n<L`, all halo coordinates are integral.  The old part satisfies
`F_L u_i^(T)=R_(T,L)F_Tu_i^(T)`, proving (0.2) as an equality of based
coefficient vectors, not merely as a denominator bound.

The same identity holds after applying the integral invariant derivative
`D^h`, coefficient specialization at a fixed label, and restriction to the
actual derivative-orbit columns.  These operations are integral and do not
mix labels.  What still has to be emitted is the based T4 mapping-cone map
whose target contains these halo cells and whose weighted T2 Gram is the
one used by the final determinant consumer.

## 2. Incremental denominator bound and conditional height bound

The diagonal multiplier in (0.2) obeys

```text
log R_(T,L)
 <=(L-T)log(L-1)=2r log(T+2r).                     (2.1)
```

Across `r` selected rows this contributes at most

```text
2r^2 log(T+2r).                                    (2.2)
```

After formally dividing the whole comparison by the already present
`F_T`, a normalized halo coefficient is

```text
R_(T,L) i!s(n,i)/n!.
```

The unsigned Stirling number counts permutations, so `|s(n,i)|<=n!` and

```text
log |R_(T,L) i!s(n,i)/n!|
 <=2r log(T+2r)+A log(A+1).                        (2.3)
```

Hadamard on `r` such normalized transported rows adds

```text
O(r^2 log(T+r)+rA log(A+1)),                        (2.4)
```

apart from the already booked old-row norm and the target Gram.  The powers
in (2.4) are `6/5` and `9/5`; neither reaches `39/20`.

This is not an unconditional integral-height estimate.  In the ordinary
monomial lattice, the integral coefficient in (0.2) is
`F_L i!s(n,i)/n!`; the inequality `|s(n,i)|<=n!` only bounds it by
`F_L i!`, which retains the old critical factorial.  To use (2.3), a based
mapping cone must put the old and halo cells under one common `F_T` owner
and book the corresponding metric determinant.  Establishing that common
owner is part of the open literal transport theorem.

## 3. Prime labels and quantifiers

Choose selected label primes with `p>L`.  Then `F_L`, `F_T`, and
`R_(T,L)` are all `p`-adic units.  The relative transport cannot consume
the labelled factors `p^(T-r)` or `p^T` proved for the high-precision row.
The exact order `nu` is selected before `L=nu+1`, so the halo target must be
constructed after the Roy seed while the ambient coefficient fibre is
declared uniformly large enough for every allowed `nu`.  A transport that
chooses labels or changes the source after seeing the nonzero minor is not
licensed by (0.2).

## 4. What remains

The result changes the height diagnosis:

```text
old diagnosis: high precision appears to introduce a second full factorial;
new diagnosis: conditional on the same old determinant-line owner, its new
               denominator ratio is only O(r^2 log T), while the
               original F_T owner must extend to the halo before the
               normalized transition estimate (0.3) becomes legal.
```

The remaining theorem has two independent clauses:

1. attach the old `F_T`-normalized conormal packet to one primitive
   determinant line without paying its common clearing incompatibly with
   the finite factors;
2. emit the integral halo mapping cone of (0.2) with its literal T2 Gram and
   prove that its metric anomaly is bounded by the same subcritical ledger.

Only the first clause can still carry the critical factorial scale.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_high_precision_relative_halo_transport.py
```

The checker verifies (0.2), exact halo support, integrality, the prime-unit
condition, and the active exponent inequalities on several exact packets.
