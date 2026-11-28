# T2 final closure: recurrence and condensation audit

## 1. Object and normalization

Let `a_B` be the integer called `primitive_plucker_pairing` in
`computations/t2_q_initial_state_transfer.py`.  It is obtained without the
global determinant:

1. transport the top-cap four-plane by the exact local rational relations;
2. apply the unique four-to-two central defect;
3. transport the resulting two-plane to mode `4`;
4. annihilate the 38 bottom-exclusive columns, producing a two-dimensional
   bottom covector space;
5. clear denominators and divide integer content separately in both Plucker
   vectors, orient each by its first nonzero coordinate, and pair them.

By Cauchy--Binet the *unnormalized* Plucker pairing is the final `2 x 2`
closure determinant.  Thus `a_B` differs from that rational determinant by
two nonzero rational normalization factors.  Those factors include gcds of
all 45 coordinates.  Consequently a recurrence for the raw rational
determinant need not be a recurrence for `a_B`; this distinction is kept
throughout this audit.

The implementation now records these factors separately.  If `c_state(B)`
and `c_bot(B)` are the signed rational contents of the transported-state
and bottom-covector Plucker vectors, oriented by making the first nonzero
primitive coordinate positive, then it verifies exactly

```text
 det(closure_B)=c_state(B)c_bot(B)a_B.               (2)
```

This is checked from the raw rational coordinates, before primitive
normalization.  It prevents a recurrence or valuation found on one of the
three factors from being silently attributed to another.

## 1.1 All-B bottom boundary-minor theorem

The bottom content factor in (2) is now completely determined.  For
`B>=5`, put `t=B-1`.  The Hungarian equality criterion and its three
boundary corrections show that the last two colors have one fixed tight
template: ten incoming columns at mode `4` and 38 exclusive columns at
modes `0,1,2,3`.  The local jet support is independent of `B`; only the two
row colors `t,t+1` vary.

There is an explicit `2 x 40` rational matrix `W(t)` such that, for the raw
bottom block `[I(t) E(t)]`,

```text
 W(t)E(t)=0,

 W(t)I(t)=C(t)
 = [0 0 -61/27 0 -4/(9t^3) -4/(9t^2) -4/(9t) 0 0 -4/9]
   [0 0    0   14t^4/9 2/3 2t/3 2t^2/3 2t^3/3 -14t^4/9 0].  (3)
```

This is a raw-matrix identity, not interpolation evidence.  The two rows of
`W(t)` contain an identity minor in columns `2,4`, and the first 38 rows of
`E(t)` have determinant

```text
 420875 t^36(t+1)^28 / 286654464.                    (4)
```

Thus `rank E(t)=38` and `W(t)` is the full left annihilator for every
positive integer `t`.

Exactly 21 of the 45 maximal minors of `C(t)` are nonzero.  Multiplication
by `243t^3` gives the closed monomial cluster

```text
-854t^7,
-366t^3,-366t^4,-366t^5,-366t^6, 854t^7,
 168t^4,168t^5,168t^6,168t^7,-72t^3,168t^4,
 72t^3,-72t^4,168t^5,72t^4,-72t^5,168t^6,
 72t^5,72t^6,-168t^7.                               (5)
```

Their gcd in `Z[t]` is `2t^3`.  After division by `2t^3`, the evaluated
integer gcd divides `gcd(183,36)=3`.  It equals three precisely when
`3|t`: all terms are then divisible by three, while for `3` not dividing
`t`, the term `427t^4` is not.  The first nonzero raw minor is negative, so

```text
 c_bot(B) = -2/81,   B == 1 (mod 3),
            -2/243,  otherwise.                     (6)
```

The exceptional eight-dimensional incoming space at `B=4` is a fixed base
case and directly gives `c_bot(4)=-2/81`, consistent with (6).  The
certificate `computations/t2_bottom_plucker_content.py` verifies (3)--(5)
symbolically.  It uses no generic `40 x 38` inverse: only the explicit
annihilator, 96 sparse dot products, and one fraction-free pivot
determinant.

## 1.2 All-B top quotient rank

The opposite endpoint is also uniform.  Write the raw top block as

```text
A_top(B)=[I_top(B) E_top(B)],
```

with ten incoming and 28 exclusive columns.  An explicit exclusive minor is

```text
det E_top(B)[R,*]=B^2(2B-1)^2(16B-5)/1728,          (6a)
```

