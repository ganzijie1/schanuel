# T4 p-denominator transfer height-budget audit

## 0. Outcome

The first prequotient obstruction forces a rational bypass to contain at
least one factor `1/2` in the 2-adic sense.  It does **not** imply that the
current `2/15` exponent margin is consumed.

The exact distinction is:

```text
one fixed p-denominator paid once:       logarithmic cost log p = N^(0+o(1));
the same denominator reused by one owner: still one cost;
L_N denominators composed without cancellation:
                                         cost L_N log p on one line;
the same composition on an R_N-dimensional scalar block:
                                         cost R_N L_N log p.             (0.1)
```

Only the denominator of the final same-object consumer enters the global
height ledger.  A local matrix entry with denominator `p` supplies a lower
bound of one on that owner; it supplies neither an accumulation theorem nor
an upper bound.

## 1. What the first obstruction actually proves

At

```text
(q,B,T,p)=(8,7,27,2),                                (1.1)
```

the next repaired relation matrix is invertible modulo two.  Hence every
integral terminal row on that prequotient is zero modulo two.  A nonzero
terminal transfer must leave the category of `Z_2`-integral maps.  If `D`
is the common denominator of such a rational transfer in primitive form,
then necessarily

```text
v_2(D)>=1.                                            (1.2)
```

This is a statement at one fixed finite tuple.  It does not prove

```text
v_2(D_N) grows with N,
the denominator occurs in every determinant direction,
or denominators at different levels multiply.         (1.3)
```

Thus the first example translates to a minimal finite owner cost `log 2`,
whose global `N`-exponent is zero.

## 2. Denominator-owner budget lemma

Let a primitive relation-conditioned section have base logarithmic height

```text
log H_N <= N^(a+o(1)),                                (2.1)
```

and Roy gain exponent `g>a`.  After the actual rational transfer, let
`D_N^cons` be the minimal integer clearing the final consumed object after
all same-object cancellations and primitive-content removal.  Write

```text
log D_N^cons <= N^(d+o(1)).                           (2.2)
```

Then clearing the denominator gives

```text
log H_N' <= N^(max(a,d)+o(1)),                        (2.3)
```

and the remaining exponent margin is

```text
g-max(a,d).                                           (2.4)
```

This is an upper-budget theorem.  The denominator of a displayed matrix is
not automatically `D_N^cons`: restriction to a marked line, exterior power,
kernel cancellation, and primitive content can change the owner.

For the current shared-owner determinant target,

```text
a=52/15,       g=54/15.                               (2.5)
```

Therefore:

```text
d<=52/15:       the full 2/15 exponent margin remains;
52/15<d<54/15: the margin is reduced to 54/15-d;
d>=54/15:      no strict power margin remains.         (2.6)
```

A fixed prime denominator, even a fixed power `p^c`, has `d=0` and is
absorbed.

## 3. Consumer type controls multiplicity

The same rational map can have different legitimate costs.

```text
consumer                              p-adic clearing valuation
one terminal cyclic line              kappa_N
coefficient sup-height, common denom   kappa_N
determinant with one rational row       kappa_N
scalar p^(-kappa_N) on rank R_N         R_N kappa_N
full torsion/covolume                   sum of all Smith valuations.       (3.1)
```

For example,

```text
diag(1/p,1,...,1)       has determinant denominator p,
(1/p) I_R               has determinant denominator p^R.                 (3.2)
```

Thus “there is at least one p-denominator” cannot be replaced by “pay one
factor p in every determinant direction.”  Conversely it is also invalid to
charge only one `p` when the actual consumer is the scalar full-rank map.

The owner record must state

```text
object key, consumer, kappa_N, rank multiplicity, composition multiplicity,
and whether primitive saturation cancels any factor.                     (3.3)
```

## 4. Once-paid versus accumulated layers

Suppose each local comparison has denominator dividing `p^c`.

If the comparisons are alternatives, parallel charts, or repeated uses of
one globally declared rational map, their common denominator is bounded by
`p^c`.  The cost is once-paid.  Merely having `L_N` occurrences does not
multiply the owner.

