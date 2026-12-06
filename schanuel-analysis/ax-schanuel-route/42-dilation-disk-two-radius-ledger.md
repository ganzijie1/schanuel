# A two-radius ledger for integer dilation centers

## 1. Exact disk interpolation bound

Let `f` be holomorphic on `|z|<R`, continuous on the boundary, and suppose
that it vanishes to order at least `T` at each integer

```
1,2,...,N,       R>N.
```

The disk Blaschke factor for a zero at `k` has modulus `k/R` at the origin.
After dividing by all factors and applying the maximum principle,

### THEOREM 1.1 (integer-center two-radius bound)

```
log |f(0)|
 <= log ||f||_(|z|=R)
    +T(log(N!)-N log R).
```

For `R=alpha N`, `alpha>1`, Stirling gives

```
T(log(N!)-N log(alpha N))
 =-TN(1+log alpha)+O(T log N).
```

This is a genuine multicenter term. Unlike one-radius Taylor smallness, its
leading constant grows with the number of separated centers.

## 2. Competition with exponential type

Suppose an exponential-polynomial auxiliary function satisfies

```
log ||f||_(|z|=R)
 <= H+D log(R+1)+tau R,
```

where `tau` is its complex exponential type and `H` is its coefficient
height contribution. Substitution of `R=alpha N` yields

```
log |f(0)|
 <= H+D log(alpha N+1)
    -N(T(1+log alpha)-tau alpha)
    +O(T log N).
```

Define

```
S(alpha)=T(1+log alpha)-tau alpha.
```

### THEOREM 2.1 (optimized strictness threshold)

For `alpha>=1`:

```
max S(alpha) =
  T-tau,              if tau>=T, attained at alpha=1;
  T log(T/tau),       if 0<tau<T, attained at alpha=T/tau.
```

Because the disk must strictly contain the last center, the first case has
no positive surplus. A positive optimized main term exists exactly when

```
tau<T.
```

Thus the analytic problem has a sharp formulation: jet multiplicity per
integer center must exceed the exponential type per unit spacing after all
coordinate and line-bundle normalizations.

## 3. Application to the exponential leaf

Along the rationally anchored one-parameter subleaf

```
t |-> (t c_1,...,t c_m, exp(t c_1),...,exp(t c_m)),
```

a Laurent-polynomial section restricts to

```
f(t)=sum_nu P_nu(t c) exp(t nu dot c).
```

For a symmetric frequency set `S`, a safe type is

```
tau_S(c)=max_(nu in S) |nu dot c|,
```

plus the polynomial coefficient contribution. The integer points `t=k`
are exactly scalar dilations of the exceptional point.

Consequently a viable auxiliary determinant must arrange

```
controlled jet order T at k=1,...,N
          with
tau_S(c)<T
```

after normalization. Merely increasing the Laurent degree increases
`tau_S(c)` and does not help unless the defect supplies more independent
vanishing constraints than frequency width.

## 4. Nonvanishing compatibility

Note 26 says a nonzero exponential polynomial with `B` frequencies and
polynomial degree `D` cannot have initial vanishing order exceeding

```
B(D+1)-1.
```

For a single function, demanding order `T` at `N` centers also gives the
elementary zero-count pressure

```
NT <= available analytic complexity.
```

The determinant construction must therefore distribute the constraints
across a growing section space. It cannot ask one fixed low-type function
to have arbitrarily many high-order zeros.

## 5. TARGET DEFECT-ZERO-DENSITY

From the defect-one equations of `W`, construct a rectangular space of
Laurent-polynomial sections and a nonzero determinant such that:

1. the determinant has effective jet multiplicity `T_N` at the scalar or
   coordinatewise dilation centers;
2. its normalized exponential type `tau_N` satisfies
   `limsup tau_N/T_N<1`;
3. coefficient height, factorial-free jet normalization, node separation,
   and the critical excess-line dilation baseline are `o(N T_N)` or have
   explicitly smaller leading constants;
4. the zero estimate certifies nonvanishing after quotienting the ideal of
   `W` and all torus collisions;
5. the construction treats unit-circle coordinates through a collective
   product estimate rather than an assumed irrationality measure.

If clauses 1--4 hold, Theorem 2.1 supplies the missing strict
archimedean term. The unresolved algebraic task is now to turn the single
dimension defect into a zero-density surplus `T_N-tau_N>0`.

## 6. Boundary

This calculation does not prove that such sections exist. It proves the
exact analytic inequality they must satisfy and shows why a two-radius
packet can, in principle, break the critical equality that defeated local
Taylor approximation and bare dilation.
