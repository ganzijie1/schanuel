# T4 compatible p-ordering minor and Monge audit

## 0. Outcome

The literal common-minor version of the compatible `p`-ordering lemma is
false in the half-rank range.  A balanced Pade minor also need not realize the
determinantal divisor, and real total positivity does not repair the mismatch.

The mixed Monge estimate remains consistent.  The viable replacement is a
deletion-coupled exchange theorem for two adjacent valuated matroids; it does
not require one minor to minimize two different determinantal ideals.

## 1. Determinantal ideals and horizontal improvement

Let `H_B(n)` be the degree `<n` confluent Hasse matrix on nodes
`0,...,B-1`, and put

```text
D_B(n)=min_S v_p(det H_B(n)[S]),                       (1.1)
```

where `S` ranges over all `n`-column bases.  This is the valuation of the
`n`-th determinantal divisor.  Define the improvement obtained by adjoining
node `B` by

```text
delta_B(n)=D_B(n)-D_(B+1)(n)>=0.                      (1.2)
```

Then the moving cyclic gain is exactly

```text
g_B(T)=delta_B(T+1)-delta_B(T).                       (1.3)
```

Thus the target is the Lipschitz estimate

```text
delta_B(T+1)-delta_B(T)
 <= v_p(floor(T/B)!/floor(T/(B+1))!)
    +ceil(log_p T).                                   (1.4)
```

## 2. The literal common-minor lemma is false

Suppose one `T`-column minor using only old-node columns were required to
realize both `D_B(T)` and `D_(B+1)(T)`.  Its determinant is unchanged when the
new endpoint columns are appended.  Therefore this assertion forces

```text
D_B(T)=D_(B+1)(T).                                    (2.1)
```

Exact Smith normal forms give the lexicographically first failure in the
search order `(q,B,T,p)` with `q<=8`, `B<=7`, and `p<=B`:

```text
(q,B,T,p)=(8,7,28,2),
D_7(28)=75, D_8(28)=74,
D_7(29)=86, D_8(29)=85.                              (2.2)
```

This is a half-rank boundary point because `8=2 ceil(28/7)`.  No literal
common old-column minor can realize either horizontal pair in (2.2).  Notice
that the mixed defect is nevertheless zero: both horizontal improvements
equal one.  Hence the common-minor assertion is strictly stronger than, and
not equivalent to, the desired Monge bound.

A positive-gain instance of the same incompatibility is

```text
(q,B,T,p)=(9,7,27,2),
(D_7(27),D_8(27),D_7(28),D_8(28))=(38,37,46,44),
delta_7(27)=1, delta_7(28)=2, g_7(27)=1.              (2.3)
```

## 3. Balanced Pade and total positivity do not select p-minima

Write `n=qd+k`, `0<=k<q`.  The balanced Pade columns consist of all `q`
jets at nodes `0,...,d-1` and the first `k` jets at node `d`.  Their determinant
has valuation

```text
q^2 sum_(1<=j<d) v_p(j!) + qk v_p(d!).                (3.1)
```

Already at the half-rank point

```text
(q,B,n,p)=(2,7,7,3)                                   (3.2)
```

the balanced columns

```text
(0,0),(0,1),(1,0),(1,1),(2,0),(2,1),(3,0)            (3.3)
```

have determinant `576` and valuation two.  Replacing only the last column by
`(3,1)` gives determinant `2112` and valuation one, which equals `D_7(7)`.
Both determinants are positive.  Consequently:

```text
- there is no real-sign cancellation to blame;
- a consecutive/balanced minor need not be p-adically minimal;
- real confluent total positivity does not order p-adic valuations;
- Neville elimination must be pivoted by p-adic content, not real position.
```

The obstruction is structural: `p`-ordering of nodes alone does not decide
how derivative orders should be distributed among those nodes.

## 4. Why four independent minima are insufficient

Computing the four numbers

```text
D_B(T), D_(B+1)(T), D_B(T+1), D_(B+1)(T+1)           (4.1)
```

by four Smith forms proves (1.3) numerically, but supplies no relation among
the four minimizing column bases.  Conversely, forcing all four minimizers
to share a fixed minor is disproved by (2.2).  The missing statement must
compare different minimizing bases through valuated basis exchange.

For an `n`-column basis `S`, write

```text
w_(B,n)(S)=v_p(det H_B(n)[S]).                        (4.2)
```

Appending endpoint columns enlarges the basis graph.  A path from an old
minimum basis to a new minimum basis has total valuation improvement
`delta_B(n)` when its exchanges are charged without repetition.  The problem
is to couple such paths for ranks `T` and `T+1`.

## 5. Viable replacement: deletion-coupled exchange lemma

The following statement is weaker than a common minor and exactly strong
enough for (1.4).

### Half-rank deletion-coupled valuated-exchange lemma

For `q>=2 ceil(T/B)`, choose minimum-basis exchange paths `P_T` and `P_(T+1)`
for the two Hasse valuated matroids before and after adjoining node `B`.
There is a choice of a deleted row pivot along `P_(T+1)` such that:

1. every exchange surviving deletion is paired with an exchange of `P_T`
   having the same valuation improvement;
2. the unpaired Newton exchanges are indexed by
   `floor(T/(B+1))<j<=floor(T/B)` and have total cost at most
   `v_p(floor(T/B)!/floor(T/(B+1))!)`;
3. there is at most one unpaired endpoint exchange, of cost at most
   `ceil(log_p T)`.

Subtracting the paired path costs gives (1.4).  This formulation permits the
rank-`T` and rank-`T+1` minimizers to be different and also permits the new
endpoint to replace an old derivative column, as required by (2.2)-(3.3).

An equivalent local formulation uses a basis-exchange diamond:

```text
rank T old  --endpoint exchange--> rank T new
    | delete/add one pivot                 |
    v                                      v
rank T+1 old --endpoint exchange--> rank T+1 new.     (5.1)
```

The lemma asks for a chain of such diamonds whose tropical Plucker slacks
cancel in pairs, except for the Newton interval and one boundary diamond.
Ordinary matroid exchange gives paths, but does not supply this quantitative
coupling.  Total positivity gives signs, but not the required `p`-adic slack
bound.

## 6. Status

Proved or disproved here:

```text
- the mixed defect identity (1.3);
- the literal common-minor lemma is false;
- balanced Pade minors need not realize D_B(n);
- positivity/Neville ordering alone does not imply p-minimality;
- all counterexample values above are exact integer Smith/determinant data.
```

Open:

```text
- the deletion-coupled valuated-exchange lemma;
- the general half-rank logarithmic gain estimate;
- Schanuel's conjecture.
```

The bounded lexicographic search in the checker only establishes the stated
minimal counterexample within its declared range.  It is not evidence promoted
to a proof of the replacement lemma.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_compatible_pordering_minor_monge.py
```

