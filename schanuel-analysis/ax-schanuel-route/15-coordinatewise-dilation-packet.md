# Coordinatewise dilation packets and exact interpolation minors

## 1. Why scalar dilation is unnecessarily thin

Let

```text
p=(c_1,...,c_m,y_1,...,y_m),  y_i=exp(c_i),
```

with `c_1,...,c_m` linearly independent over `Q`. The scalar orbit in
`09-arithmetic-foliation-and-dilation.md` uses only a single integer `k`.
The exponential graph is also preserved by independent coordinate dilations:

```text
p_k=(k_1c_1,...,k_mc_m,y_1^k_1,...,y_m^k_m),
k=(k_1,...,k_m) in Z^m.
```

Every `p_k` lies on the exponential graph and in the same finitely generated
field `Qbar(c,y)`. The natural arithmetic packet is therefore an
`m`-dimensional grid, not merely a sequence.

## 2. Zariski closure of the packet

### THEOREM 2.1

For each coordinate put

```text
O_i={(k c_i,y_i^k): k in Z} subset Ga x Gm.
```

If `y_i` is not a root of unity, `O_i` is Zariski dense in `Ga x Gm`.
If `y_i` has order `q_i`, its closure is `Ga x mu_q_i`. Consequently the
closure of the coordinatewise orbit is the product of these coordinate
closures and has dimension at least `2m-1`.

### Proof

Suppose first that `y_i` is not a root of unity and a Laurent polynomial

```text
F(X,Y)=sum_j f_j(X)Y^j
```

vanishes on `O_i`. Substitution gives the exponential polynomial

```text
sum_j f_j(k c_i)(y_i^j)^k=0.
```

The bases `y_i^j` are pairwise distinct. The standard difference-operator
argument shows that the sequences `k^a(y_i^j)^k` are linearly independent,
so every `f_j` is zero.

If `y_i` has order `q_i`, restrict `k` to each residue class modulo `q_i`.
The multiplicative coordinate is fixed and the nonzero values `k c_i` are
Zariski dense in `Ga`, giving the stated union of components.

The full orbit is the Cartesian product of the `O_i`, hence its closure is
the product of their closures. Two distinct `y_i,y_j` cannot both be roots
of unity: then `c_i,c_j` would both be rational multiples of `2 pi i`,
contradicting `Q`-linear independence. Thus at most one dimension is lost.
QED.

This does not contradict `trdeg_Qbar Qbar(c,y)<m`: a finitely generated
field may have a Zariski-dense set of rational points on a larger variety.
The theorem supplies interpolation geometry, not an arithmetic lower bound.

## 3. Exact one-coordinate minor

Fix positive integers `A,B`, put `N=AB`, and assume `y` is not a root of
unity. For `lambda_nu=y^nu`, `0<=nu<B`, form

```text
M(A,B;y)_[k,(nu,mu)] = k^mu lambda_nu^k,
0<=k<N, 0<=nu<B, 0<=mu<A.
```

### THEOREM 3.1 (confluent determinant)

With rows and columns in the displayed order,

```text
det M(A,B;y)
 = product_nu lambda_nu^(A(A-1)/2)
   * product_nu product_(s=0)^(A-1) s!
   * product_(nu<rho) (lambda_rho-lambda_nu)^(A^2).
```

In particular the determinant is nonzero.

### Proof

Replace `k^mu lambda^k` by the falling-factorial columns
`k^(falling mu) lambda^k`. The Stirling change of basis is unit triangular.
The latter column is `lambda^mu` times the `mu`-th ordinary derivative of
`lambda^k`. The standard confluent Vandermonde formula gives the result.
QED.

If `y` has order `q`, first pass to the quotient coordinate ring `Y^q-1`
and retain `0<=nu<q`. Exponents congruent modulo `q` define identical
functions on the orbit and must not be counted twice.

## 4. Tensor product in `m` coordinates

Choose `A_i,B_i`, set `N_i=A_iB_i` and `N=product_i N_i`. Evaluate

```text
product_i x_i^mu_i y_i^nu_i
```

on the rectangular grid `0<=k_i<N_i`. After extracting the nonzero
constants `c_i^mu_i`, the global matrix is

```text
M_1 tensor ... tensor M_m.
```

Hence

```text
det M_global = product_i det(M_i)^(N/N_i)
```

