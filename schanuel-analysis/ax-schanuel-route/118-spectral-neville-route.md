# Spectral and Neville route to the Hahn jet determinant

## 1. What spectral theory contributes

Let `p_k` be the monic centered Hahn polynomials on `{-L,...,L}`.  They are
the eigenvectors of the finite self-adjoint Hahn difference operator, while
multiplication by the spectral coordinate is the Jacobi operator

```text
X p_k=p_(k+1)+beta_k p_(k-1),
beta_k=k^2((N+1)^2-k^2)/(4(4k^2-1)),   N=2L.   (1.1)
```

The positivity of the off-diagonal Jacobi coefficients gives a simple
spectrum, Sturm oscillation, and positive path weights.  More importantly,
the same object is bispectral: in the node variable it satisfies the Hahn
difference equation, and after exponential transform it satisfies the
regular-singular equation of note 117.  Thus the finite-source determinant
is not an arbitrary interpolation matrix; it is a confluent spectral kernel.

This does not by itself prove Schanuel's conjecture.  Its precise role is to
prove the finite-source saturation lemma needed before the Ax--Schanuel and
height steps.

## 2. Exact differential-contiguous relation

Set

```text
Phi_k(x)=sum_(a=-L)^L p_k(a)e^(ax)
        =C_k x^k F_k(x^2),       F_k(0)=1.       (2.1)
```

Differentiating the spectral transform of (1.1) gives

```text
Phi_k'=Phi_(k+1)+beta_k Phi_(k-1).               (2.2)
```

Comparison of leading terms yields

```text
C_(k+1)/C_k=beta_(k+1)/(k+1),
beta_k C_(k-1)/C_k=k.                            (2.3)
```

Consequently, with `y=x^2`,

```text
k F_(k-1)
 =(k+2y d/dy)F_k
  -[beta_(k+1)/(k+1)] y F_(k+1).                (2.4)
```

For the even-jet coefficients `F_k(y)=sum_s B_(s,k)y^s`, this is

```text
k B_(s,k-1)
 =(k+2s)B_(s,k)
  -[beta_(k+1)/(k+1)]B_(s-1,k+1),               (2.5)
```

where `B_(-1,k)=0`.  Formula (2.5) is an exact adjacent-column elimination
identity.  All its nontrivial scalar coefficients are positive.

## 3. Strengthened target

### TARGET HAHN-JET-STRICT-TOTAL-POSITIVITY

For arbitrary increasing row indices `s_1<...<s_d` and Hahn degrees
`k_1<...<k_d`, prove

```text
sign det(B_(s_i,k_j))=(-1)^(d(d-1)/2).           (3.1)
```

Equivalently `B_(s,N-j)` is strictly totally positive.  Exact rational
enumeration verifies every minor for `L<=4`, a total of `52320` minors.

There are now three compatible proof mechanisms:

1. iterate (2.5) into a positive Neville factorization;
2. prove that the hypergeometric functions in note 117 form an extended
   complete Chebyshev system in the spectral parameter `k`;
3. derive total positivity from the Green kernel of the Hahn
   Sturm--Liouville operator, retaining the confluent boundary jets.

The first route is the most algebraic and exposes exactly what must remain
positive.  The second is supported by the fixed-sign Wronskians through
order four.  The third is conceptually spectral but requires a theorem that
applies to jets at the regular-singular endpoint, so it cannot be cited
without checking its hypotheses.

## 4. Remaining interaction with amplitude

Strict total positivity settles the pure Hahn-unit collision matrix.  The
actual column also contains

```text
(1+t)^|e|(2+t)^r.                                (4.1)
```

This is a positive lower-triangular convolution in radial jet order, but the
convolution depends on the column.  The next lemma must combine (2.5) with
the Ferrers inequalities of note 112 and show that these column-dependent
lower-triangular operators preserve the Neville pivots.  Only after that
finite-source saturation is proved can the pointed anchor and height/Ax
steps begin.

