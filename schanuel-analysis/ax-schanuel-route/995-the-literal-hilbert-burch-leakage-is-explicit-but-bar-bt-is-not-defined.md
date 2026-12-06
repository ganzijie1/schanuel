# Literal endpoint leakage from the banded resolution

## 1. The precise map determined by Notes 217--218

Put `x=us^2`, `y=av`, `a=y-x`, and `c=x+y`.  In the lower chart, Note 218
defines

```text
E=s partial_s-z partial_z+za,
D=s^(-1)partial_z+z partial_z-s^(-1)c-zc.                 (1.1)
```

Use radial divided powers `z^[n]=z^n/n!`, and write

```text
delta=s partial_s+2x partial_x.                            (1.2)
```

The second term in (1.2) records `x=us^2`; `y` is constant under angular
differentiation.  Direct normal ordering gives

```text
E(g z^[n])=(delta-n)g z^[n]+(n+1)ag z^[n+1],
D(g z^[n])=s^(-1)g z^[n-1]
            +(n-s^(-1)c)g z^[n]-(n+1)cg z^[n+1].          (1.3)
```

Therefore Notes 217--218 uniquely determine, for every quadratic entry
`P(E,D)` of the Hilbert--Burch matrix, the literal top leakage

```text
lambda_T(P)=(1-Pi_T)P(E,D)Pi_T
             restricted to g z^[T-1].                     (1.4)
```

This is the correct one-sided meaning of the boundary commutator.  On an
arbitrary two-sided series, `partial_z` does not commute with `Pi_T`; it
has an incoming term from `z^[T]`.  Formula (1.4) avoids that irrelevant
incoming tail because its source has already been truncated.

## 2. Closed formula including every lower raising-degree term

Write

```text
P=A E^2+B ED+C D^2+alpha E+beta D+gamma.                  (2.1)
```

There are exactly two leaking rows.  With `n=T-1`, they are

```text
[z^[T+1]] lambda_T(P)(g z^[T-1])
 =T(T+1)(A a^2-Bac+C c^2)g,                               (2.2)

[z^[T]] lambda_T(P)(g z^[T-1])
 =A T[2a delta(g)+delta(a)g-(2T-1)ag]
  +B T[a(n-s^(-1)c)g-delta(cg)+(n+1)cg]
  -C T c[(2n+1)-2s^(-1)c]g
  +T(alpha a-beta c)g.                                    (2.3)
```

Equation (2.2) is the maximal raising symbol.  Equation (2.3) is the
complete lower raising-degree correction; it contains the angular
derivatives, the `s^(-1)c` terms, and the linear and constant parts of the
affine Hilbert--Burch entries.  No asymptotic or associated-graded
replacement has been made.

The checker derives (2.2)--(2.3) a second time by literal operator
composition and verifies equality for every nonzero entry and several
angular/frequency monomials.

## 3. Exact small-rank Hilbert--Burch matrices

Set the homogenizing variable `t=1`, and denote the label variables by
`p,q` to avoid collision with the chart coordinate `s`.  Note 217 gives

```text
L=3:
[(1-p)(p+2q-9)]
[(q-5)(q-3)]                                                (3.1)

L=5:
[(1-p)(3p+2q-15),              20(p-1)^2/9]
[(q-9)(q-3),  -p^2/3-10pq/9+22p/3+10q/9+1]
[0,                                      (q-7)(q-5)]       (3.2)

L=7:
[(1-p)(5p+2q-21),                    28(p-1)^2/25, 0]
[(q-13)(q-3), -3p^2/5-14pq/25+142p/25+14q/25+73/25,
                                      (16/9)(p+1)(p-3)]
[0, (q-11)(q-5),
       -p^2/3-14pq/9+118p/9-8q^2/9+142q/9-113/3]
[0, 0,                                      (q-9)(q-7)].   (3.3)
```

Their coefficient-denominator least common multiples are respectively

```text
1, 9, 225.                                                  (3.4)
```

Substitution into (2.2)--(2.3) introduces only integer factors `T,T+1`
and differentiation.  Hence the rational denominators of the literal
leakage blocks divide the same common denominators.  More generally,
multiply a column identity in Note 217 by `(L-2h)^2`.  Its numerator is an
integer polynomial.  After dividing `G_h` by its integer content, Gauss's
lemma says that the quotient is integral; restoring the content introduces
at most one further polynomial-size factor in `L`.  Clearing the `O(L)`
columns by their individual polynomial-size factors gives the unconditional
coarse bound

```text
log denominator <= O(L log L).                             (3.5)
```

Thus the lower normal-ordering terms themselves do not create a
supercritical denominator.  They are sparse and arithmetically compatible
with an `O(L log L)` ledger.

## 4. Why this still does not define `bar b_T`

The notation `b_T` first appears in Note 225.  Notes 216--224 do not give
the following data needed to turn the explicit blocks (2.2)--(2.3) into
one matrix:

1. whether the cutoff in (1.4) is `T_L^--1`, `q_L^-`, or a shifted cutoff
   depending on the free-module summand;
2. the source embedding of the top radial rows after the native shifts
   `L-1,L+1` (and the mixed even shifts);
3. the four inclusion and projection matrices which remove the chart
   classes of Note 87;
4. the integral bases of the resulting two-dimensional conormal quotients;
5. the assembly map which combines the two leakage rows of each quadratic
   `H_ij` with the degree-`L-1` generator row into the claimed
   `A_0 tensor mu_epsilon` block.

The phrase “after the four already-modelled chart classes have been
removed” in Note 225 specifies a dimension, not a quotient morphism.
Different complements give matrices related by arbitrary triangular
changes, precisely the matrices whose height is under investigation.
Consequently there is no unique matrix called `bar b_T` recoverable from
the written definitions.

This is stronger than observing that a height proof is absent: the literal
quadratic leakage has now been computed, and the obstruction is localized
to five missing finite assembly/projection matrices.

## 5. Height verdict

The exact calculation gives the following split verdict.

### THEOREM 5.1 -- LITERAL LOCAL LEAKAGE HEIGHT

Every literal top-cutoff leakage block coming from the odd banded
Hilbert--Burch entries has two radial output rows, is given by
(2.2)--(2.3), and admits a common denominator of logarithmic height
`O(L log L)`.  This includes all lower raising-degree terms.

### OPEN ASSEMBLY STATEMENT

There is presently no defined `U_in,U_out`, and hence no proof or
disproof of an `O(L log L)` height bound for them.  Such a statement
becomes decidable once the five matrices in Section 4 are supplied.  The
local computation is favorable--it reveals no excessive denominator--but
it cannot bound the height of an unspecified choice of conormal
complements.

Run the exact reconstruction and verification with

```text
python tools/compute-literal-endpoint-leakage.py
```
