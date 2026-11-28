# T4 six-term TSym-to-production-Hasse vector bridge

## 0. Verdict

The abstract rank-`h+1` Hasse dual of the eta theta packet and the already
constructed production-Hasse prefix have the same integral coefficient
lattice.  For a homogeneous form

```text
F(U,V)=sum_(i=0)^h a_i U^(h-i)V^i,
```

dehomogenization gives

```text
f(T)=F(1,T)=sum_(i=0)^h a_i T^i.                       (0.1)
```

Thus the divided coefficient functionals on `TSym^h(Z^2)` are literally the
coefficient functionals of the degree-at-most-`h` production polynomial.
At the existing production node `T=3`, the full Hasse vector is

```text
J_h(F)=(partial_T^[k] f(3))_(0<=k<=h),
J_h[k,i]=binom(i,k)3^(i-k).                            (0.2)
```

The matrix in (0.2) is upper unitriangular, with integral inverse obtained by
replacing `3` by `-3`.  Consequently, for the eta first-layer matrix

```text
C=[[-16,8],[3,9]],
```

the composite vector endpoint has rank `h+1` and exact Smith factors

```text
SNF(J_h TSym^h(C))=(1,168,168^2,...,168^h).            (0.3)
```

This closes the missing **integral algebraic vector endpoint** and adds no
binomial, Vandermonde or factorial index.  It does not yet prove that this
endpoint is attached to the same selected Roy polynomial.  The current
production-Hasse audit still lacks the evaluation-preserving based map from
the eta filtered variation to the literal relation-descended endpoint, the
arbitrary-relation Hasse totalization, and a determinant smallness theorem on
the same `h+1` rows and columns.

## 1. Exact lattice identification

Let `L=Z x+Z y`.  In the orbit-sum basis `gamma_i` of `TSym^h(L)`, the
perfect integral dual is the ordinary monomial basis

```text
U^(h-i)V^i in Sym^h(L^*).
```

Equation (0.1) merely chooses the affine chart `U=1`; it sends this ordered
dual basis to `(1,T,...,T^h)` without a basis change.  No comparison between
`TSym` invariants and polynomial coinvariants occurs here.  In particular,
the index `product_i binom(h,i)` from the polarized self-duality is absent.

The Taylor identity

```text
f(T+3)=sum_(k=0)^h partial_T^[k]f(3) T^k
```

shows that (0.2) is the translation operator.  Translation by `-3` is its
integral inverse, so

```text
det J_h=1,             SNF(J_h)=(1,...,1).             (1.1)
```

Left multiplication by `J_h` therefore preserves every Smith factor of the
theta action and proves (0.3).

## 2. Relation to the existing production prefix

The production-Hasse endpoint previously used target labels `E_i` and rows

```text
C_r[k,i]=binom(i,k)3^(i-k),       0<=k,i<r.
```

Taking `r=h+1` makes this matrix exactly `J_h`.  Hence the needed vector
consumer is not a new linear-algebra object: it is the full selected prefix
already present in the production correspondence.  The scalar evaluation at
`T=3` is its zeroth row, and the constant coordinate is retained by the
primitive projection

```text
(J_h(F)) -> partial_T^[0]f(3)=f(3).                    (2.1)
```

This projection has rank one.  It proves that the vector endpoint contains
the old scalar evaluation as a labelled quotient; it does not prove that a
nonzero top exterior class survives after that scalar projection.

## 3. What remains unproved

There are now three distinct levels of attachment:

```text
abstract eta Hasse dual:                 CLOSED;
integral production-Hasse vector model: CLOSED by (0.1)--(0.3);
same selected Roy object and estimates: OPEN.
```

The last line requires one based map on the complete object key which proves:

1. the `h+1` rows in (0.2) are Hasse derivatives of the same holomorphic
   Roy-small function, not only abstract coefficient rows;
2. the eta `TSym^h` packet maps to the literal production labels before
   relation descent, including its lower filtered pieces;
3. the mixed production/relation Hasse identity survives every signed
   Koszul/Spencer face and saturation;
4. the resulting `h+1` by `h+1` determinant is nonzero and small enough on
   the selected auxiliary columns; and
5. the primitive scalar quotient (2.1) retains the distinguished nonzero
   Common--Roy class.

The first-layer Smith cost remains

```text
168^(h(h+1)/2),
```

with exponent `33/25`, below the current `27/20` budget by `3/100`.  No new
return cost is introduced by the vector Hasse translation itself.

## 4. Gate boundary

```text
TSYM_TO_PRODUCTION_COEFFICIENT_LATTICE:      PROVED INTEGRAL
SINGLE_NODE_VECTOR_HASSE_MATRIX:             UNIMODULAR
VECTOR_ENDPOINT_RANK:                        h+1
VECTOR_ENDPOINT_SMITH:                       (168^i)_(i=0..h)
SCALAR_ENDPOINT_AS_PRIMITIVE_QUOTIENT:        PROVED
ETA_TO_LITERAL_ROY_ENDPOINT_BASED_MAP:        OPEN
ARBITRARY_RELATION_HASSE_TOTALIZATION:        OPEN
SAME_COLUMNS_DETERMINANT_SMALLNESS:           OPEN
NONZERO_COMMONROY_SCALAR_DESCENT:             OPEN
SCHANUEL_PROVED:                              FALSE
```

## 5. Reproduction

Run

```text
python computations/check_t4_sixterm_tsym_production_hasse_vector_bridge.py
```

The checker verifies the integral inverse, full rank, exact Smith factors and
primitive scalar projection through degree nine.
