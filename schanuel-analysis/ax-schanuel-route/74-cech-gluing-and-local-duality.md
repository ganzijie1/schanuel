# Cech gluing on the punctured cone and vertex local duality

## 1. The two angular charts cover the punctured cone

Let

```text
R=K[A,B,C]/(AC-B^2),
m=(A,B,C).                                         (1.1)
```

If `A=C=0`, then the cone equation gives `B=0`.  Hence

```text
D(A) union D(C)=Spec(R) minus {m}.                 (1.2)
```

These are precisely the two angular charts used in the lower/upper boundary
analysis.

## 2. Depth of the parity modules

The ring `R` is a two-dimensional hypersurface, hence Cohen--Macaulay and
Gorenstein.  The odd Veronese module `M` of note 63 is maximal
Cohen--Macaulay, so

```text
depth_m R=depth_m M=2.                             (2.1)
```

### THEOREM 2.1 -- NO PUNCTURED-CONE GLUING HOMOLOGY

For `N=R` or `M`,

```text
H_m^0(N)=H_m^1(N)=0.                               (2.2)
```

Consequently the Cech sequence for the two charts is exact through the
overlap:

```text
0 -> N -> N_A direct_sum N_C -> N_(AC)
  -> H_m^2(N) ->0.                                 (2.3)
```

### Proof

The local-cohomology characterization of depth gives (2.2) from (2.1).
The Cech complex for `A,C` computes local cohomology because their common
zero set in the cone is the maximal ideal `m`.  This yields (2.3).

Thus independently constructed lower and upper chart classes have no extra
`H^1` obstruction to gluing away from the vertex.

## 3. Tensoring the frequency packets

The refined frequency spaces and their finite Jordan filtrations are finite
dimensional over `K`.  Tensoring (2.3) with any of them is exact.  Therefore
frequency primary decomposition cannot introduce new Cech gluing homology.

Normal ordering with `P(D)` changes the chosen representatives by lower
Appell-degree terms, but not the underlying `R`/`M` sheaf class.  The
strict-descent formula of note 70 handles those representatives inside the
already exact Cech sequence.

### COROLLARY 3.1 -- REFLECTION GLUING

The lower and upper cyclic chart generators of notes 72--73 glue uniquely
modulo global `R` or `M` sections.  Their only possible unmatched class is
supported at the cone vertex and belongs to `H_m^2(R)` or `H_m^2(M)`.

## 4. Vertex duality

Since `R` is Gorenstein, graded local duality identifies the graded dual of
`H_m^2(N)` with the appropriate shift of

```text
Hom_R(N,R).                                        (4.1)
```

For the odd rank-one class, `M` is self-dual up to its grading shift because
its divisor class has order two.  This is the local-cohomology form of the
reflected matrix factorization in note 63.

After imposing the finite rectangle cutoff, the infinite negative-degree
tail of `H_m^2` is truncated by the regular sequence

```text
x^(L+1), y^(L+1).
```

The parity Koszul complex of note 64 computes this truncation exactly and
its socle pairing is

```text
<y^L,x^L>=1.                                       (4.2)
```

### THEOREM 4.1 -- VERTEX CORRECTION IS THE KOSZUL DUAL

For the refined cone symbol, every global correction not seen on the two
angular charts is the finite Gorenstein vertex module computed in note 64.
There is no additional punctured-cone or frequency-induced correction.

### Proof

Theorem 2.1 confines the Cech cokernel to `H_m^2`.  Local duality identifies
that module with the dual of the parity module, and quotienting by the
rectangle regular sequence is computed by its self-dual Koszul resolution.
Tensor exactness gives the frequency assertion.

## 5. Consequence for the boundary resolution

The geometric gluing part of `CHART-TOTAL-EXACTNESS` is now closed:

```text
chart homology       -> notes 72--73,
overlap gluing       -> H_m^1=0,
vertex correction   -> H_m^2 plus rectangle Koszul duality.
```

The remaining step is algebraic normal ordering: construct the corrected
Weyl--Veronese differentials so that the chart representatives form an
actual complex before applying the exactness results above.  Once that is
done, no unidentified global homology remains.
