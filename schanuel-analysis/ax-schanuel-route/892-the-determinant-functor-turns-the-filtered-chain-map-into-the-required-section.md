# The determinant functor turns the filtered chain map into the required section

## Status

- **THEOREM:** a generic-rank-one filtered chain map produces a canonical
  determinant-line section through its mapping cone; its nonvanishing is
  equivalent to generic exactness away from the residual line.
- **REDUCTION:** the remaining G2 construction can be stated as one filtered
  chain-map problem with explicit local and archimedean bounds.
- **TARGET:** construct this map for the actual Dwork/Katz Hermite complex.

## 1. Determinant-line mechanism

Let `P_(L,T)^bullet` be the Pade/Hermite bordered complex and
`R_(L,T)^bullet` the marked Cartan/companion receiver complex. Suppose there
is a morphism of perfect complexes

  f_(L,T): P_(L,T)^bullet -> R_(L,T)^bullet

which is an isomorphism on the generic fibre except for the prescribed
rank-one residual cohomology. The determinant functor gives a canonical
isomorphism

  det(Cone(f_(L,T))) ~= det(R_(L,T)) tensor det(P_(L,T))^(-1).  (1.1)

The ordered Pade boundary framing and the marked endpoint framing define a
section `s_(L,T)` of the right-hand line. Generic exactness of `f` on the
complementary graded pieces implies

  s_(L,T) != 0 in the generic fibre.                              (1.2)

No principal generator of `D_T/J_T` is used in this construction.

## 2. Filtered local normal form

At the selected DVR, require `f_(L,T)` to be filtered-unimodularly
equivalent to the marked block

  [ pi^a_T       1 ]
  [ 0       pi^b_T g_v ],

  a_T=T/3+O(1),  b_T=2T/3+O(1).                                 (2.1)

The determinant section from (1.1) then has high-quotient order

  b_T + ord_v(g_v),                                             (2.2)

while the unit upper-right entry preserves the boundary Yoneda class. This
is exactly the ideal-valued receiver of Notes 883--884, now obtained from a
chain map rather than postulated as a pushout.

## 3. Complex norm condition

At every complex embedding, require the induced map on the quotient row to
be the same `M_T U_L` frame as in Note 849, up to a bounded integral gauge.
The determinant section then has quotient norm

  log ||s_(L,T)||_sigma <= (1/2) T log q + O_m(L log L) + o(T). (3.1)

The key point is that (3.1) is a norm of the determinant-functor section,
not a norm of a separately chosen Smith generator. The source kernel is never
principalized, so its `T log q` height is absent.

## 4. Exact remaining construction

It is enough to construct `f_(L,T)` satisfying:

1. its boundary component is `Sigma_L -> beta_L` from Note 845;
2. its Airy component is `M_T U_L` from Note 849;
3. it is filtered-unimodularly the block (2.1) at the selected finite place;
4. its overlap gauges have height `O_m(L log L)`; and
5. its generic cone has only the residual rank-one cohomology.

Conditions 1--2 fix the candidate map; conditions 3--5 are the three
verifiable comparison statements needed for the final product formula.