If the maps are composed sequentially, the naive bound is

```text
v_p(D_N^cons) <= sum_(j<=L_N) c_j.                    (4.1)
```

Equality is possible: composing multiplication by `1/p` exactly `L_N`
times gives denominator `p^L_N`.  Equality is not necessary, because
integral numerators, saturation, or a common global lift can cancel or
replace the product.  Hence a cumulative charge requires an explicit
composition path and a no-cancellation statement.

Assume for calibration that

```text
R_N=N^(37/15+o(1)),  L_N=N^(lambda+o(1)),             (4.2)
```

and every layer applies the scalar `1/p` independently on the full rank.
Then

```text
log D_N^cons=R_N L_N log p
              =N^(37/15+lambda+o(1)).                 (4.3)
```

Against (2.5):

```text
lambda<=1:       denominator remains on the 52/15 model-height scale;
1<lambda<17/15: it consumes part, but not all, of the 2/15 margin;
lambda>=17/15:  it reaches or exceeds the 54/15 Roy scale.                (4.4)
```

In particular, at `lambda=16/15` the remaining margin is `1/15`; at
`lambda=17/15` it is zero.

For a rank-one terminal consumer, remove the `37/15` term from (4.3).  Its
accumulation threshold is correspondingly much larger.  This is why the
terminal-line owner and determinant-line owner cannot be conflated.

## 5. Dependence on p

The preceding exponents assume fixed `p`.  The general charge is

```text
kappa_N log p.                                         (5.1)
```

If `p` is fixed, or grows at most polynomially in `N`, `log p=N^o(1)` and
does not change the power exponent.  If an argument selects primes with
`log p=N^(pi+o(1))`, then `pi` must be added to the exponent of the
multiplicity `kappa_N`.

The fixed tuple (1.1) says nothing about such prime growth.  An all-`N`
construction must declare the prime-selection rule before charging its
denominator.

## 6. Conditional transfer theorem

A p-denominator bypass preserves the current formal determinant margin if it
provides all of the following:

1. a rational prequotient correspondence producing the nonzero terminal row;
2. a final same-object primitive denominator owner `D_N^cons`;
3. `log D_N^cons=O(N^(52/15+o(1)))`;
4. proof that the same factor is not charged again as saturation, torsion,
   determinant, or local-height cost.

Under these conditions, adding the denominator changes constants but not the
`52/15` height exponent, so the formal `2/15` margin survives.  The first
obstruction proves only that condition 2 cannot have `v_2=0`; it proves none
of conditions 1, 3, or 4 uniformly.

Conversely, an explicit composition whose primitive determinant denominator
has exponent at least `54/15` destroys the strict margin.  Counting local
denominators without proving they survive in that final owner is not such a
counterexample.

## 7. Status

```text
FIRST_OBSTRUCTION_FORCES_V2_DENOMINATOR: TRUE
FIRST_OBSTRUCTION_GIVES_POSITIVE_N_EXPONENT: FALSE
ONE_FIXED_P_DENOMINATOR_EATS_2_OVER_15_MARGIN: FALSE
LOCAL_DENOMINATORS_NECESSARILY_ACCUMULATE: FALSE
FINAL_CONSUMER_DENOMINATOR_CONTROLS_HEIGHT: TRUE
FULLRANK_LAYER_THRESHOLD_FOR_MARGIN_LOSS: lambda>1
FULLRANK_LAYER_THRESHOLD_FOR_MARGIN_DEATH: lambda>=17/15
UNIFORM_SAME_OBJECT_DENOMINATOR_OWNER: OPEN
RATIONAL_PREQUOTIENT_TERMINAL_TRANSFER: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 8. Reproduction

Run:

```powershell
python computations/check_t4_pdenominator_transfer_height_budget.py
```

The checker recomputes only the first 27-dimensional obstruction and then
uses exact rational arithmetic for the budget and multiplicity examples.