times an explicit nonzero monomial in the `c_i`.

### COROLLARY 4.1

After quotienting the possible root-of-unity coordinate, the coordinatewise
dilation packet has nonzero interpolation minors of full box cardinality.
There is no hidden rank loss beyond the algebraic subgroup relation already
visible in the coordinate ring.

## 5. Metric lower bounds for geometric nodes

Put `R=|y|`. The exact determinant separates the off-unit-circle and
unit-circle cases.

### THEOREM 5.1

For fixed `y` that is not a root of unity, the following bounds hold with
constants depending only on `y`:

```text
0<R<1:  log|det M(A,B;y)| >= -C_y A^2 B^3,
R>1:    log|det M(A,B;y)| >= -C_y A^2 B^2.
```

If `R=1`, write `y=exp(2 pi i alpha)`. If `alpha` has finite irrationality
exponent, then for every fixed positive `epsilon`,

```text
log|det M(A,B;y)| >= -C_(y,epsilon) A^2 B^2 log(B+1).
```

### Proof

For `rho>nu`,

```text
|y^rho-y^nu|=R^nu |y^(rho-nu)-1|.
```

If `R<1`, this is at least `R^nu(1-R)`. Summing the exponents uses

```text
sum_(nu<rho<B) nu = B(B-1)(B-2)/6.
```

The node monomial in Theorem 3.1 contributes only `O_y(A^2B^2)` more.
If `R>1`, the difference is at least `R^nu(R-1)`, so only a possible
constant loss per pair remains. The factorial factors never decrease the
ordinary absolute value.

For `R=1`, `|y^d-1|` is comparable to the distance of `d alpha` from the
nearest integer. A finite irrationality exponent gives

```text
||d alpha|| >= d^(-C_epsilon)
```

for all sufficiently large `d`; summing over the `O(B^2)` pairs proves the
last estimate. QED.

Thus the distinguished complex embedding is already controlled whenever
`|exp(c_i)| != 1`. The unresolved metric case is a purely imaginary
coordinate with `exp(c_i)` not a root of unity.

### TARGET MDIL-UNIT

For every unit-circle coordinate of a transverse numerical simple zero, prove
either a finite irrationality exponent for `c_i/(2 pi i)` or directly the
collective product bound

```text
sum_(1<=d<B) (B-d) log|exp(d c_i)-1| >= -O(B^2 log B).
```

The root-of-unity case is removed in the quotient coordinate ring and is not
part of this target.

## 6. The independent small-value gate

The exact evaluation determinant is nonzero, but it is not automatically
small. A proof still has to use the algebraic equations cutting out the
simple zero and the defect

```text
trdeg_Qbar Qbar(c,exp(c)) < m
```

to construct auxiliary rows whose analytic upper bound gains more than all
degree, height, factorial, and metric costs.

### TARGET MDIL-SMALL

From a transverse simple system and an assumed transcendence-degree defect,
construct a sequence of coordinatewise-orbit/jet minors `Delta_T` such that:

1. `Delta_T` remains nonzero by the tensor-confluent formula after all
   relation-ideal quotients;
2. its logarithmic upper bound contains a strict negative main term from the
   dimension defect;
3. that term dominates the off-unit metric estimates of Theorem 5.1 and,
   when needed, the `MDIL-UNIT` cost;
4. all coefficient heights and denominator clearings are included.

This gate is logically independent of `MDIL-UNIT`. For example, for the
Omega constant `Omega=W(1)`,

```text
exp(Omega)=1/Omega>1,
```

so Theorem 5.1 gives an elementary node-separation lower bound. Nevertheless
even proving that `Omega` is not a Liouville number remains an open problem
posed explicitly by Zudilin. Hence orbit nonvanishing and node separation do
not manufacture the required small upper bound.

## 7. Consequence for the Ax--Schanuel route

Branch-packet nonvanishing no longer requires global inverse monodromy or a
finite set of singular values. The remaining specialization bridge has two
separate quantitative gates:

```text
unit-circle metric control (MDIL-UNIT)
              +
defect-driven auxiliary smallness (MDIL-SMALL).
```

Off the unit circle, only the second gate remains. Any use of modular forms,
symplectic geometry, mixed Hodge theory, or arithmetic holonomy must output
one of these two estimates. Additional monodromy without a quantitative
height or small-value term does not advance the bridge.