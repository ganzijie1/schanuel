# A corrected low-transcendence resultant object for two logarithms

## 1. Contradiction data

Put

```text
x=log 2, y=log 3.
```

Assume `trdeg_Q Q(x,y)=1`.  Let

```text
G(U,V) in Z[U,V]
```

be a primitive irreducible polynomial with `G(x,y)=0`.  This fixed algebraic
curve is the extra object supplied by the low-transcendence contradiction
hypothesis.

Let `P_N(Z,W)` be a Waldschmidt--Roy auxiliary polynomial and put

```text
Q_(m,n,k)(U,V)
 = (D^k P_N)(mU+nV, 2^m 3^n),
D=partial_Z+W partial_W.
```

For grid indices in the Roy range, its selected complex value is the small
jet

```text
Q_(m,n,k)(x,y)
 = (D^k P_N)(mx+ny,2^m3^n).
```

## 2. The global object

Define

```text
A_(m,n,k)(U)
 = Res_V(G(U,V), Q_(m,n,k)(U,V)) in Z[U].     (1)
```

After harmless clearing of the explicit rational/integer specialization
factors, (1) is an integer polynomial.  It is a corrected D1-EAAC object: it
uses the Roy-small family, the algebraic locus forced by the contradiction
hypothesis, and a finite algebraic norm over `Q(U)`.

## 3. Nonvanishing

Fix `n=1` and choose `m>=0` such that the univariate specialization

```text
R_(m,n,k)(Z)=(D^kP_N)(Z,2^m3^n)
```

is nonzero.  Such a choice is elementary for `k=0`: among
`m=0,...,deg_W P_N`, the distinct values `3*2^m` cannot all be roots of every
nonzero coefficient of `P_N` as a polynomial in `Z`.

If `A_(m,n,k)` were the zero polynomial, irreducibility of `G` would imply
that `G` divides `Q_(m,n,k)` in `Q[U,V]`.  In the function field of `G`, this
would give

```text
R_(m,n,k)(mU+nV)=0.
```

Hence `mU+nV` would be algebraic over `Q`.  At the selected embedding it is

```text
mx+ny=log(2^m3^n),
```

which is transcendental by Hermite--Lindemann because `2^m3 != 1`.  Therefore
`A_(m,n,k)` is nonzero.

This nonvanishing does not assume algebraic independence of `x,y`; it uses
only their known rational linear independence.

## 4. Archimedean upper bound

At the fixed value `U=x`, the resultant is, up to a fixed leading-coefficient
factor, the product

```text
product_(G(x,v)=0) Q_(m,n,k)(x,v),
```

with multiplicities.  One factor, corresponding to `v=y`, is Roy-small.  The
remaining finitely many branches depend on the fixed curve `G`; elementary
root and coefficient bounds control them by the coefficient height, both
bidegrees, the grid size, and derivative order.

For `k=0`, `n=1`, and the selected `m<=deg_W P_N`, the current parameter
tuple gives schematically

```text
log |A_(m,n,0)(x)|
 <= -N^1.3 + O_G(N^1.2 log N).                (2)
```

Thus the small Roy factor survives with a strict upper-bound margin.  Higher
jets require adding the derivative factorial and are not needed for this first
object.

## 5. Available lower bound and its deficit

The degree of `A_(m,n,0)` in `U` is

```text
O_G(deg_Z P_N)=O_G(N^1.2),
```

and its logarithmic height is at most `O_G(N^1.2 log N)` in the simple grid
choice.  Applying the Cijsouw--Feldman transcendence measure to
`A_(m,n,0)(log 2)` gives only

```text
log |A_(m,n,0)(x)|
 >= -O_G(N^3.6).                              (3)
```

Bounds (2) and (3) are compatible.  The object is logically correct, but the
known single-logarithm lower bound loses more than two powers of `N`.

## 6. Next exact target

The corrected quantitative problem is no longer to lower-bound every Roy
jet.  It is to improve the lower-bound side for the structured family of
resultants (1), using their common origin from one `P_N`, many grid indices,
and the fixed curve `G`.

A successful theorem could take one of these forms:

- a simultaneous norm/resultant lower bound that amortizes the quadratic
  polynomial-degree cost across many `(m,n,k)`;
- a determinant of several `A_(m,n,k)` with a nonzero confluent minor and
  height `o(N^1.3)` per small factor;
- a saturated quotient of the resultant family whose degree is subcritical;
- a curve-specific interpolation theorem using the fixed relation `G` and
  the exponential Jacobian.

The restriction `n=1` is essential for interpreting this as new
low-transcendence data.  On the pure axis `n=0`, the resultant degenerates to
a fixed power of a polynomial in `log 2` and does not use `G`; no improvement
over the unconditional one-logarithm baseline can be attributed to that
degenerate case.

This is the first concrete `A_N(P_N,K,V)` satisfying the corrected interface
in `EAJLB-INVALIDATION-AND-CORRECTED-TARGET.md`, although its present lower
bound is too weak to prove the two-logarithm case.

`ROY-PARAMETER-RESULTANT-BARRIER.md` shows that varying the Roy exponents does
not rescue an individual-resultant proof.  Any lower bound retaining a
`degree * logarithmic height` cost is supercritical throughout the complete
admissible parameter region.  The next theorem must have a maximum-like cost
or genuinely amortize degree across simultaneous small factors.
