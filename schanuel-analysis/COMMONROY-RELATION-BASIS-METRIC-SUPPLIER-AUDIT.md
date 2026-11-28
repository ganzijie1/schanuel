# Common--Roy relation-basis metric supplier audit

Date: 2026-11-26

> **Type correction (2026-11-26).**  The concrete reconstruction in
> `OM3-ACTUAL-RELATION-MAP-TYPE-AND-GRAM-AUDIT.md` supersedes the statement
> below that the actual matrix has not been emitted.  Three names are now
> reserved: `D_A` for the divided-power map on the full Roy `(a,b)` coefficient
> lattice, `E_(p,N)` for the stacked node-substitution/normal-form map, and
> `C_N^cert` for the rank-one CRC quotient.  The old second use of `Q_N` is
> deprecated.  On the actual Roy coefficient lattice the map is `D_A`, so its
> Gram is `diag((a!)^2)>=I`; a monic relation-prime section neither proves nor
> represents the Gram of `E_(p,N)`.

## 0. Verdict

The current repository does not prove the production estimate

```text
sigma_min(Q_N^dp)
 >= exp(-O_K(A log(A+2)+B^2 log(B+2)+J log N)).       (0.1)
```

The obstruction is earlier than an exponent optimization.  The symbol `Q_N`
currently denotes two different types of object:

1. in the CommonRoyCertificate reports it is the rank-one certificate quotient
   `Phi_N^(-1)(Z*1)/ker(Phi_N)`;
2. in `OM3-OVERSAMPLED-COMMONROY-FRAME-REDUCTION.md` it is a predeclared
   coordinate map from a relation quotient or subspace into the ambient
   exponential-polynomial coefficient lattice.

Only the second object occurs in `Q_N^dp=diag(a!)Q_N`, but no all-window matrix,
row/column indexing, integral source lattice, or Gram comparison for that object
has been emitted.  Consequently the RH saturation-first, primitive-exterior and
once-paid determinant tools do not yet have a typed object on which to prove
(0.1).

There is one useful closed subclass.  If the relation quotient has an integral
monic, filtration-strict standard-monomial section, then the section matrix is a
coordinate inclusion and

```text
sigma_min(Q_N^dp) >= 1.                              (0.2)
```

Thus `rho_Q=0` for that subclass.  This includes the relation-coordinate part of
the monic normal-form construction in `T4-STABLE-COORDINATE-TRANSITION.md`; it
does not identify that construction with the actual arbitrary-prime OM3
production map.

## 1. The exact metric object

The required data must have the following type.  For every `N`, fix before the
auxiliary vector is chosen:

```text
L_rel,N = Z^r_N with a declared Euclidean coordinate norm,
L_amb,N = Z^((A+1)(B+1)) with the ambient monomial norm,
Q_N     : L_rel,N -> L_amb,N,
Q_N^dp  = D_A Q_N,       D_A[(a,b),(a,b)]=a!.         (1.1)
```

The needed assertion is the Loewner inequality

```text
(Q_N^dp)^* Q_N^dp
 >= exp(-2 C_K F_N) I_r,
F_N=A log(A+2)+B^2 log(B+2)+J log N.                 (1.2)
```

Full column rank, nonzero Smith factors, or a nonzero determinant are strictly
weaker than (1.2).  The source basis in (1.1) must also be the same basis used by
the relation reduction, evaluation descent and the Common--Roy sampling matrix;
otherwise a hidden basis change simply reintroduces the unknown singular value.

## 2. What integer full rank gives without structure

Let `Q in Z^(d x r)` have full column rank and let

```text
H=max(1,max_ij |Q_ij|).
```

Choose a nonsingular `r x r` row minor `S`.  Since `det S` is a nonzero integer,
`|det S|>=1`, while `||S||_2<=rH`.  Hence

```text
sigma_min(Q) >= sigma_min(S)
             >= (rH)^(-(r-1)).                      (2.1)
```

This is the honest determinant consequence.  Its logarithmic loss is

```text
(r-1)(log r+log H),                                  (2.2)
```

so a rank multiplier remains.  Smith primitivity controls finite content but
does not remove (2.2).

## 3. Exact no-go for the proposed inference

For integers `d>=2`, `M>=2`, let

```text
U_d(M)=I_d+M S_d,
```

where `S_d` has ones on the superdiagonal and zero elsewhere.  Then:

