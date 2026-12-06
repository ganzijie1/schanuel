# Invariant slicing does not remove the frequency rank

## 1. The tempting codimension-`m-2` slice

On the minimal envelope put

```text
Q_i=y_i exp(-a_i t).                                       (1.1)
```

Every `Q_i` is a radial first integral and the distinguished exponential
orbit satisfies `Q_i=1`.  Since the invariant projection is generically
immersive on `W`, imposing `m-2` independent equations among the `Q_i-1`
cuts the formal germ of `W` to a curve inside a three-dimensional formal
radial space.

This geometric reduction is correct, but it is not an arity-two arithmetic
reduction.  On the slice `Q_j=1`,

```text
y_j=exp(a_j t),                                             (1.2)
```

so an eliminated Laurent exponent still contributes the scalar frequency
`nu_j a_j`.  A source monomial restricts to

```text
t^b product_i Q_i^nu_i exp((sum_i nu_i a_i)t).              (1.3)
```

Thus the three-dimensional slice retains the full `m`-dimensional
frequency box through

```text
lambda_nu=sum_i nu_i a_i.                                  (1.4)
```

The arity-two checkerboard map cannot be imported merely from the dimension
of the sliced formal space.

## 2. Scalar Vandermonde saturation has an unavoidable local cost

After clearing a fixed denominator, assume `a_i` are algebraic integers in
a number field `K`, and let

```text
S_V={sum_i nu_i a_i: -V<=nu_i<=V} subset O_K.               (2.1)
```

Bhargava's `p`-ordering factorial ideal records the Smith slopes of the
one-variable evaluation/Vandermonde lattice on `S_V`.  Let `p` be an
unramified rational prime and `pfrak` a degree-one prime of `K` above `p`.
If one `a_i` is a `pfrak`-adic unit and `p<=2V+1`, then the interval
`[-V,V]a_i` already covers every residue class modulo `pfrak`.  Hence the
first residue-level contribution to the `n`-th `pfrak`-ordering slope is

```text
v_pfrak(n!_(S_V)) >= floor(n/p).                            (2.2)
```

The finitely many primes dividing every `a_i` are harmless.

### THEOREM 2.1 -- DEGREE-ONE PRIME BARRIER

Let `g_1(p)` be the number of degree-one primes of `K` over an unramified
rational prime `p`.  Uniformly when `n/V` grows at most polynomially,

```text
log Norm(n!_(S_V))
 >=sum_(p<=2V+1) g_1(p) floor(n/p) log p
 =(1+o_K(1)) n log V.                                      (2.3)
```

### Proof

The local inequality is (2.2).  Let `L` be the normal closure of `K` and
let its Galois group act transitively on the embeddings of `K`.  For an
unramified prime, `g_1(p)` is the number of fixed points of its Frobenius
element in this action.  Chebotarev and Burnside's lemma give

```text
average_G(number of fixed points)=number of orbits=1.       (2.4)
```

The corresponding Mertens--Chebotarev estimate is

```text
sum_(p<=X) g_1(p) log(p)/p=log X+O_K(1).                   (2.5)
```

Insert `floor(n/p)=n/p+O(1)` in (2.3).  The accumulated error is
`O_K(V)`, negligible in the parameter regimes here, while (2.5) gives the
main term. QED.

This is only the first residue level; higher prime powers can increase the
cost.  Therefore (2.3) is a robust lower bound, not a crude upper estimate.

## 3. Comparison with the minimal-envelope gain

For `m>=3`, note 192 uses

```text
V asymp L,       T=V sqrt(L/omega).                         (3.1)
```

At the first relevant scale `n asymp T`, the analytic coefficient gain is

```text
n log(n/V)=(1/2+o(1))n log L,                              (3.2)
```

whereas scalar Vandermonde/Smith saturation already costs

```text
(1+o(1))n log V=(1+o(1))n log L.                           (3.3)
```

Thus no argument that first collapses the tensor frequency index `nu` to
the scalar nodes `lambda_nu` can close the product formula.  This includes
a direct use of one-variable Bhargava factorials, scalar orthogonal
polynomials, or a scalar confluent Vandermonde minor.

## 4. Consequence for the pointed Rees target

The cancellation must occur before scalarization.  The required map has to
retain simultaneously:

1. the tensor Newton index `nu`;
2. the codimension-two normal Koszul determinant;
3. the anchor evaluation at `Q=(1,...,1)`; and
4. the divided-power saturation that makes tensor Pascal changes
   unitriangular.

Note 241 proves that such a tensor comparison would add only
`O_W(T+U+V)` height.  Theorem 2.1 proves that this tensor requirement is
essential: after passing to scalar frequency nodes, the missing factor of
two cannot be recovered by a sharper one-variable estimate.

The remaining theorem is therefore a genuinely multivariate pointed Rees
comparison, not a hidden arity-two slice.

Note 243 identifies the missing multivariate rows: because every radial
condition vanishes identically on `W`, all tangential Hasse derivatives
vanish as well.  When the invariant hypersurface is noncharacteristic in
the algebraic direction `a`, these tangent symbols together with
`a dot nu` form a full frequency frame and recover the tensor Pascal map.

## 5. Literature connection

Bhargava's `p`-orderings identify the factorial ideals governing
integer-valued polynomials on a subset of a Dedekind domain.  The 2026
determinant-admissibility framework of Diaz packages these ideals into
determinant lines, but explicitly leaves the multivariable factorial
geometry to separate work.  Our tensor frequency box lies precisely on
that multivariable side; the scalar set `S_V` records only its lossy
one-variable projection.
