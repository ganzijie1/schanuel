# A=1 determinant: all cyclotomic valuations

## 1. Candidate valuation and theorem boundary

Let `Delta_B(q)` be the A=1 controllability determinant and let `Phi_d` be
the `d`-th cyclotomic polynomial.  The target for every `d>=2` is

```text
v_(Phi_d)(Delta_B)
 = sum_(ell=1)^floor(B/d)
     2(B-d ell+1)(B-2d ell+1).                 (1)
```

The valuation may be negative.  This means that `Delta_B` has a pole along
`Phi_d=0`; it does not mean a negative zero multiplicity.  The ledger below
proves that the proposed filtered branch orders imply (1), but two local
nonvanishing statements remain open.  Formula (1) is therefore not yet
promoted to an all-`B` theorem.

## 2. Local residue blocks

Fix a primitive `d`-th root `zeta` and write `q=zeta exp(t)`.  Put
`n=B+1=ad+s`, `0<=s<d`, and `A(t)=tD(q)`.  The indices in residue class
`r mod d` form a block of size

```text
m_r=a+1  for 0<=r<s,
m_r=a    for s<=r<d.                            (2)
```

The constant term is

```text
A(0)=direct_sum_r (J_(m_r)-I_(m_r)).            (3)
```

Inside every block choose the monic counting-measure orthogonal polynomial
vectors `p_(r,j)`, `0<=j<m_r`.  The vector `p_(r,0)` is block-constant; the
others are block-zero-sum.

## 3. Root-of-unity filtered block lemma

The following finite DVR statement is the local target.

**Filtered block target.**  In the basis `p_(r,j)`:

1. a Taylor coefficient of order `h` between degrees `j,k` vanishes when
   `h<j+k`;
2. the `g_j=#{r:m_r>j}` internal branches of degree `j>=1` have boundary
   projection order `j`;
3. two internal branches of degrees `j,k` separate at order
   `2 min(j,k)`;
4. among block-constant branches belonging to blocks of common length `m`,
   pairwise separation has order exactly `m`;
5. every leading minor used in these statements is nonzero.

The vanishing part is proved.  If `i=r+du` and `j'=r'+dv`, the coefficient of `t^h` in
`A_(i,j')(t)` is a residue-dependent constant times a polynomial in `u-v`
of degree at most `h`; for `r=r'` this is the Bernoulli expansion, and for
`r!=r'` it follows by differentiating

```text
t(r-r'+d(u-v))/(zeta^(r-r') exp(t(r-r'+d(u-v)))-1).
```

For `alpha=zeta^(r-r') !=1`, the exact scalar coefficient is

```text
c_h(alpha)=[y^h] y/(alpha exp(y)-1)
 = -A_(h-1)(alpha)/((h-1)!(1-alpha)^h),         (4)
```

where `A_(h-1)` is the Eulerian polynomial; for `alpha=1`, it is
`c_h(1)=B_h/h!`.  Orthogonality in `u` and `v` proves item 1.  At the first permitted order,
the surviving term is the product of the two top moments of the monic
orthogonal polynomials.

For all `d` residue classes, the degree-`j` first coefficient matrix is the
circulant `[c_(2j)(zeta^(r-r'))]`.  Its Fourier eigenvalues are exactly

```text
d^(2j) B_(2j)(k/d)/(2j)!,  0<=k<d.              (5)
```

The even Bernoulli polynomial has no rational zero in `[0,1)`, so this full
circulant is nonsingular, including for even `d` at `k=d/2`.

Two steps are not proved by the full-circulant calculation:

1. when only the `s<d` long blocks contain the top degree, one needs
   nonsingularity of the consecutive `s` by `s` principal matrix of (5);
2. after Schur mixing of constant and zero-sum modes, one must prove that the
   boundary projection has order exactly `j` and nonzero leading coefficient,
   rather than only order at least `j`.

The earlier generic confluent-Cauchy claim did not establish these two facts
and has been removed.

## 4. Valuation ledger

For `1<=j<a`, every residue block contains degree `j`, while degree `a`
occurs only in the `s` long blocks.  Thus

```text
g_j=d  (1<=j<a),
g_a=s  (omit the last group when s=0).          (5)
```

The constant branches contribute

```text
C_0=a binom(d-s,2)+(a+1)binom(s,2).             (6)
```

The internal branches contribute their boundary projections and their
confluent Vandermonde factors:

```text
C_int
 = sum_j [j g_j
   +2j (binom(g_j,2)+g_j sum_(k>j)g_k)].        (7)
```

Hence the scaled Krylov determinant

```text
det[b,Ab,...,A^B b]
```

has order

```text
mu_(B,d)=C_0+C_int.                              (8)
```

Since `A=tD`,

```text
v_(Phi_d)(Delta_B)=mu_(B,d)-B(B+1)/2.           (9)
```

Substituting (5) into (6)--(9) and summing the arithmetic progressions gives

```text
mu_(B,d)-B(B+1)/2
 = sum_(ell=1)^a 2(n-d ell)(n-2d ell),          (10)
```

which is (1).

## 5. Exact finite verification and scope

The checker performs two independent tasks:

1. it verifies the equality of the block ledger (6)--(9) and (1) for a large
   exact range of `(B,d)`;
2. for small `B`, it constructs the actual rational controllability
   determinant and extracts its cyclotomic numerator/denominator valuations.

The bounded rational-function calculations are checks, not an all-`B` proof.

Status:

```text
Phi_1 valuation:                         THEOREM (separate report);
Phi_d valuation, every d>=2:             OPEN (ledger proved; local target open);
absence of non-cyclotomic zeros:          OPEN;
normalization at q=infinity:             OPEN;
full candidate product:                  NOT YET A THEOREM.
```
