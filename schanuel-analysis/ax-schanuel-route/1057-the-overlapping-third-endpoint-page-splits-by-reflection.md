# The overlapping third endpoint page splits by reflection

Status: an exact all-`s` reflection-block lemma, and characteristic-zero
certificates for the third clean page at every `L=3,...,8`.  This includes
the entire overlapping part `L=3,4,5,6` and the two support-separated
transition cases before the stable nineteen-jet model begins.  It does not
prove the third page uniformly for `L>=9`, or any later page.

## 1. Reflection survives endpoint overlap

For a Newton column and a target row put

```text
R(i,j,u,v)=(j,i,v,u),             rho(q,n)=(q,-n).
```

The integer-scaled Newton coefficient satisfies

```text
A(rho(q,n),R(c))=A((q,n),c).                         (1.1)
```

This follows directly from the coefficient formula.  Reflection sends
`e=i-j` to `-e`, interchanges the two Stirling indices `p,zeta`, and
interchanges `u,v`; the amplitude polynomial depends only on `|e|` and
`r=min(i,j)`.  Thus every summand on one side is the corresponding summand
on the other side.

Both the total-degree staircase and the filtration

```text
q0=min(i,j)+u+v<q
```

are invariant under `R`.  The old target prefix is invariant under `rho`.
This remains true when a positive endpoint fan has nonzero entries on the
negative endpoint rows.  Support separation is therefore unnecessary for
the following decomposition.

## 2. General reflection-block lemma

Let `C` be any finite `R`-stable source set, `Y0` any finite `rho`-stable
old target set, and add `m` nonzero target pairs

```text
(y_1,rho(y_1)),...,(y_m,rho(y_m)).                  (2.1)
```

Assume (1.1), over a field of characteristic different from two.  On every
nonfixed source orbit use `c+R(c)` and `c-R(c)`; use fixed columns only in
the plus block.  On every nonfixed target orbit use `y+rho(y)` and
`y-rho(y)`; fixed rows occur only in the plus block.  Then the augmented
matrix is block diagonal:

```text
A_aug  ~  A_aug^+ direct_sum A_aug^-.               (2.2)
```

The old matrix has the same decomposition.  Hence

```text
rank(A_aug)-rank(A_old)
 = [rank(A_aug^+)-rank(A_old^+)]
   +[rank(A_aug^-)-rank(A_old^-)].                  (2.3)
```

Each bracket is at most `m`.  Consequently the original `2m` new rows are
independent modulo all old rows if and only if the plus block and the minus
block each gain exactly `m` ranks.  This is a formal eigenspace statement;
it contains no numerical or generic-rank assumption.

On clean page `s`, the current rows are `2s` positive/negative pairs, so
the coupled `4s`-row problem is exactly two `2s`-row quotient problems.
This halves the overlap problem but does not by itself prove either block
has maximal rank.

## 3. The complete overlapping range for `s=3`

The third clean page is

```text
q=2L+4,
positive n=3L-3,...,3L+2,
negative n=-(3L+2),...,-(3L-3).                    (3.1)
```

It exists for `L>=3`.  Note 1054 proves support separation only for
`L>=2s+1=7`; therefore its complete overlap range is exactly

```text
L=3,4,5,6.                                         (3.2)
```

For each value in (3.2), retain every actual staircase column with
`q0<2L+4`, every old row with degree below `2L+4`, and the twelve rows
(3.1).  Apply (2.2).  Exact modular elimination gives:

| `L` | old rows | plus old to augmented | minus old to augmented |
|---:|---:|---:|---:|
| 3 | 148 | `79 -> 85` | `69 -> 75` |
| 4 | 228 | `120 -> 126` | `108 -> 114` |
| 5 | 324 | `169 -> 175` | `155 -> 161` |
| 6 | 436 | `226 -> 232` | `210 -> 216` |
| 7 | 564 | `291 -> 297` | `273 -> 279` |
| 8 | 708 | `364 -> 370` | `344 -> 350` |

Thus both parity blocks gain six ranks in every overlapping case and in the
two transition cases.  By (2.3), the original coupled page gains twelve
ranks.

These are characteristic-zero certificates, not probabilistic evidence:
the matrices have integer entries, and full row rank modulo `1000003`
exhibits a maximal minor not divisible by that prime.  The same integer
minor is therefore nonzero over `Q`.  No conclusion is inferred for an
untested value of `L` or a different page `s`.

The apparent request for `L=2` is outside the clean range because
`s=3>2L-2`.  Values `L=7,8` are no longer overlap cases; they belong to the
support-separated side, but the stable nineteen-jet shift begins only at
`L=9`.  The last two rows of the table are direct certificates for exactly
this finite transition and are not folded into the overlap statement (3.2).

## 4. What this changes in the two-parameter problem

The quadratic local memory versus linear `B=2L+1` obstruction is untouched.
However, endpoint overlap is no longer an additional entanglement between
positive and negative parity: reflection converts it canonically into two
independent quotient maps of half size.  A future two-parameter
triangularization may therefore work parity by parity.  It must still prove
the `2s` new rows in each parity block are independent for variable `s,L`;
the finite `s=3` certificates do not supply that theorem.

## 5. Verification

Run

```text
python tools/check-third-endpoint-reflection-blocks.py
```

The checker verifies source and target reflection closure, builds the two
eigenspace matrices from the exact centered Stirling--Newton coefficient,
and proves the four overlap rank jumps above modulo `1000003`.  To include
the slower transition certificates, run

```text
python tools/check-third-endpoint-reflection-blocks.py 3 4 5 6 7 8
```