```text
det U_d(M)=1;
all Smith factors are 1;
the image is saturated;
the top exterior vector is primitive;
U_d(M)^(-1)=sum_(k=0)^(d-1) (-M S_d)^k.              (3.1)
```

In particular the upper-right inverse entry is `(-M)^(d-1)`, so

```text
sigma_min(U_d(M))
 <= ||U_d(M)^(-1)||_2^(-1)
 <= M^(-(d-1)).                                      (3.2)
```

This family is already bandwidth one.  Therefore saturation-first, unit Smith
data, primitive exterior normalization, bounded bandwidth and a once-paid unit
determinant can all hold while the least singular loss is
`(d-1)log M`.  They do not imply a maximum-like `O(d log d+log M)` estimate.

On the epsilon production track

```text
A=N,  B=N^epsilon,  J=N^(1+epsilon/4),
u=1+3epsilon/8,  0<epsilon<8/29,                    (3.3)
```

putting `d` on the scale `A` and `log M` on the scale `B^2 log B` produces
the exponent `1+2epsilon`, strictly larger than `u`.  Repeating a local
`J log N` change through `A` levels is worse.  This is not a counterexample to
the actual, as-yet-unwritten `Q_N`; it is a rigorous counterexample to deriving
(0.1) from the listed generic RH invariants alone.

## 4. Positive monic-coordinate theorem

Assume the truncated relation quotient has a standard-monomial basis and an
integral section

```text
sigma_N:L_rel,N -> L_amb,N
```

which sends every basis vector to the identical ambient standard monomial.
Then `sigma_N` is a coordinate inclusion, so

```text
sigma_N^* sigma_N=I.                                 (4.1)
```

Since every diagonal entry of `D_A` is at least one,

```text
(D_A sigma_N)^*(D_A sigma_N)>=I,
sigma_min(D_A sigma_N)>=1.                           (4.2)
```

No determinant, Smith or height charge is required.  This proves (0.2).
The hypotheses hold for integral monic Groebner normal-form windows with nested
standard monomials.  They are not implied by primeness over `Q`, rational
Groebner reduction, or saturation of an unrelated endpoint.

## 5. Exact minimum missing fields

For an arbitrary fixed relation prime and the actual epsilon-track production
object, the earliest missing supplier is not another abstract lattice lemma.  It
is one record containing all of:

```text
RB1  explicit all-window lattices L_rel,N and L_amb,N;
RB2  an explicit integral matrix Q_N with row and column labels;
RB3  proof that Q_N is the relation map used by the sampled Roy columns;
RB4  the declared source metric and the divided-power identity D_A Q_N;
RB5  either a coordinate-pivot inequality Q_N^*Q_N>=I,
     or a factorization Q_N=C_1...C_s with a once-paid energy estimate;
RB6  a proof of (1.2), not merely full rank or Smith nonvanishing;
RB7  same-object compatibility with evaluation, saturation and the endpoint
     certificate, with every finite and archimedean charge owned once.
```

`RB2` is the first absent concrete field.  If `RB2` is a monic coordinate
section, Section 4 closes `RB4`--`RB6` immediately.  Otherwise the minimum new
mathematical theorem is `RB5`: a uniform inverse-energy or Gram lower bound which
prevents the bidiagonal accumulation in Section 3.  Primitive-Plucker cancellation
for the rank-one certificate quotient is not a substitute, because it has a
different domain, rank and metric.

## 6. Status

```text
GENERIC_INTEGER_DETERMINANT_BOUND                 = PROVED, RANK-MULTIPLICATIVE
SATURATION_SMITH_PRIMITIVE_EXTERIOR_MAX_TYPE      = FALSE IN GENERAL
MONIC_STANDARD_MONOMIAL_RELATION_SECTION          = rho_Q=0
ACTUAL_ARBITRARY_PRIME_Q_N^dp_MATRIX              = NOT EMITTED
EPSILON_TRACK_MAX_TYPE_RELATION_METRIC             = OPEN
COMMONROY_GATE_I                                  = OPEN
SCHANUEL                                           = NOT CLAIMED
```

## 7. Reproduction

Run

```powershell
python computations/check_commonroy_relation_basis_metric_supplier.py
```

The checker uses exact integer arithmetic, verifies (3.1), the unit Smith
consequences through unit determinant, the inverse growth, the monic-coordinate
Gram inequality, and the exact epsilon exponent comparison.  It allocates only
small fixed test matrices.
