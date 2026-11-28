# A=1 selector: Common--Roy quantitative consumer interface

Date: 2026-11-26

## 1. Scope

The explicit pole-placement construction in
`A1-SELECTOR-EXPLICIT-RIGHT-INVERSE.md` gives, for the literal `A=1`
selector with `B+1` base nodes and one extra node,

```text
degree_U R_B <= B+1,
log ||R_B||_proj <= O(B^2 log(B+2))+Lambda_B,
Lambda_B=max(0,-log|det[1,D1,...,D^B 1]|).              (1.1)
```

This note attaches (1.1) to the current Common--Roy exponent tuple.  It does
not extend the theorem from `A=1` to the actual growing additive degree, and
it does not claim CRC-1.

## 2. Current exponent budget

The current tuple is

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),
B <= C N^t1.                                            (2.1)
```

If the remaining scalar estimate

```text
Lambda_B=O(B^2 log(B+2))                                (2.2)
```

is proved, then (1.1) and (2.1) give

```text
log ||R_B||_proj=O(N^(2t1) log N)
                =N^(6/5+o(1))=o(N^u),                  (2.3)
u-2t1=27/20-6/5=3/20>0.                                (2.4)
```

Thus the target determinant lower bound is quantitatively strong enough for
the current analytic halo: it leaves an exponent margin `3/20`.

By contrast, the presently unconditional denominator-clearing estimate is

```text
Lambda_B=O(B^4).
```

After (2.1), this costs

```text
O(N^(4t1))=O(N^(12/5)),                                 (2.5)
4t1-u=12/5-27/20=21/20>0.                               (2.6)
```

Therefore the unconditional certificate is not subcritical at the current
Common--Roy scale.  Qualitative right-unimodularity alone cannot be inserted
into the metric ledger.

## 3. Exact remaining scalar supplier

For the `A=1` branch, a sufficient missing supplier is

```text
|det[1,D1,...,D^B 1]| >= exp(-C B^2 log(B+2))            (3.1)
```

with an absolute constant `C`.  The conjectured closed product would imply
the sharper `Lambda_B=O(B^2)`, but (3.1), rather than the whole product, is
the actual consumer requirement.

The all-`B` strict-total-positivity argument proves only nonvanishing.  The
integer denominator certificate proves only the weaker `O(B^4)` estimate.
Neither result presently proves (3.1).

### Strided-orbit replacement

The consumer does not require consecutive nodes.  Choose an even stride
`L_B=O(log B)` and use nodes

```text
0,L_B,...,(B+1)L_B,
```

so the geometric ratio is `q_B=2^L_B` with
`sqrt(q_B)>=C(B+1)^4`.  The symmetric Toeplitz matrix is then a small
perturbation of a path adjacency matrix.  Uniform path gaps, endpoint
eigenvector bounds, and domination by the last coordinate of the geometric
input prove

```text
-log|det[1,D(q_B)1,...,D(q_B)^B 1]|
 =O(B^2 log(B+2)).                                     (3.2)
```

Since `(B+1)L_B=N^(3/5+o(1))<N^(33/50)`, these are still nodes from the
predeclared Common--Roy rectangle.  Thus the strided `A=1` scalar supplier,
raw-node restriction, and rational archimedean coefficient-norm bound are
unconditional.  Clearing common denominators multiplies both the integral
coefficient vector and its produced constant, so their projective
archimedean ratio is unchanged.  The absolute Weil height of the complete
Ackermann tuple may be much larger, but it is not the intrinsic finite
divisor.  The latter is the adjacent Smith/content invariant of the actual
integral endpoint and remains open.  See
`A1-STRIDED-ACKERMANN-FINITE-PLACE-SEPARATION.md`.  Equation (3.1) at the
original fixed ratio `q=2` remains open.

## 4. Why this does not close the general selector

The actual Common--Roy complex has a growing additive degree

```text
A asymp N^t0=N^(6/5)
```

and additional relation/jet scales.  The `A=1` theorem controls one slice of
that complex.  For `A=2`, the exact reduction is a quadratic block polynomial
matrix whose companion pencil is not yet proved left prime for every `B`;
right minimal indices and balanced height are also open.  No theorem here
allows iterating the `A=1` right inverse `A` times without paying an
uncontrolled condition-number or height loss.

Consequently the logical status is

```text
A=1 polynomial degree bound:                              CLOSED;
A=1 fixed-q height conditional on (3.1):                  CLOSED;
A=1 fixed-q scalar estimate (3.1):                        OPEN;
A=1 strided-orbit scalar determinant bound:                CLOSED;
A=1 strided rational archimedean certificate ratio:        CLOSED;
A=1 complete Ackermann absolute Weil height:               OPEN / NOT NEEDED;
actual integral endpoint finite Smith/content bound:       OPEN;
A=2 all-B left primeness and balanced height:              OPEN;
general growing-A distributed selector:                    OPEN;
augmented endpoint change / CRC-1 / Gate I / Schanuel:     OPEN.
```

## 5. Reproduction

Run

```powershell
python computations/check_a1_selector_commonroy_budget.py
```

The checker verifies the exact rational exponent comparisons and checks that
the theorem/open boundary agrees with the two source reports.
