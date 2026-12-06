# 744. Exact rational search finds a sixth-diagonal candidate

The degree-five theorem does not settle the all-degree Crum target.  As the
next structural diagnostic, this note searches the degree-six diagonal after
the certified 21-column base.

## 1. Why double precision is unusable here

The initially scaled double-precision determinants had logarithmic absolute
sizes near `-1100`.  Their reported signs changed across the grid and no one
of the `7!` orders survived.  This is below the reliable sign range of the
calculation, so it is not evidence of a zero or a failure of the ECT route.

`tools/search_reciprocal_ferrers_order.py` was improved to cache diagonal
subsets, but its double-precision output remains only a conditioning
diagnostic at this degree.

## 2. Exact sparse Euler recurrence

`tools/search_reciprocal_ferrers_order_exact.py` represents an Euler column
as integer coefficient maps.  If

```text
q_n=sum c_(a,b) x^a y^b,
```

then the corrected recurrence is generated without symbolic differentiation:

```text
c_(a,b)      -> (a-b)c_(a,b),
c_(a+1,b)    -> i c_(a,b),
c_(a,b+1)    -> -j c_(a,b).                                    (2.1)
```

At rational `(x,y)`, every matrix entry and determinant is then evaluated in
FLINT over `Q`.  There is no floating-point sign decision.  A subset dynamic
program checks only subsets that can extend a previously valid chain.

## 3. Surviving candidate

On both the `3 x 3` and `5 x 5` rational grids in the full safe rectangle,
the same complete order survives:

```text
(5,1), (6,0), (4,2), (2,4), (1,5), (0,6), (3,3).               (3.1)
```

At the first level, only `(3,3)`, `(4,2)`, and `(5,1)` have a constant exact
sign on the sampled rectangle.  The dynamic-program counts by subset size on
the `5 x 5` grid are

```text
3, 10, 26, 22, 15, 1, 1.                                      (3.2)
```

Thus the full chain is already highly constrained at its last two levels.

## 4. Boundary

This is an exact statement about finitely many rational points, not a
continuous-region certificate.  It selects the next candidate order and
disproves the apparent double-precision obstruction, but it does not prove
any sixth-diagonal Wronskian nonzero between grid points.  The next valid
steps are either:

1. derive the seven corrected prefix determinants and certify their mixed
   factors by exact Bernstein arithmetic; or
2. prove directly that the Crum-transformed family in Note 742 has the
   sign-regular pivot order (3.1).

The second route is the one capable of reaching arbitrary degree; the first
is a finite regression and source of structural data.

## Status

- `THEOREM`: the exact rational-grid dynamic program returns (3.1) on the
  stated `3 x 3` and `5 x 5` grids.
- `BARRIER`: degree-six double-precision determinant signs are numerically
  ill-conditioned and cannot support a nonvanishing claim.
- `TARGET`: turn (3.1) into a continuous sign certificate or derive it from
  an all-degree Crum/total-positivity theorem.

