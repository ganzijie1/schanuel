# Sign regularity of the Hahn even-jet array

## 1. The jet array as a path array

Expand powers in the monic Hahn basis:

```text
X^m=sum_k c_(m,k)p_k(X).                         (1.1)
```

Define the normalized even-jet array

```text
B_(s,k)=([x^(k+2s)]Phi_k(x))/([x^k]Phi_k(x)),    (1.2)
Phi_k(x)=sum_(a=-L)^L p_k(a)exp(ax).             (1.3)
```

### THEOREM 1.1 -- JET-PATH IDENTITY

For `s,k>=0`,

```text
B_(s,k)=k! c_(k+2s,k)/(k+2s)!.                  (1.4)
```

The coefficient `c_(k+2s,k)` is the positive weight of length-`k+2s`
walks from `0` to `k` in the centered Hahn Jacobi path.  Equivalently these
walks have exactly `s` down steps.

### Proof

Orthogonality gives

```text
<X^m,p_k>=c_(m,k)||p_k||^2.                      (1.5)
```

For `m=k`, monicity gives `c_(k,k)=1`.  Taking the ratio of the exponential
coefficients in (1.3) proves (1.4).  The path interpretation is Theorem 1.1
of note 107.

## 2. Observed strict sign regularity

### TARGET HAHN-EVEN-JET-SIGN-REGULARITY

For every `N=2L`, every interval

```text
k=k_0,...,k_0+d-1,                              (2.1)
```

has

```text
sign det(B_(s,k))_(0<=s<d, k_0<=k<k_0+d)
 =(-1)^(d(d-1)/2),                              (2.2)
```

and the determinant is nonzero.

The exact checker `analyze-hahn-even-jet-minors.py` verifies (2.2) for every
interval and every size through `L=10`.  This comprises `945` rational
determinants; none vanishes.  The full-size signs alternate with `L`, as
predicted by (2.2).

A stronger scan takes the first `d` jet rows and an arbitrary set of `d`
increasing Hahn degrees.  Through `L=5`, all `2723` such determinants have
the same signature `(-1)^(d(d-1)/2)`, again with no zero.

The strongest exact scan so far allows arbitrary increasing jet rows as well
as arbitrary increasing Hahn degrees.  For `L=1,2,3,4` it checks respectively

```text
19, 251, 3431, 48619
```

minors, hence `52320` minors in total.  Every minor is nonzero and has sign
`(-1)^(d(d-1)/2)`.  Equivalently, after reversing the Hahn-degree columns,
the entire finite jet matrix is strictly totally positive through `L=4`.
Thus the evidence supports full strict total positivity, not merely a
discrete Chebyshev flag.

The factorial normalization in (1.4) is essential.  Note 109 shows that
arbitrary positive Jacobi coefficients do not retain the terminal sign, so
a proof of (2.2) must use the explicit centered-Hahn values, their Rodrigues
factor, or their difference spectrum.

## 3. Ferrers consequence

Assume Target (2.2).  For a fixed starting index `k_0`, Gaussian elimination
on the leading minors constructs functions

```text
G_i(k) in span{B_(0,k),...,B_(i,k)}              (3.1)
```

that vanish at `k_0,...,k_0+i-1` and are nonzero at `k_0+i`.  This is the
jet analogue of the Newton basis.

Tensoring the corresponding constructions in `k` and `l` makes the matrix
on any translated Ferrers lower set triangular, exactly as in Theorem 2.1
of note 112.  Therefore (2.2) proves the pure Hahn-unit part of every
collision determinant.

The remaining amplitude factor

```text
(1+t)^|e|(2+t)^r                                (3.2)
```

varies with the collision point through (1.3) of note 112.  Its constant
term is nonzero, but a column-dependent unit cannot simply be discarded.
The final unpointed task is to show that the Newton ordering makes (3.2)
unitriangular relative to the tensor jet elimination, or to incorporate it
in an enlarged sign-regular array.

### TARGET AMPLITUDE-FERRERS-UNITRIANGULARITY

Prove that amplitude convolution by (3.2), on every collision Ferrers set,
preserves the nonzero diagonal obtained from the two Hahn jet arrays.  This
is a concrete finite determinant statement and is weaker than the failed raw
Casimir conjugation of note 113.