so the 34-dimensional row map has a four-dimensional kernel whose incoming
projection is injective.  In the correct first-color gauge, append
`[Q diag(2^w) | 0]`.  A fixed `36 x 36` minor is

```text
-B^2(B-1)^2(2B-1)^2 P(B)/69984,                    (6b)
```

where every coefficient of `P(1+x)` is strictly positive.  Therefore

```text
rank(Q diag(2^w) S_top(B))=2                        (6c)
```

for every `B>=4`.  The reproducer
`computations/t2_top_quotient_rank.py` computes only the minors (6a)--(6b),
not a symbolic kernel or inverse.

This removes a possible endpoint degeneracy: both fixed quotient
coordinates are genuinely excited at the top.  It does not close the final
pairing because the symbolic bottom identity annihilates the pure invariant
quotient section.  The unresolved contribution is therefore the
quotient-to-kernel extension/color leakage together with the transported
`ker Q` component, not top quotient rank.

Exact transfer calculations now cover

```text
4 <= B <= 22.
```

They give `a_4>0`, `a_B<0` for `5<=B<=22`, and no zero.  This extends the
previous exact closure scan but remains bounded evidence, not a proof for
all `B`.

## 2. Recurrence class tested

For a subsequence with step `s=1` or `s=2`, test

```text
sum_(k=0)^r P_k(B) a_(B+ks) = 0,       deg P_k <= d.       (1)
```

The coefficient-evaluation matrix has `(r+1)(d+1)` columns.  If it has full
column rank modulo one prime, then no nonzero rational coefficient tuple
`(P_0,...,P_r)` satisfies (1) on the tested interval: clear denominators and
primitive content, then reduce the resulting nonzero integer vector modulo
the prime.  This is a rigorous finite-interval exclusion, not recurrence
guessing.

`computations/t2_closure_recurrence_audit.py` contains residues of every
exact `a_B`, for `4<=B<=22`, modulo three independent primes.  It performs
deterministic modular elimination.  The slow `--recompute START STOP` mode
regenerates fingerprints from the original rational finite-state transfer.

## 3. Certified exclusions

Every entry in the following table has full column rank for each of
`1000003`, `1000033`, and `1000037`.

| sequence | order `r` | excluded degrees `d` |
|---|---:|---:|
| all `B=4,...,22`, step 1 | 1 | `0,...,8` |
| same | 2 | `0,...,4` |
| same | 3 | `0,...,3` |
| same | 4 | `0,...,2` |
| same | 5 | `0,1` |
| same | 6 | `0` |
| even `B=4,6,...,22`, step 2 | 1 | `0,...,3` |
| same | 2 | `0,1` |
| same | 3 | `0` |
| odd `B=5,7,...,21`, step 2 | 1 | `0,...,3` |
| same | 2 | `0,1` |
| same | 3 | `0` |

In particular, on the complete sampled intervals there is no
hypergeometric ratio

```text
a_(B+s)/a_B = P(B)/Q(B)
```

with numerator and denominator degrees at most `8` for `s=1`, or at most
`3` after separating parity.  The primitive gcd normalization therefore
does not reveal a low-degree rational ratio.

## 4. What this does not prove

The certificates do **not** exclude:

1. a recurrence of larger order or degree;
2. a recurrence valid only after `B=22`;
3. a recurrence after multiplying `a_B` by a new, theoretically derived
   normalization;
4. holonomicity of the unnormalized closure determinant or of the complete
   45-dimensional Plucker state;
5. nonvanishing for arbitrary `B`.

It would be invalid to infer non-holonomicity from irregular decimal growth
or from failure of a guessing algorithm.  The only negative statements here
are the finite-dimensional full-rank exclusions in Section 3.

## 5. Condensation assessment

The tight global matrix is square of size

```text
20B+14
```

and its number of tight entries grows linearly.  Standard
Desnanot--Jacobi/Dodgson condensation does not close on the one scalar
`a_B`: deleting a boundary row and column changes the cap state and produces
additional adjacent minors.  The already derived four-state/two-state
transfer is precisely a fixed-width boundary-minor closure of this effect.

This observation is structural guidance, not a proof that every possible
condensation fails.  A successful condensation proof would need to exhibit
a finite family of companion boundary minors, derive their exact `B`
recurrence, and show that the target component never vanishes.  No such
closed family has yet been found.

## 6. Revised next target

