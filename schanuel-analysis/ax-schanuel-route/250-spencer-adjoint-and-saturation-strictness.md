# Spencer adjoints and the last saturation-strictness problem

## 1. A first-order arithmetic frame

After removing the fixed frame and normal divisors of notes 243 and 248,
choose a rational differential frame

```text
delta_0=D, delta_1,...,delta_(d),                           (1.1)
```

where `D` is the active radial/toric direction and the remaining fields
are tangent to `X`. Their brackets and divergences have fixed rational
coefficients:

```text
[delta_i,delta_j]=sum_k c_(ij)^k delta_k,
delta_i^*=-delta_i-div(delta_i).                            (1.2)
```

All poles in (1.2) lie on one fixed divisor. In the Noether module of
note 249, multiplication by every `c_(ij)^k` and `div(delta_i)` is a
fixed-band map of fixed arithmetic height.

## 2. Filtered Spencer self-duality

Let `U(delta)` be the filtered enveloping algebra of the frame. Its
Spencer complex has terms

```text
Sp^j=U(delta) tensor wedge^j <delta_0,...,delta_d>,          (2.1)
```

and differential formed from right multiplication by the `delta_i` and
the brackets (1.2). The principal symbol is the Koszul complex on the
frequency variables. Formal adjunction and exterior complement define a
chain isomorphism, up to the fixed dualizing line,

```text
Sp^bullet -> Hom(Sp^(d+1-bullet),omega_X).                  (2.2)
```

### THEOREM 2.1 -- THE ADJOINT MAP IS BOUNDED-BAND

In PBW order, the differential and the chain map (2.2) change each
component of the multi-filtration by at most one. Their matrix entries
are fixed Noether multiplication maps and signs. After truncating tangent
orders at the Laurent/degree scale `V` and active normal order at `T`, one
column of the lifted adjoint map has logarithmic height

```text
O_X(V log(V+2)+T).                                         (2.3)
```

### Proof

The Spencer differential is first order by definition. Its lower-symbol
terms are exactly the brackets in (1.2), and formal adjunction adds only
the fixed divergence terms. Hence every edge of the PBW dependency graph
changes one order by one and has fixed coefficient height in the Noether
lattice.

Any directed path across the truncated box has length `O_X(V+T)`. The
number of paths may be exponential in that length, but its logarithm is
still `O_X(V+T)`. Tensor divided-power changes of basis add the standard
`O_X(V log(V+2))` factorial bound. The normal invariant gauge is `O_X(T)`
by note 241. Combining these estimates with Theorem 1.1 of note 249 gives
(2.3). QED.

The use of the uncollapsed first-order Spencer complex is essential.
Expanding `D^q` first would display large binomial matrices and conceal
the path-length bound.

## 3. Truncation and the terminal boundary

Reflection of active normal order

```text
q <-> T-1-q                                                (3.1)
```

turns (2.2) into the anti-diagonal socle pairing of note 248. Reflection
of the tangent PBW box is the tensor reverse-pivot comparison of note
237. The only unpaired normal boundary is the terminal socle; the anchor
flag attaches there. Its rank-two Jacobi comparison has height
`O(log(S+1)+V log(V+2))` by notes 193 and 221--225.

Thus the unsaturated truncated Spencer model has exactly the filtered
Noether--Gorenstein chain map requested in note 249, with the desired
columnwise height.

## 4. Why saturation is still a separate issue

The actual pointed line is defined from

```text
Sat(im(J_T^*)+<ell_0,...,ell_S>),                           (4.1)
```

not from the unsaturated Spencer presentation. Passing from a complex to
the saturation of its image is not an exact functor and need not commute
with a chosen filtered chain homotopy. Localizing at height-one primes
proves primitive duality by note 248, while note 245 controls the total
determinant, but neither result selects a globally bounded lift of the
saturated pivot.

### TARGET 4.1 -- ACYCLIC UNIT-PIVOT STRICTNESS

Order the Noether/PBW basis so that the actual truncated Spencer matrix,
including boundary and anchor rows, has an acyclic pivot graph with:

1. unit diagonal pivots after the explicit fixed divisors;
2. directed path length `O_X(V+T+log(S+1))`; and
3. nonpivot terminal block equal to the Jacobi block already controlled
   in notes 193 and 221--225.

Equivalently, prove that saturation of the row image can be performed by
the bounded-band elimination dictated by this graph, without a global
dense pivot operation.

### REDUCTION 4.2

Target 4.1 implies Target 4.1 of note 249 and hence the bounded global
opposite-pivot theorem of note 248.

### Proof

Unit-pivot elimination preserves the saturated lattice at every step.
Acyclicity expresses the opposite terminal vector as a sum over directed
paths. The path-length and coefficient estimates in Theorem 2.1 bound
this vector by (2.3), while the one terminal Jacobi block adds only its
known slope. The resulting vector is the primitive opposite quotient by
Theorem 1.1 of note 248. QED.

## 5. Exact status

Formal Spencer self-duality supplies the required bounded-band candidate
chain map; the global cohomology and archimedean column costs are under
control. What remains is not another analytic estimate or a general
Arakelov slope theorem. It is the combinatorial-algebraic strictness of
the saturated row image under the proposed unit-pivot order.

The arity-two checkerboard arguments in notes 224--225 establish this
strictness in their explicit grid. The higher-arity Noether/PBW pivot
graph has not yet been proved acyclic with the stated terminal block, so
the full Schanuel conclusion is not claimed here.
