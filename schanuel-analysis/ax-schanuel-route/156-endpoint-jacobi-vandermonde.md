# Endpoint Jacobi minors are Vandermonde determinants

## 1. The elementary spectral lemma

Let `J` be an `m x m` real symmetric tridiagonal matrix

```text
J_(s,s)=alpha_s,
J_(s,s+1)=J_(s+1,s)=beta_s>0.                  (1.1)
```

Its eigenvalues are simple.  For an eigenvalue `lambda`, normalize the
eigenvector `v(lambda)` by `v_0(lambda)=1`.

### THEOREM 1.1 -- ENDPOINT-JACOBI-VANDERMONDE

There are monic polynomials `p_s`, `deg p_s=s`, such that

```text
v_s(lambda)=p_s(lambda)/(beta_0...beta_(s-1)).  (1.2)
```

Consequently, for any distinct eigenvalues
`lambda_0,...,lambda_(r-1)`,

```text
det(v_a(lambda_b))_(0<=a,b<r)
 = product_(b<c)(lambda_c-lambda_b)
   / product_(a=1)^(r-1)(beta_0...beta_(a-1)), (1.3)
```

up to the sign determined by the eigenvalue ordering.  In particular the
endpoint minor is nonzero.

### Proof

The eigenvector equation at coordinate `s` is

```text
beta_s v_(s+1)
 =(lambda-alpha_s)v_s-beta_(s-1)v_(s-1).       (1.4)
```

Starting from `v_0=1`, induction gives (1.2) and shows that `p_s` is monic.
The determinant of monic polynomials of degrees `0,...,r-1` evaluated at
distinct nodes is the ordinary Vandermonde determinant.  The positive
off-diagonal products give the denominator in (1.3).

Applying the same argument from the right endpoint proves the analogous
last-coordinate minor.

## 2. What oscillation theory is and is not needed for

Sturm oscillation proves the simplicity, interlacing, and sign-variation
properties of the full eigenvector matrix.  For the pointed terminal minor,
formula (1.3) is enough once the residual rows have been identified with
consecutive endpoint coordinates and the residual spectral labels with
distinct eigenvalues.

Thus no claim of total positivity for every terminal minor is required.
This matters because notes 96 and 155 exhibit many singular translated
windows.

## 3. Application to the terminal residual

Suppose that, in one centered parity block, there is a filtered isomorphism

```text
Phi: K_Q^(parity) -> span{v(lambda):lambda in S} (3.1)
```

for a set `S` of `r` distinct eigenvalues of an irreducible scalar Jacobi
matrix, and that the first allowed angular character after the boundary
deletion `d_Q` maps to coordinate zero.  Then the quota-comb determinant is
the determinant (1.3) times `det(Phi)` and nonzero diagonal normalization
factors.  Hence it is nonzero.

### REDUCTION 3.1 -- JACOBI-ENDPOINT IDENTIFICATION

The `POINTED-KRAWTCHOUK-WRONSKIAN` target of note 155 follows from proving:

1. after the exponential and cone gauges, each parity residual is a scalar
   Hahn/Krawtchouk Jacobi spectral band;
2. deletion of the `d_Q` forbidden boundary characters sends the first
   allowed character to the endpoint cyclic vector;
3. the comparison map has nonzero diagonal over characteristic zero.

Theorem 1.1 then proves the needed nonvanishing for every `L`.

## 4. Remaining block issue

The four-state A3 complex naturally produces a block Jacobi operator before
homology is taken.  Formula (1.3) applies only after local exactness removes
the auxiliary states and leaves one scalar string in each parity residual.
Notes 144--148 prove this scalar reduction on the boundary components, but
the global filtered comparison has not yet been proved.

Note 166 gives an exact warning about the level of this comparison: the
raw preterminal kernel is not preserved by either natural frequency
operator, their sum, or their difference in the first three degrees, with
maximal leakage in every case.  Thus the scalar operator must be induced
on A3/Koszul homology by a chain lift and a null-homotopy of the
commutator.  It cannot be obtained by directly restricting frequency
multiplication to the raw kernel.

Accordingly, the current gap is not a missing theorem about Jacobi
matrices.  It is the chain-level identification between the actual terminal
kernel and the scalar endpoint model.
