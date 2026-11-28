# T4 filtered paired initial minor on the literal packet

Date: 2026-11-28

## 0. Verdict

The abstract `FilteredPairedInitialMinor` criterion can be placed on the
literal derivative-conormal packet, but only part of its hypotheses is now
proved.  Write

```text
Q_(P,h,T)(X)=L_h(P;X)+R_h(P;X),
L_h=J_(<h) A_h,                 R_h=X^h E_h.          (0.1)
```

Thus `L` is the clean next-jet packet and `R` the truncation-boundary packet.
For one row set `I`, the exact paired gate on a source space `S` is

```text
rank([R_I;L_I]|S)=2q,
q=|I|.                                                (0.2)
```

When (0.2) holds there are source blocks `a subset ker L_I` and
`b subset ker R_I` for which

```text
             a       b
R_I          A       0
L_I          0       D,       det A det D !=0.        (0.3)
```

This is stronger than a merely filtered block decomposition.  It has now
been constructed exactly on the full saturated origin kernel `Lambda_T` in
all tested literal packets.  It has **not** been constructed on the actual
Waldschmidt--Roy short space.

The best row design is not one node with levels `1,...,q`.  At its labelled
prime, the clean determinant has positive valuation.  Instead take `q`
distinct nodes `p_1,...,p_q` and the same level `h=q`.  The clean block is a
Vandermonde transform of the next `q` origin jets.  If

```text
p_k does not divide p_j-p_i for every selected p_k and i<j,              (0.4)
```

its Vandermonde is a unit at every labelled prime.  Prime clusters in
`[P,2P)` satisfy (0.4).

On the deeper kernel `Lambda_(T+q)`, the clean block vanishes and

```text
Q_(P,q,T)(X)=X^q E_q(P;X),       deg E_q<B.           (0.5)
```

Hence a sufficient literal theorem is that the coefficient map

```text
E_q:Lambda_(T+q) -> Poly_(<B)                         (0.6)
```

has rank at least `q`.  It has full rank `B` in every tested packet, but a
general proof is not yet present.  Even a general proof on `Lambda_(T+q)`
would still leave its restriction to the actual Roy-short space open.

```text
LITERAL_ORIGIN_KERNEL_PAIRED_MINOR:                 PROVED_FOR_Q_LE_A_IN_TESTED_PACKETS
SAME_ROW_LABELS_FOR_CLEAN_AND_BOUNDARY:             TRUE
EXACT_BLOCK_DIAGONAL_SOURCE_SPLITTING:              PROVED
H_ZERO_CLEAN_ROW:                                   IDENTICALLY_ZERO
PAIRED_RANK_CEILING_FROM_CLEAN_PACKET:              Q_LE_A
SAME_NODE_CLEAN_INITIAL_MINOR_AT_LABEL_PRIME:        NONUNIT_FOR_Q_GE_2
MULTINODE_SAME_LEVEL_CLEAN_VANDERMONDE:             PROVED
MULTINODE_VANDERMONDE_LOCAL_UNIT_UNDER_0_4:         PROVED
TRUNCATED_LOG_TAIL_SURJECTIVITY:                    OPEN_GENERAL_FULL_RANK_IN_TESTS
ACTUAL_ROY_SHORT_SPACE_PAIRED_MINOR:                OPEN
FILTERED_PAIRED_INITIAL_MINOR_GATE:                 REDUCED_TO_SHORT_SPACE_RESTRICTION
DERIVED_OR_PRISMATIC_LANGUAGE_SUPPLIES_SHORT_MINOR: FALSE
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact linear-algebra criterion

Let `L,R:S->Q^q`.  The following are equivalent:

1. `rank([R;L])=2q`;
2. `rank(R|ker L)=rank(L|ker R)=q`;
3. source vectors `a_1,...,a_q,b_1,...,b_q` exist with (0.3).

Indeed, the rank identity

```text
rank(R|ker L)=rank([L;R])-rank L                      (1.1)
```

and its symmetric version prove `1 <=> 2`; choosing pivot preimages in the
two kernels proves `2 => 3`.  After clearing the source denominators, (0.3)
is an integral nonzero minor.  This denominator clearing can have large
height, so nonvanishing alone is not yet a subcritical integral certificate.

## 2. Clean rows are exactly a next-jet flag

For `P in Lambda_T`, put

```text
f_P(z)=P(z,e^z)=sum_(m>=T) b_m z^m.
```

Triangular change of variables `X=e^z-1` gives

```text
L_h(P;x)=sum_(k=0)^(h-1)c_(h,k) x^k b_(T+k),
c_(h,h-1)!=0.                                        (2.1)
```

Consequently, for `x!=0`, the rows `h=1,...,q` have the same row span as
the next jets `b_T,...,b_(T+q-1)`.  Their transition determinant is

```text
C_(T,q) x^(q(q-1)/2),       C_(T,q)!=0.              (2.2)
```

The checker derives the transition directly from the literal matrices.  It
finds, for example,

| `(A,B,T)` | `q` | transition determinant |
|---|---:|---:|
| `(1,2,3)` | 1 | `1/2` |
| `(2,2,4)` | 2 | `x/36` |
| `(2,3,6)` | 2 | `x/14400` |
| `(3,3,7)` | 3 | `x^3/373248000` |
| `(3,4,8)` | 3 | `x^3/128024064000` |

This proves two sharp restrictions.  First, `h=0` is unusable because its
clean row is zero.  Second, no paired packet can have `q>A`, since the union
of all clean rows has rank at most `A`.

At a row labelled by the same prime `x=p`, (2.2) also shows why the obvious
single-node packet is not a primitive filtered certificate for `q>=2`: its
clean determinant contains `p^(q(q-1)/2)` (away from the fixed factorial
denominators).  Filtered language does not remove this valuation.

## 3. Multinode same-level repair

Fix one level `h=q` and evaluate its clean polynomial at distinct nodes
`p_1,...,p_q`.  Equation (2.1) says that the evaluation matrix factors as

```text
V(p_1,...,p_q) C_(T,q),                              (3.1)
```

where `V` is the ordinary `q` by `q` Vandermonde and `C_(T,q)` is triangular
with nonzero diagonal.  Therefore

```text
det L_I = fixed_nonzero_constant
          product_(i<j)(p_j-p_i)                     (3.2)
