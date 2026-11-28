# Origin-jet adjacent quotient: explicit splitting and height audit

Date: 2026-11-28

## 0. Verdict

Let

```text
F_T=ker_Z J_T,
J_T(P)=((D^kP)(0,1))_(0<=k<T),
D=partial_Z+W partial_W.
```

The boundary-box inverse from `ORIGIN-JET-BLOCK-SPLITTING-THEOREM.md`
does give a simultaneous rational splitting of the adjacent quotient

```text
J_[T,T+q):F_T/F_(T+q) -> Q^q.                       (0.1)
```

Indeed, apply the complete Hasse--Hermite inverse for `J_(T+q)` to the
target `(0_T,y,0)`.  After one common denominator it lies in `F_T` and has
the prescribed next `q` jets.  Passing from divided powers to the literal
ordinary-monomial lattice costs only one extra factor `(m-1)!`, where

```text
b=B+1,       m=ceil((T+q)/b).                        (0.2)
```

This closes the algebraic existence of a common-denominator adjacent right
inverse.  It does **not** close the active integer-height inequality.  The
available inverse has

```text
log denominator + log operator norm
    =O((T+q+B)log(T+q+B)).                           (0.3)
```

At the active scale

```text
T=N^(27/20+o(1)),       B,q=N^(3/5+o(1)),            (0.4)
```

this is `N^(27/20+o(1))`, whereas the required individual short-lift
allowance is `N^(1+o(1))`.  Thus the explicit splitting is too expensive by
a power `N^(7/20)` in logarithmic height.  It is an upper bound, not a
counterexample to the existence of a better redundancy-sensitive splitting.

The integral map in (0.1) is also generally not surjective before Smith
normalization.  Its cokernel order is exactly the adjacent determinantal
divisor ratio

```text
[Z^q:J_[T,T+q)(F_T)]
  =Delta_(T+q)(J_(T+q))/Delta_T(J_T).                (0.5)
```

Small literal examples already have nonunit Smith factors.  Consequently
the correct target is a short basis of the primitive image lattice, not a
unit integral right inverse.

Finally, this result is distinct from `TruncatedLogTailSurjectivity`.
That conjecture concerns the boundary-polynomial map

```text
E_q:F_(T+q) -> Poly_(<B).                            (0.6)
```

The map (0.1) vanishes identically on `F_(T+q)`.  Therefore its splitting
contains no rank information about (0.6).

```text
ADJACENT_RATIONAL_RIGHT_INVERSE:                    PROVED
COMMON_DENOMINATOR_ON_DIVIDED_POWER_LATTICE:        PROVED
ORDINARY_MONOMIAL_CLEARING_FACTOR:                  (m-1)!
ADJACENT_IMAGE_INDEX_FORMULA:                       PROVED
UNIT_INTEGRAL_RIGHT_INVERSE_IN_GENERAL:             FALSE
EXPLICIT_SPLITTING_ACTIVE_LOG_HEIGHT_EXPONENT:      27/20
REQUIRED_INDIVIDUAL_LOG_HEIGHT_EXPONENT:            1
EXPLICIT_SPLITTING_CLOSES_ACTIVE_HEIGHT_GATE:       FALSE
ACTIVE_REDUNDANCY_SENSITIVE_SMALL_SPLITTING:         OPEN
IMPLIES_TRUNCATED_LOG_TAIL_SURJECTIVITY:             FALSE
SCHANUEL_PROVED:                                    FALSE
```

## 1. Relative use of the boundary-box inverse

Put `n=mb`, with `m` as in (0.2), and use the divided-power boundary box

```text
E=span_Z{Z^i/i! W^j:0<=i<m, 0<=j<B+1}.
```

Its complete `n` by `n` jet matrix is

```text
H[k,(j,i)]=binom(k,i)j^(k-i),       0<=k<n.          (1.1)
```

For

```text
D_(b,m)=((b-1)!)^m lcm(1,...,b-1)^(m-1),            (1.2)
```

the cardinal Hermite formula proves `D_(b,m)H^(-1)` integral.  Given
`y in Z^q`, pad it to

```text
v=(0,...,0,y_0,...,y_(q-1),0,...,0) in Z^n,          (1.3)
```

where the nonzero block occupies rows `T,...,T+q-1`, and put

