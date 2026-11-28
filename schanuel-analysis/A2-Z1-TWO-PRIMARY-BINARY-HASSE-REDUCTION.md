# A=2, z=1: binary double-Hasse reduction of primitive content

Date: 2026-11-26

## 0. Outcome

Let

```text
D_n(q)=det(q^(jm) m^a j^k)_(j,a),(m,k),
0<=j,m<n, 0<=a,k<=2.
```

The all-order `TwoPrimaryPrimitiveContent` problem has an exact binary
normal form.  Put

```text
b_0(t)=1,  b_1(t)=t,  b_2(t)=binom(t,2),
H_n(q)=det(q^(jm) b_a(m)b_k(j))_(j,a),(m,k).          (0.1)
```

Then, over `Z[q]`,

```text
D_n(q)=2^(2n) H_n(q).                                 (0.2)
```

Thus the unknown coefficient content has been removed from the statement:
apart from the isolated order `n=5`, it is enough to prove equality of the
`q`-adic initial orders of the same explicit determinant over `Q` and over
`F_2`.

The exception is genuine.  The reduction of `H_5` modulo two has rank
fourteen over `F_2(q)`, and it has an explicit one-dimensional kernel.
Over the integers, `H_5` has coefficient content divisible by exactly
`2^3`; after division by eight its lowest coefficient is odd.  Hence this
exception proves, rather than obstructs, `TwoPrimaryPrimitiveContent` at
`n=5`.

Exact polynomial calculations give

```text
ord_q(H_n mod 2) = 9,22,72,119,183,268
for n=3,4,6,7,8,9,                                    (0.3)
```

and for `n>=7` in this range the value is

```text
mu_n=n(n-1)(n-2)/2+n+7.                               (0.4)
```

Direct exact calculations also confirm (0.4) at `n=10,11,12`, while a
finite-field rank scan through `n=40` finds no further singular order.
These are finite certificates, not an all-order proof.

## 1. The exact extraction of `2^(2n)`

For each fixed `j`, replace the row with `a=2` by the difference of the
rows `a=2` and `a=1`.  Its entries become

```text
q^(jm)(m^2-m)j^k=2 q^(jm) binom(m,2)j^k.
```

This integral row operation extracts one factor two for each of the `n`
row blocks.  Next, for each fixed `m`, replace column `k=2` by column
`k=2` minus column `k=1`.  This extracts one further factor two from each
of the `n` column blocks.  The remaining matrix is exactly (0.1), proving
(0.2).  No division by a polynomial and no specialization of `q` is used.

If `c(P)` denotes coefficient content and `lc_q(P)` its lowest nonzero
`q`-coefficient, (0.2) gives

```text
v_2(c(D_n))    =2n+v_2(c(H_n)),
v_2(lc_q(D_n)) =2n+v_2(lc_q(H_n)).                    (1.1)
```

Therefore `TwoPrimaryPrimitiveContent` is equivalent to the equality of
the two valuations on the right of (1.1).

This already explains the exact contents at `n=3,4,6,7`: their 2-adic
valuation is `2n`.  It does not incorrectly predict the exceptional
`n=5` content, whose valuation is `2n+3`.

## 2. The binary matrix and the isolated `n=5` kernel

Lucas' theorem makes the zero pattern of (0.1) periodic modulo four:

```text
b_1(t) mod 2 = bit_0(t),
b_2(t) mod 2 = bit_1(t).                              (2.1)
```

Hence `H_n mod 2` is a completely explicit double-Hasse alternant.  At
`n=5`, index columns by `(m,k)`.  A right kernel vector is supported only
at `m=0,4` and, after removing a common nonzero scalar, is

```text
v_(0,1)=q^8,
v_(0,2)=q^8(q^4+1),
v_(4,1)=q^4,
v_(4,2)=q^4+1,                                        (2.2)
```

with all other coordinates zero.  Substitution into every row proves
`H_5 v=0` over `F_2[q]`.  Exact elimination over `F_2(q)` gives rank
fourteen, so (2.2) spans the whole kernel.

This relation is a boundary collision: `0` and `4` have the same two
binary Hasse digits in (2.1).  The next row, `j=5`, destroys it.  Indeed
the exact binary determinants are nonsingular for `n=6,7,8,9`, and the
finite-field scan finds full rank for every `6<=n<=40`.

Over `Z[q]`, an exact `15 by 15` determinant calculation gives

