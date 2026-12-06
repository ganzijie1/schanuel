# Holomorphic symplectic geometry in the Schanuel route

## 1. Exact Lagrangian form of the exponential graph

On `C^{2n}` with coordinates `(z,w)` and holomorphic symplectic form

```text
omega=sum_i dz_i wedge dw_i,
```

the exponential graph

```text
Gamma_n={(z,w): w_i=exp(z_i)}
```

is holomorphic Lagrangian. Indeed, `dw_i=exp(z_i) dz_i` on the graph, so
`omega` restricts to zero. It is exact: for the primitive
`lambda=sum_i w_i dz_i`,

```text
lambda|Gamma=d(sum_i exp(z_i)).
```

Thus a minimal Schanuel counterexample can be reformulated as an isolated
exceptional intersection between an algebraic locus and an exact
holomorphic Lagrangian.

## 2. What this geometry can contribute

The useful invariant is the conormal/characteristic geometry of the
algebraic locus. At an isolated point, failure of the expected tangent
dimension is controlled by the intersection of its conormal space with the
linearized exponential graph, whose Hessian is
`diag(exp(z_1),...,exp(z_n))`.

This suggests a local programme:

1. attach a conic Lagrangian characteristic cycle to the minimal algebraic
   locus;
2. classify components invariant under the logarithmic lattice or forced by
   a subtorus;
3. show that any non-subtoric isolated component contributes nonzero local
   intersection multiplicity stable under an algebraic deformation;
4. feed that stable finite packet of branches into the arithmetic
   determinant step (`AMF`), rather than treating a single analytic germ.

The possible gain is finite branch control and deformation stability. This
is exactly the kind of input missing from the isolated-point bridge.

## 3. Hard limitation

Symplectic or Floer intersection theory by itself has no height, denominator,
or field-of-definition measurement. It can count or constrain intersections
but cannot distinguish a rational period from an irrational one. Therefore
it cannot prove Schanuel, or even the irrationality of `log 2 log 3`, without
an arithmetic comparison theorem.

The correct division of labour is:

```text
holomorphic symplectic geometry -> finite/stable branch packet;
arithmetic holonomy or heights  -> nonzero determinant lower bound;
capacity/collision estimate     -> incompatible analytic upper bound.
```

## 4. Product logarithms and mixed Tate geometry

For `log 2 log 3`, the more direct geometric avatar is the tensor product of
the two Kummer extensions associated with `2` and `3`. The product is a
weight-two mixed-Tate period and can also be written, by the shuffle law, as
a sum of length-two iterated integrals.

The theorem of Huber--Wuestholz controls linear relations among periods of
1-motives and recovers the Baker-type theory of individual logarithms. The
tensor product producing `log 2 log 3` is not itself a 1-motive, so that
theorem does not settle its irrationality. A proof here would require a
faithful period statement for this specific tensor category, or an effective
arithmetic-holonomy substitute.

## 5. Concrete target

### TARGET LAG-AMF

Construct, from an isolated minimal counterexample, a finite monodromy-stable
packet of Lagrangian branches whose local intersection determinant:

- is invariant under algebraic deformation of the ambient locus;
- has coefficients in the same finitely generated field as the locus;
- is nonzero exactly when no rational subtorus explains the intersection.

This target is useful only if the resulting determinant admits a height or
denominator lower bound. Establishing local intersection multiplicity alone
does not cross the arithmetic gap.