Blind low-order guessing on the primitive sequence should be retired.  The
bottom content and its complete boundary-minor cluster are no longer open.
The unresolved factor in (2) is entirely on the transported-state side.
The next useful recurrence target is one of:

1. derive a recurrence for the 45 transported-state Plucker coordinates
   together with `c_state(B)`, before primitive normalization;
2. find a state-side boundary-minor cluster closed under one increment of
   `B` and compatible with the parity-changing central defect;
3. prove a valuation formula for `c_state(B)`, allowing a raw closure
   recurrence to descend through the now explicit factor (6);
4. bypass scalar recurrences and prove directly that the transported
   two-plane is transverse to the explicit kernel of (3).

For the last formulation, transversality is completely concrete.  The
bottom kernel is cut out by

```text
61t^3 x_2+12x_4+12t x_5+12t^2 x_6+12t^3 x_9=0,
7t^4 x_3+3x_4+3t x_5+3t^2 x_6+3t^3 x_7-7t^4 x_8=0. (7)
```

The remaining theorem is that the transported two-plane meets this
eight-plane trivially for every `B`.  No bottom denominator, content, or
rank uncertainty remains in that statement.

At present this audit strengthens the negative map around T2 but does not
close the final nonvanishing gate.

## 7. Exact `B -> B+1` local conjugacy and the state-side gap

The bottom theorem removes every boundary-rank and bottom-content unknown.
There is also an exact comparison of the regular bulk under one increment
of `B`.  Index a local block by its distance `k=B-j` from the bottom.  Its
right mode `e=2k+2` is unchanged by `B -> B+1`, while its color changes from
`j` to `j+1`.  With

```text
X_j(e)=D(j)^(-1) M_e D(j),
C_j=D(j)^(-1)D(j+1)=diag(((j+1)/j)^w),
```

the source-calibrated raw transfer satisfies

```text
X_(j+1)(e)=C_j^(-1) X_j(e) C_j.                     (8)
```

The same identity holds in `wedge^2`, where `wedge^2 C_j` is an explicit
45-dimensional diagonal matrix.  Thus `B -> B+1` does not introduce a new
unknown local operator family: it diagonally conjugates every old regular
block at fixed distance and adds one new top block.

Equation (8) still does not close a fixed scalar or low-dimensional
boundary-minor recurrence.  In a product of blocks, adjacent conjugators
have different colors and leave nontrivial diagonal mismatch factors.
Moreover, the new top cap is four-dimensional, while the location and type
of the central `4 -> 2` defect alternates with parity; for even `B` there is
an additional `8 -> 10` recovery.  These maps are not conjugates of one
fixed two-plane operator.

Consequently the minimal remaining recurrence object is the transported
state-side 45-coordinate Plucker vector together with its rational content,
acted on by the diagonal `wedge^2 C_j` mismatches and the parity-dependent
cap/defect maps.  A smaller cluster must now be exhibited as an invariant
quotient of this explicit system; it cannot be obtained by further bottom
normalization.  Alternatively, one may prove the transversality statement
(7) directly and bypass a `B`-recurrence altogether.

## 8. Signed cancellation diagnostic

`T2-PLUCKER-CANCELLATION-ASYMPTOTIC-FRONTIER.md` tests the direct
45-term pairing rather than another scalar recurrence.  Exact arithmetic
shows that the largest term is the fixed negative coordinate `(5,7)` on
`8<=B<=16`, but it never dominates the opposite-sign mass.  Meanwhile the
positive and negative masses cancel to relative order roughly `B^(-2)` on
that range.  This rules out a one-coordinate dominance proof and points to a
defect-aware asymptotic expansion of the complete Grassmann state.  The
finite pattern is explicitly not claimed as an all-`B` theorem.

The same follow-up now gives an exact invariant reformulation.  In the
quotient graph coordinates the bottom covector is

```text
C(B-1)G_(B-1)^(-1)K=diag((B-1)^(-2),B-1)F
```

for one fixed rank-two matrix `F`, so closure nonvanishing is exactly
`det(FZ_B)!=0`.  Moreover `FW=0` for the fixed hyperbolic kernel plane `W`.
Hence the terminal exterior observable kills both `wedge^2 W` and
`W wedge (ker Q/W)` and factors through the 15-dimensional
`wedge^2(ker Q/W)`.  This fixed-Schubert quotient, including its
mode-colour leakage, is the sharper all-`B` target; the 45-term mass split is
only a coordinate diagnostic.
