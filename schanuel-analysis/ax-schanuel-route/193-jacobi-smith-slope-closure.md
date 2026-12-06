# Jacobi Smith form closes the abstract slope gate

## 1. Universal orthogonal-polynomial lattice

Let `R` be a commutative ring and let monic polynomials `p_n(X)` satisfy

```text
p_(n+1)(X)=(X-b_n)p_n(X)-lambda_n p_(n-1)(X),
p_(-1)=0,       p_0=1.                          (1.1)
```

Let `L:R[X]->R` be the moment functional with `L(1)=1` for which the
`p_n` are orthogonal. Miller--Stanton prove

```text
L(p_i p_j)=lambda_1...lambda_i delta_(ij).      (1.2)
```

Because the monomial-to-`p_n` matrix is lower unitriangular, they obtain:

### THEOREM 1.1 -- UNIVERSAL JACOBI SMITH FORM

The moment Hankel matrix

```text
H_r=(L(X^(i+j)))_(0<=i,j<=r)                   (1.3)
```

has special Smith normal form

```text
diag(1,lambda_1,lambda_1lambda_2,...,
          lambda_1...lambda_r)                 (1.4)
```

over `Z[b_0,b_1,...,lambda_1,lambda_2,...]`.

Their Theorem 8 is stronger: if `Y_i,Z_i` are arbitrary monic polynomial
bases with `deg Y_i=deg Z_i=i`, then the Gram matrix

```text
(L(Y_i Z_j))_(0<=i,j<=r)                       (1.5)
```

has the same special Smith form. Thus every integral unitriangular change
of the two flags preserves (1.4).

## 2. Consecutive quotient slopes

After specialization to a number field, the `s`-th nontrivial invariant
factor is

```text
d_s=product_(j=1)^s lambda_j.                   (2.1)
```

Hence

```text
h(d_s)<=sum_(j=1)^s h(lambda_j)+O(s).           (2.2)
```

For the finite Hahn/Krawtchouk recurrences in notes 106--119, the recurrence
coefficients are rational functions of indices and `L` of bounded total
degree. Away from the already separated endpoint factors,

```text
h(lambda_j)=O(log L),       1<=j<=O(L).         (2.3)
```

Consequently every invariant quotient of a consecutive primary string has

```text
h(d_s)=O(L log L).                              (2.4)
```

This is exactly the maximum-slope size required in (3.2) of note 191. It
is a bound for each Smith quotient, not merely for the determinant average.

## 3. Why the radial order does not enter

The first surviving analytic anchor order `S` can be much larger than `L`.
The relevant Smith string is nevertheless the angular/frequency primary
string of the terminal residual, whose length is bounded by the frequency
width `O(L)` in each scalar Jacobi factor. The radial order labels the block;
it is not the length of the Jacobi recurrence inside that block.

Thus the abstract spectral model replaces the scalar coefficient cost
`S log L` from note 189 by the terminal quotient cost `O(L log L)`. This is
the precise gain that a saturated Wronskian can provide and a scalar Taylor
coefficient cannot.

## 4. The remaining comparison theorem

Theorem 1.1 applies only after proving that the actual pointed quotient is
an integral Gram matrix of the form (1.5). Rational or complex similarity
is insufficient because it can move all height into the change-of-basis
denominators.

### TARGET 4.1 -- INTEGRAL CONORMAL-TO-JACOBI GRAM IDENTIFICATION

For every terminal block of the envelope-quotient dual chain, construct
integral filtrations and unitriangular maps which identify:

```text
actual radial/conormal row flag
   <-> consecutive Hahn/Krawtchouk polynomial flag,

actual pointed anchor class
   <-> a cyclic endpoint moment functional,            (4.1)
```

up to the explicit factorial and collision factors already saturated in
notes 176 and 189.

Under this identification, Theorem 1.1 proves TARGET 3.1 of note 191 and
therefore the minimal-envelope product-formula height gate.

## 5. Evidence and exact boundary

The following pieces of (4.1) are already proved:

1. note 156 proves endpoint cyclicity and the Vandermonde determinant for
   every abstract irreducible scalar Jacobi matrix;
2. notes 158--161 identify the generic associated graded with the radial
   conormal Koszul complex;
3. notes 166--170 identify the Newton frequency action and the terminal
   boundary observability;
4. note 173 corrects the false automatic identification between power
   residues and `A_3` character modules.

The missing map is therefore not an abstract spectral theorem. It is the
integral filtered comparison across the actual conormal boundary, including
the corrected residue-to-MCM step of note 173.