```

relative to the next-jet lattice.  Condition (0.4) makes the variable
Vandermonde factor a unit at every selected label prime.  Fixed factorial
primes are avoided by taking all nodes larger than the declared cutoffs.

On `Lambda_(T+q)`, all next `q` jets vanish, so (0.1) becomes (0.5).  If
`E_q` in (0.6) has rank at least `q`, evaluation at generic `q` nodes has
rank `q`; together with (3.1), equation (1.1) yields the paired rank `2q`.
The exact tested data are:

| `(A,B,T)` | `q` | `rank E_q` | `dim Lambda_(T+q)` | Vandermonde |
|---|---:|---:|---:|---:|
| `(2,2,4)` | 2 | 2 | 3 | 2 |
| `(2,3,6)` | 2 | 3 | 4 | 4 |
| `(3,3,7)` | 3 | 3 | 6 | 48 |
| `(3,4,8)` | 3 | 4 | 9 | 48 |
| `(4,4,9)` | 4 | 4 | 12 | 4608 |

Every displayed Vandermonde is a unit at all its selected node primes, and
the literal paired matrix has rank `2q`.  These computations identify the
right general target:

```text
TruncatedLogTailSurjectivity(A,B,T,q):
  if q<=min(A,B) and dim Lambda_(T+q)>=B,
  then E_q:Lambda_(T+q)->Poly_(<B) is surjective.     (3.3)
```

Statement (3.3) is strongly suggested by the data but is not proved here.

## 4. The actual Roy-short restriction

Let `S_short subset Lambda_T` be the rational span supplied by the affine
Waldschmidt--Roy construction.  Since the clean packet is the next-jet flag,
the exact remaining condition for the multinode rows is

```text
rank(R_I | (S_short intersect Lambda_(T+q)))=q,
rank([R_I;L_I]|S_short)=2q.                          (4.1)
```

The known codimension estimate does not imply (4.1): its exceptional
codimension has exponent `17/10`, while this paired packet has only `2q`
rows and the desired `q` has exponent `3/5`.  A large short space can lie in
the kernel of all prescribed rows.  The earlier fixed-row counterexamples
apply verbatim.

Multilevel theta can help only by proving (4.1) for its actual images, for
example through a nonzero fixed-label frame operator or a polynomial orbit
minor.  Calling (0.3) a Rees degeneration, a derived transverse intersection,
or a prismatic comparison supplies no vector of `S_short`, no integral unit
minor, and no height bound.  Those languages remain organizational until an
actual short-space restriction theorem is supplied.

The smallest next theorem is therefore:

```text
RoyShortMultinodeTailTransversality(N):
  q=N^(3/5+o(1));
  choose q label primes in a short interval and use h=q;
  prove (4.1) on the same simultaneous Roy-short integral span;
  emit 2q integral short vectors whose paired determinant is nonzero;
  after primitive clearing, bound all source and row transitions by
  exp(o(N^(27/20+3/5)));
  retain the Vandermonde-unit condition at every labelled prime.
```

This is materially narrower than an unspecified filtered initial-minor
claim, but it remains open.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_filtered_paired_initial_minor_actual.py
```

The checker constructs literal clean and boundary matrices, exact block
source splittings, symbolic same-node witnesses, the clean/next-jet
transition, multinode Vandermonde packets, coefficient ranks of `E_q`, and
a representative 15-tuple parameter scan.  It verifies nonvanishing and
local Vandermonde units; it does not simulate or assert the asymptotic Roy
short-space theorem.
