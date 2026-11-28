# Algebraic-resultant anchoring barrier

## Polynomial and exponential transversality are different

For a depth-one certificate

```text
F_1(X,Y)=...=F_l(X,Y)=0,
det(partial_Xj F_i + Y_j partial_Yj F_i)(xi,eta) != 0,
eta=exp(xi),
```

the determinant is the derivative after restricting to the exponential graph.
It does not say that the polynomial scheme `V(F)` is zero-dimensional.  There
are `l` equations in `2l` polynomial coordinates, so the expected algebraic
dimension is `l`.

Accordingly, the quotient

```text
Q[X_1,...,X_l,Y_1,...,Y_l]/(F_1,...,F_l)
```

is generally not a finite `Q`-algebra.  It has no field norm to `Q` that could
turn evaluation at the selected intersection with the exponential graph into
an algebraic number.

## The mandatory test makes the obstruction exact

For `(log 2,log 3)` the certificate is

```text
F_1=Y_1-2, F_2=Y_2-3.
```

Its polynomial quotient is exactly

```text
Q[X_1,X_2,Y_1,Y_2]/(F_1,F_2) = Q[X_1,X_2].
```

The exponential Jacobian is nevertheless `6`.  Thus even perfect
exponential transversality leaves both additive coordinates algebraically
free.  A norm, trace, or resultant formed solely from the polynomial
certificate cannot distinguish `(log 2,log 3)` from any other point of the
plane `Y=(2,3)`.

Adding a Roy polynomial `P` does not repair this generically.  Its evaluation
remains a polynomial in the free `X` coordinates; unless enough independent
algebraic equations are added to make those coordinates algebraic, a
polynomial resultant does not produce a nonzero algebraic scalar to which an
ordinary product formula applies.  Adding those missing equations by assuming
an algebraic relation is not uniform and, in the two-logarithm case, leaves at
least a positive-dimensional algebraic locus for a single relation.

## Consequence for the anchored interface

`AnchoredCertificatePropagation` cannot be built from the following data
alone:

1. the polynomial ideal `(F_1,...,F_l)`;
2. its ordinary algebraic Jacobian data;
3. finite polynomial norms or resultants inside `V(F)`;
4. the numerical fact that the exponential Jacobian at `(xi,eta)` is nonzero.

A valid discrete object must encode the exponential graph itself.  Possible
languages include an exponential-polynomial resultant, a difference or
differential module with arithmetic integral structure, a monodromy/period
extension, or a quantitative transcendence measure.  Merely renaming an
ordinary polynomial resultant as an exponential resultant does not supply the
missing global height bound.

## Low-degree ladder

The two-logarithm specialization exposes the arithmetic ladder clearly.  On a
grid point, `W` is algebraic and

```text
P(Z,W) = sum_j p_j(W) Z^j
```

becomes a polynomial in a logarithm of an algebraic number.

- `deg_Z=0`: ordinary Liouville/product-formula estimates apply;
- `deg_Z=1`: linear forms in logarithms are controlled by Baker theory;
- unrestricted growing `deg_Z`: one needs a polynomial transcendence measure
  for logarithms, whose known degree-height cost is much larger than the Roy
  target.

The next note, `TWO-LOG-AXIS-TRANSCENDENCE-BASELINE.md`, quantifies this last
statement for the current parameter tuple.
