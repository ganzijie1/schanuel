# A=2, z=1: support recurrence and the first forced boundary-window expansion

Date: 2026-11-26

## 0. Outcome

For the binary double-Hasse matrix

```text
H_n(q)=(q^(jm)b_a(m)b_k(j))_(j,a),(m,k),
b_0(t)=1, b_1(t)=t mod 2, b_2(t)=binom(t,2) mod 2,
```

there is an all-order period-four recurrence at the level of the support
graph.  It proves that this graph has a perfect matching for `n=3,4` and
for every `n>=6`; the Hall failure at `n=5` is therefore the unique support
obstruction in the relevant range.

This does **not** prove that the initial determinant coefficient is odd.
In fact, an exact counterexample shows that the proposed twenty-state
window on `m=3,4` cannot be justified by a cost-only Monge exclusion.  At
total order ten there is a supported matching of candidate cost using a
column at `m=5`, and an actual nonzero Laplace state using `m=5` occurs at
cost excess three.  Thus a parity transfer through excess three must either
enlarge the boundary window to include `m=5`, or first prove an explicit
cancellation quotient which removes this state.

## 1. The exact exchange identity that survives the Hasse masks

Fix one row Hasse type `a` and one column jet type `k`.  Suppose
`j_1<j_2`, `m_1<m_2`, and the two concordant edges

```text
(j_1,a)--(m_1,k),  (j_2,a)--(m_2,k)
```

are supported.  Since the two rows have the same `a` and the two columns
have the same `k`, both crossed edges are supported as well.  Their costs
satisfy

```text
[j_1 m_1+j_2 m_2]-[j_1 m_2+j_2 m_1]
  =(j_2-j_1)(m_2-m_1)>0.                            (1.1)
```

Consequently a minimum-cost matching cannot contain a concordant pair
inside a fixed `(a,k)` channel.  This is the correct masked anti-Monge
exchange lemma.

The qualification "inside a fixed channel" is essential.  Swapping edges
of different Hasse types need not preserve support.  Therefore (1.1) alone
does not imply that the last four row blocks use only `m<=4`.

## 2. All-order support recurrence and the isolated order five

Let `G_n` be the bipartite support graph of `H_n mod 2`.  If `G_n` has a
perfect matching, shift every matched column `(m,k)` to `(m+4,k)`.  Lucas
periodicity gives

```text
b_a(m+4)=b_a(m) mod 2,                               (2.1)
```

so the shifted edges still match the first `n` row blocks.  The twelve
vacated columns with `0<=m<4` can be matched to the four new row blocks
`n<=j<n+4`.  This last `12 by 12` support matching depends only on
`n mod 4`; four explicit permutations are recorded and checked in the
companion script.

Hence

```text
G_n has a perfect matching  =>  G_(n+4) has one.       (2.2)
```

Explicit base matchings for `n=3,4,6,9` and (2.2) cover `n=3,4` and every
`n>=6`.  On the other hand, at `n=5` the four rows

```text
{(0,1),(0,2),(4,1),(4,2)}
```

have only the three neighbors

```text
{(1,0),(2,0),(3,0)}.
```

Thus `n=5` is the unique failure of structural support poisedness for
`n>=3`.  This gives an all-order explanation of why the special second
Smith page is needed only at order five.  It does not control determinant
parity, because different supported matchings of the same cost may cancel.

## 3. A strict counterexample to the proposed cost-only window

Set total order `N=10`, so the candidate initial order is

```text
mu_10=10*9*8/2+10+7=377.                             (3.1)
```

There is an explicit supported perfect matching of cost `377` whose last
four row blocks use the twelve columns

```text
{(m,k):0<=m<=2, 0<=k<=2}
 union {(3,2),(4,2),(5,2)}.                           (3.2)
```

In particular, a column at `m=5` occurs already at candidate cost.  The
full permutation is stored in the checker and every edge, column, and cost
is verified exactly.  Therefore the statement

```text
every supported matching at cost <= mu_N uses only m<=4
```

is false.  No ordinary Monge argument can establish the desired twenty
state reduction; parity cancellation must enter before that conclusion.

The obstruction persists after passing from individual permutations to
actual Laplace determinants.  Use the boundary state

```text
T={(3,1),(3,2),(5,2)}.                               (3.3)
```

The exact determinants over `F_2[q]` have

```text
ord B_T(6)=139,
ord C_T(6)=241,
ord(B_T C_T)=380=mu_10+3.                            (3.4)
```

Both initial coefficients are one.  Hence the state is a genuine nonzero
Laplace state, not merely a permutation which disappears internally.
Any finite-state transfer that retains cost excess `0,1,2,3` must include
an `m=5` state (or supply a proved quotient pairing that cancels it).
The twenty subsets of the six columns at `m=3,4` are therefore not closed
through excess three.

## 4. Corrected finite-state target

The next valid closure statement must be weaker than the old
`PeriodFourBoundaryClosure`:

```text
ExpandedBoundaryClosure(e):
  after a specified parity-preserving cancellation reduction, every
  nonzero Laplace state of excess <=e belongs to a fixed window W_e;
  transitions on these states close under n -> n+4.
```

The present result proves

```text
W_3 must contain m=5                                         (4.1)
```

unless the cancellation reduction is constructed first.  It does not yet
prove that `m<=5` suffices at every order, nor that any fixed `W_e` closes.
The appropriate next computation is to enumerate exact nonzero states for
one full residue cycle with `m=3,4,5`, retain their initial parity, and test
whether the shifted complements return to the same typed state set.

## 5. Status

```text
fixed-(a,k) masked anti-Monge exchange             PROVED ALL ORDER;
support recurrence G_n -> G_(n+4)                  PROVED ALL ORDER;
support perfect matching for n=3,4 and n>=6        PROVED ALL ORDER;
n=5 unique support obstruction for n>=3            PROVED;
cost-only exclusion to m<=4                        REFUTED AT N=10;
twenty-state closure through excess three           REFUTED;
necessary inclusion of an m=5 state at excess 3    PROVED;
expanded exact parity transfer                      OPEN;
BinaryDoubleHasseStrictness                         OPEN;
TwoPrimaryPrimitiveContent                         OPEN;
PBH                                                 NOT CLAIMED;
Schanuel                                            NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_support_recurrence_window_expansion.py
```

for the exact low-memory certificates.