```text
x=D_(b,m)H^(-1)v.                                    (1.4)
```

Then `x` is integral in the divided-power coordinates and

```text
J_T(x)=0,       J_[T,T+q)(x)=D_(b,m)y.               (1.5)
```

One matrix inverse therefore splits all `q` adjacent directions with one
common denominator.  No iteration of `q` scalar inverses is involved.

## 2. Return to the ordinary coefficient lattice

An integral divided-power coordinate `x_(j,i)` is the ordinary coefficient
`x_(j,i)/i!`.  Since `i<m`, multiplication by

```text
L_m=lcm(0!,1!,..., (m-1)!)=(m-1)!                   (2.1)
```

makes every ordinary coefficient integral.  Hence the literal polynomial

```text
P_x=sum_(j,i) L_m x_(j,i)/i! Z^iW^j                 (2.2)
```

satisfies

```text
J_T(P_x)=0,       J_[T,T+q)(P_x)=L_mD_(b,m)y.        (2.3)
```

The added conversion cost is

```text
log L_m=O(m log(m+1))
       =O(((T+q)/B)log(T+q+2)),                      (2.4)
```

which is smaller than (0.3) in the active rectangle.  Thus the distinction
between divided and ordinary powers is necessary but is not the active
power loss.

## 3. Exact adjacent Smith index

Let `Delta_r(J_r)` denote the gcd of the maximal minors of the full-row-rank
integer matrix `J_r`.  The saturated exact sequence

```text
0 -> F_(T+q) -> F_T -> J_[T,T+q)(F_T) -> 0           (3.1)
```

and Smith normal form give

```text
product Smith(J_[T,T+q)|F_T)
   =Delta_(T+q)(J_(T+q))/Delta_T(J_T).               (3.2)
```

Equivalently, (3.2) follows by putting `J_T` in Smith form, splitting its
saturated kernel, and taking the remaining `q` rows.  The quotient on the
right is an integer because adjoining rows refines the same column lattice.

For example, the literal ordinary-jet packets give

```text
(A,B,T,q)=(2,2,4,2):  Smith=[2,2],
(A,B,T,q)=(3,4,8,3):  Smith=[16,48,48].              (3.3)
```

Thus an assertion that every `y in Z^q` has an integral preimage is false.
After replacing `Z^q` by its primitive image lattice, the open issue is the
Archimedean height of an adapted lift, not its rational existence.

## 4. Budget comparison and remaining theorem

The cardinal Hermite inverse used above has coefficient norm bounded by
`exp(O(n log(n+2)))`; equations (1.2) and (2.4) have the same or smaller
order.  Since `n=T+q+O(B)`, the complete literal bound is (0.3).

Substitution of (0.4) gives

```text
log height <=N^(27/20+o(1)).                         (4.1)
```

The needed Roy-short basis must instead have every selected representative
of logarithmic height at most `N^(1+o(1))`.  Average Bombieri--Vaaler bounds
can reach exponent `9/10`, but do not control the final minima of this
specific adjacent quotient.  The exact remaining statement is therefore:

```text
ActiveAdjacentPrimitiveSmallSplitting:
  after Smith-normalizing J_[T,T+q)(F_T), construct q independent lifts
  of coefficient height exp(N^(1+o(1))) using the full A-by-B redundancy.
                                                                  (4.2)
```

The boundary-box inverse proves (4.2) with `27/20` in place of `1`; it does
not prove (4.2), and the present audit finds no active-rectangle lower bound
that refutes (4.2).

## 5. Separation from the truncated-log tail

For `P in F_(T+q)`, all rows in (0.1) are zero by definition.  The boundary
map `E_q(P)` instead records coefficients created by truncating and returning
the translated packet; it can be nonzero on the same deeper kernel.  Hence

```text
relative jet splitting:       F_T/F_(T+q) -> Q^q,
truncated-log tail:           F_(T+q) -> Poly_(<B)                  (5.1)
```

have complementary source behavior.  A proof of the first cannot be cited
as `TruncatedLogTailSurjectivity`, nor conversely.

## 6. Reproduction

Run

```powershell
python computations/check_t4_origin_jet_adjacent_quotient_height.py
```

The checker verifies the padded inverse identity in both divided and
ordinary coordinates, the exact adjacent determinantal-divisor ratio, the
nonunit examples (3.3), and the active exponent comparison.