```text
v_2(c(H_5))=3,
v_2(lc_q(H_5))=3.                                     (2.3)
```

Thus the first binary page vanishes at `n=5`, but the next integral Smith
page closes the case.  This is the smallest strict example showing why a
claim of uniform first-page binary nondegeneracy would be false.

## 3. The one remaining all-order lemma

Write `ord_0^K` for the `q`-adic order of a polynomial over a field `K`.
The following statement is sufficient for every order other than the
already closed order five:

```text
BinaryDoubleHasseStrictness(n):
  ord_0^Q H_n = ord_0^F2 (H_n mod 2) < infinity.       (3.1)
```

Indeed (3.1) says precisely that the lowest integer coefficient of `H_n`
is odd.  It follows that both its lowest coefficient and its coefficient
content have 2-adic valuation zero.  Combining this with (1.1), and with
(2.3) at `n=5`, proves `TwoPrimaryPrimitiveContent` for all `n>=3`.

A sharper candidate, supported by exact calculations, is

```text
ord_0^Q H_n = ord_0^F2(H_n mod 2)
            = n(n-1)(n-2)/2+n+7       for n>=7,       (3.2)
```

with the finite base orders listed in (0.3).  Formula (2.1) turns (3.2)
into a parity statement for minimum-cost perfect matchings in a
period-four bipartite graph, the cost of an edge from `j` to `m` being
`jm`.  This is now the minimal unproved combinatorial lemma.  A plausible
proof route is a four-residue transfer or an `n -> n+4` boundary
condensation which tracks both minimum cost and parity.  A rank proof over
`F_2(q)` alone is insufficient: it does not rule out lower `q`-powers with
even integer coefficients, so the equality of initial orders in (3.1)
must be retained.

There is also a strict no-go for an ordinary tropical proof.  At `n=7`,
the binary support graph has a perfect matching of cost `117`, and the
following row and column potentials give a dual feasible solution of the
same value:

```text
row potentials =
  0,0,0, 1,3,3, 5,6,6, 9,9,9, 9,10,11, 9,11,13, 9,12,15;
column potentials =
 -9,-9,-9, -6,-6,-6, -3,-3,-3, 0,0,0, 0,3,3, 0,2,4, 0,3,6.
```

For every allowed edge they satisfy `u_r+v_c<=jm`, and their sum is 117.
Thus 117 is the exact assignment minimum.  Nevertheless (0.3) says
`ord_q(H_7 mod 2)=119`: the minimum-cost matchings cancel in even parity.
The missing proof must control parity on successive cost layers, not merely
produce one optimal assignment or a tropical dual certificate.

## 4. Why standard confluent alternants do not close (3.1)

The normalized factors in (0.1) are Hasse-Euler jet factors on both sides.
A one-sided confluent Vandermonde or confluent Schur bialternant supplies
one of `b_a(m)` and `b_k(j)`.  Taking mixed derivatives of a single
exponential kernel does not give their product alone: it also gives lower
contractions indexed by `r<=min(a,k)`.  Consequently the standard
confluent alternant formula is not literally the determinant (0.1).

It may still become useful if an explicit integral triangular equivalence
is supplied which removes all contractions while preserving the binary
initial form.  Without that map, importing a confluent determinant theorem
would be a type mismatch and does not prove (3.1).

## 5. Status

```text
D_n=2^(2n) H_n over Z[q]                         PROVED ALL ORDER;
binary period-four Hasse pattern                  PROVED ALL ORDER;
n=5 explicit one-dimensional binary kernel       PROVED;
n=5 second Smith page / TwoPrimary content       PROVED;
binary determinant orders n=3..9                 EXACT CERTIFICATES;
formula (3.2) at n=7..12                         EXACT FINITE EVIDENCE;
binary generic rank n=3..40, only n=5 singular   FINITE EVIDENCE;
unique/minimum assignment shortcut at n=7       REFUTED;
standard confluent-alternant direct shortcut     NOT TYPE-CORRECT;
BinaryDoubleHasseStrictness for every n          OPEN;
TwoPrimaryPrimitiveContent for every n>=3        OPEN;
det E_n !=0 for every n>=3                       OPEN;
PBH                                               NOT CLAIMED;
Schanuel                                          NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_two_primary_binary_hasse_reduction.py
```

for the low-memory exact certificates.  The checker deliberately limits
the default finite-field scan and labels it as finite evidence.
