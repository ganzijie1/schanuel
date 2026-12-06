# The anchor cofactor sign barrier

## 1. Cramer polynomials for the pointed functional

Choose the canonical square row set consisting of all old central-interval
rows and the terminal Krawtchouk quota comb.  In the binomial spectral source
basis write

```text
P(U,V)=sum_(k,l) d_(k,l)(1+U)^k(1+V)^l.          (1.1)
```

For each terminal row `n`, Cramer's rule expresses the coefficient of that
row in the expansion of the positive anchor as a polynomial

```text
C_(L,n)(p,q)=sum_(k,l) c_(n,k,l) p^k q^l,        (1.2)
```

evaluated at `(p,q)=(2,3)`.  The coefficients `c_(n,k,l)` are complementary
maximal minors divided by the canonical determinant.

The tool `tools/analyze-positive-anchor-cofactors.py` computes these objects
exactly over `Q`.

## 2. Exact low-degree behavior

For `L=1`, all nine terminal Cramer coefficients at `(2,3)` are nonzero and
alternate in sign.  The central polynomial is particularly simple:

```text
C_(1,0)(p,q)=-(p-1)^2(q-1)^2/2.                  (2.1)
```

Thus it directly proves pointed survival in this degree.

For `L=2`, sixteen of the seventeen terminal coefficients at `(2,3)` are
nonzero; only the extreme row `n=-12` has zero coefficient.  However every
nonzero spectral cofactor profile contains both positive and negative
coefficients.  In particular no terminal row has a nonzero sign-definite
expansion (1.2).

The central polynomial `C_(2,0)` also changes sign inside the positive
quadrant `p>1,q>1`: exact rational evaluation is negative near
`(p,q)=(101/100,101/100)` and positive at `(3,3)`.  It has no simple
positive-quadrant sign law analogous to (2.1).

## 3. Barrier

### BARRIER POSITIVE-WEIGHT-NONCANCELLATION

The Krawtchouk transport of note 99 turns the desired anchor into the
positive weights `2^k3^l`, but positivity of these weights and total
positivity of the Bessel kernel do not prevent cancellation among the
complementary minors.  This obstruction already occurs in exact
characteristic zero at `L=1,2`.

Therefore the unpointed saturation determinant and the pointed anchor cannot
be closed by the same unsigned LGV argument without additional spectral
structure.

## 4. Correct pointed target

### TARGET TERMINAL-KRAWTCHOUK-KRYLOV-COVARIANCE

After proving `KRAWTCHOUK-COMB-POSITIVITY`, filter the lowest-weight image
`pi_00(K_L)` by the Krawtchouk eigenspaces and the Koszul boundary depth.
Prove that each nonzero associated-graded piece is invariant under the two
commuting modular spectral operators `V_1,V_2` and contains a full primary
line.

The cyclic modular Wronskian of note 95 then implies nonvanishing at
`(J_1,J_2)=(2,3)`.  The anchor transport theorem of note 99 carries this
back to `(-1/2,-2/3)`.  Unlike unsigned cofactor positivity, this route uses
the signs through the Krylov/Vandermonde determinant rather than discarding
them.
