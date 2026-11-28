# Determinant-line anomaly as a structured condition number

## 1. The normalized gap

For the minimal growing orbit packet on the fixed curve `G`, choose a common
target lattice and write its Macaulay matrix as

```text
M_N(P)=[c_N(P);B_N(P)].
```

Both rows depend linearly on the coefficient vector of `P`.  Define the
archimedean normalized gap

```text
delta_N(G)
 = inf_[P] distance(c_N(P),row(B_N(P)))/||P||,             (1)
```

where `[P]` ranges over real or complex coefficient projective space.  The
uniform curve basepoint-free theorem implies `delta_N(G)>0` for each fixed
`N`.  The finite-place analogue is the largest local length of the adjacent
primitive determinantal quotient after normalizing `P` to be primitive.

The determinant-line target `(DLA)` is equivalent to the joint estimate

```text
-log delta_N(G) + finite-place anomaly
 <= O_G(N^kappa polylog N+N^t_0 polylog N).                (2)
```

Thus the missing result is a quantitative condition-number bound for a
basepoint-free structured linear pencil.

## 2. Why generic effective bounds are too weak

The maximal minors of `M_N(P)` have degree `r=O_G(A)` in the coefficients of
`P` and structural logarithmic height `O(r h_entry)`.  A generic effective
Lojasiewicz inequality, resultant estimate, or Cramer bound therefore gives

```text
-log delta_N(G)=O(r h_entry),                              (3)
```

with exponent `t_0+kappa>u`.  This is the same product barrier in condition-
number language.  Basepoint-freeness alone does not improve (3).

## 3. Structure available beyond a generic pencil

The pencil here has four additional properties:

- columns are multiplication-by-section columns in a fixed curve ring;
- sections form consecutive invariant-derivative Krylov packets;
- translation nodes form the geometric progression `3*2^m` and arithmetic
  progression `mU+V`;
- appending packets can only improve the certificate quotient.

Consequently a proof of (2) may use a curve-frame inequality or a restricted-
invertibility argument after spectral/Krylov preconditioning.  It must avoid
full coefficient reconstruction, whose block-Hermite determinant has the
known `R^2 log N` loss.

## 4. Equivalent analytic and Arakelov forms

With `H=M_N(P)M_N(P)^T`, the squared gap is the Schur complement

```text
distance(c,row B)^2 = 1/(H^(-1))_(0,0).                   (4)
```

Hence (2) is an arithmetic Christoffel-function lower bound for the constant
coordinate.  Equivalently, it bounds the metric anomaly of the adjacent
determinant lines

```text
det(row M_N(P)) tensor det(row B_N(P))^(-1).              (5)
```

The coefficient-projective class of (5) is `O(1)` by the basepoint-free
Plucker calculation.  What remains is to bound the metric and integral-model
distortion of this line by one structural height rather than `r` structural
heights.

## 5. Evidence and falsification criterion

In the model curve `V^2-U-1`, every one of 404 exhaustively tested primitive
small coefficient polynomials has negative log certificate covolume after
minimal oversampling.  Random coefficients up to size twenty and
near-maximal origin filtrations also remain negative.  These tests show no
large condition number, but they do not constrain its asymptotic minimum.

A decisive computational falsification would be a sequence of primitive
`P_A` for which

```text
log covol Q(P_A)/(A h_entry)
```

stays positive.  A proof requires instead an explicit preconditioner or
determinant-line comparison establishing (2) uniformly in `P`.

The real minimum in (1) is not by itself the global obstruction.  Primitive
finite-place normalization and the exact `-h(P)` term can compensate a very
small real gap.  The resulting global invariant is formulated as an adelic
capacity in `ADELIC-CAPACITY-DLA-FRAMEWORK.md`.
