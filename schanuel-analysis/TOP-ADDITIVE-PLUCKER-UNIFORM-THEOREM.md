# Uniform top-additive Plucker theorem

## 1. Statement

For `n>=2`, let `A_(n-1)` be the top additive coefficient matrix and let

```text
B=q^M exp(K).
```

Then the maximal-minor coefficient space of

```text
A_(n-1)(pI+rB)
```

contains the complete binary-form space `Sym^(2n)(p,r)` over
characteristic zero.  Equivalently, the pure highest-layer component of the
principal Borel target is attained for every `n`.

It is enough to prove the assertion at `q=1`: a nonzero coefficient
determinant at that specialization is a nonzero polynomial in `q`.  In fact,
the proof below shows that the pure top block itself needs no collision
factor `q-1`.

## 2. A fixed nonzero additive chart

Put

```text
alpha=floor(n/2),       beta=ceil(n/2),
x=phi_1(V)=V^2+V-1,    y=phi_2(V)=2V^2+V-2.
```

The two quadratics are coprime; indeed `Res_V(x,y)=-1`.  Select the initial
`beta` jets in each of the two `(node 1,epsilon)` blocks and the initial
`alpha` jets in each of the two `(node 2,epsilon)` blocks.  Ignoring nonzero
falling-factorial scalars, their columns are

```text
x^alpha {x^j,Vx^j : 0<=j<beta},
y^beta  {y^j,Vy^j : 0<=j<alpha}.                       (1)
```

The braces in the first line form a basis of `Q[V]_(<2beta)` because `x` is
monic quadratic.  The second braces form a basis of `Q[V]_(<2alpha)` because
the leading coefficient of `y` is nonzero.

If a linear relation between the columns in (1) existed, it would have the
form

```text
x^alpha f+y^beta g=0,
deg f<2beta=deg(y^beta),
deg g<2alpha=deg(x^alpha).
```

Coprimality forces `x^alpha | g` and `y^beta | f`; the strict degree bounds
force `f=g=0`.  Thus the selected `2n` columns form a basis of
`Q[V]_(<2n)`.

## 3. Integral Jordan conversion

Use the unimodular factorization

```text
pI+rP_n=P_n S_n ((p+r)I-pK_n) S_n^(-1).
```

Put `C=A_(n-1) direct_sum(P_n S_n)`.  Since `P_n S_n` is upper
unitriangular, its restriction to every initial jet prefix is also
unitriangular.  Hence the same fixed chart `T` selected in Section 2 has

```text
det C[:,T] != 0.                                       (2)
```

The final right multiplication by `direct_sum(S_n^(-1))` is unimodular and
only changes Plucker coordinates integrally.

## 4. One chart for every collision order

Set `p=1` and `s=p+r`.  A block of the transformed pencil is

```text
sI-K_n.
```

Suppose the fixed chart uses the initial `a` rows `0,...,a-1` in this block.
For any `u=0,...,a`, choose the `a` output columns

```text
O_(a,u)={0,...,u-1} union {u+1,...,a}.                 (3)
```

The corresponding bidiagonal minor is

```text
det (sI-K_n)[{0,...,a-1},O_(a,u)]
 = s^u (-1)^(a-u) a!/u!.                              (4)
```

Moreover, the initial row set is the **unique** intermediate row set whose
minor in (3) has `s`-order `u`.  Column zero forces a stay; consecutively,
every column before the gap also has to stay.  Every column after the gap
then lowers by one.  Any different row set uses at least one additional
stay and has larger `s`-order.

Apply (3) independently to the four active blocks of sizes

```text
beta,beta,alpha,alpha.
```

For every `d=0,...,2n`, choose `u_1,...,u_4` within those capacities with
sum `d`.  Cauchy--Binet and the uniqueness above give a transformed maximal
minor whose first nonzero term is exactly

```text
det C[:,T]
  * product_j [(-1)^(a_j-u_j) a_j!/u_j!]
  * s^d.                                               (5)
```

It is nonzero by (2).  Thus for every `d` there is a linear combination of
original Plucker coordinates with collision valuation exactly `d`.

## 5. Cyclicity conclusion

Write the full transformed Plucker vector as

```text
w(s)=w_0+w_1s+...+w_(2n)s^(2n).
```

The `2n+1` coordinate functionals furnished by (5), ordered by their first
nonzero power of `s`, form a triangular coefficient matrix with nonzero
diagonal.  Therefore

```text
w_0,...,w_(2n)
```

are linearly independent.  The change `(p,r) -> (p,s=p+r)` is unimodular,
so the maximal-minor coefficients span `Sym^(2n)(p,r)` as claimed.

This replaces the finite `n<=8` cyclicity evidence by an all-`n`
characteristic-zero proof.  Formula (5) still contains factorial leading
coefficients; it proves rank, not yet a unit Fitting ideal at every prime.
The previously proved multi-block compound surjectivity supplies the
unimodular local colour lattice, while the remaining global task is to
extend the adjacent-step path argument to mixed additive layers.
