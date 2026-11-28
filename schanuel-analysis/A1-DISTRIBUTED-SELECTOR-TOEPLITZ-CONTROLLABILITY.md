# The `A=1` distributed selector as a Toeplitz controllability problem

## 0. Scope and status

This note replaces a growing list of minor computations by one exact
all-`B` reduction.  It treats additive degree `A=1`, spectral colors
`j=0,...,B`, two jets per node, the base nodes `m=0,...,B`, and one extra
node `m=B+1`.

The main result is an equivalence:

```text
the selector matrix is right-unimodular over Q[U]
    <=>
the vector 1 is cyclic for one explicit (B+1) x (B+1) Toeplitz matrix D_B.
```

The reduction is proved for every `B`.  Exact computations in this note
verify cyclicity through `B=5`, and symbolic formulas over `Q(q)` are obtained
through `B=4`; those bounded computations alone are not an all-`B` theorem.
The subsequent analytic theorem
`A1-TOEPLITZ-CONTROLLABILITY-DETERMINANT.md` proves cyclicity for every
`B>=1` and every real `q>1` by strict total positivity.  The closed product
formula, balanced right-inverse height, the general-`A` selector lemma, and
Schanuel's conjecture remain open.

## 1. The base square block

Put `n=B+1`, `q_j=2^j`, and define

```text
V_(j,m)=q_j^m,             0<=j,m<n,
M=diag(0,...,B),           J=diag(0,...,B),
T=V M V^(-1).
```

Permute the rows so that additive orders `0` and `1` form two blocks, and
permute the columns so that jet orders `0` and `1` form two blocks.  The
`2n x 2n` selector matrix on the base nodes is then exactly

```text
H_0(U) = [ V       J V        ] .                       (1.1)
         [ U V M   V+U J V M  ]
```

Right multiplication by `diag(V^(-1),V^(-1))` gives

```text
[ I    J       ] .                                      (1.2)
[ U T  I+U J T ]
```

Subtracting `UT` times the upper block row from the lower block row reduces
the base determinant to

```text
det H_0(U) = det(V)^2 det(I+U C),
C=J T-T J.                                               (1.3)
```

This explains the nonconstant square determinant: the base square chart
fails exactly at the reciprocals of the nonzero eigenvalues of `-C`.

## 2. One extra node and the PBH reduction

Take the jet-zero column at the extra node `m=n` and set

```text
v=(q_0^n,...,q_(n-1)^n)^t.
```

After the same transformations, its upper and lower blocks are `v` and
`Unv`.  The lower row operation from (1.3) changes the latter to

```text
U z,                 z=(nI-T)v.                          (2.1)
```

Therefore the full rectangular matrix has row rank over a value of `U` iff

```text
[ I+U C | U z ]                                           (2.2)
```

has row rank `n`.  At `U=0` this is automatic.  For `U!=0`, failure means
that some nonzero left eigenvector of `C`, with eigenvalue `-1/U`, is
orthogonal to `z`.  The PBH controllability criterion consequently gives
the all-parameter equivalence

```text
H_(B+2,2)(U) has full row rank at every U in Qbar
  <=> (C,z) is controllable
  <=> det[z,Cz,...,C^B z] != 0.                           (2.3)
```

For a polynomial matrix over the PID `Q[U]`, full row rank at every
algebraic value is equivalent to its maximal minors generating the unit
ideal.  Thus (2.3) is exactly the desired right-unimodularity criterion, not
just a generic-rank test.  The unused jet-one column at the extra node can
only add another maximal minor and is unnecessary for this equivalence.

## 3. Elimination of the Vandermonde matrix

Let

```text
P(X)=product_(r=0)^(n-1) (X-q_r).
```

The operator `T=VMV^(-1)` takes the value vector of a polynomial of degree
less than `n` to the value vector of `X d/dX` applied to that polynomial.
The interpolation remainder of `X^n` at the roots `q_j` is `X^n-P(X)`.
Hence (2.1) has the closed form

```text
z_j=q_j P'(q_j),                                          (3.1)
```

which is nonzero because the nodes are distinct.

For `i!=j`, Lagrange differentiation gives

```text
T_ij = q_i P'(q_i) / ((q_i-q_j)P'(q_j)).                 (3.2)
```

Let `Z=diag(z_0,...,z_(n-1))`.  Combining (3.1)--(3.2) yields

```text
D=Z^(-1) C Z,
D_ii=0,
D_ij=(i-j)q_j/(q_i-q_j)=(i-j)/(2^(i-j)-1).               (3.3)
```

Moreover `Z^(-1)z=1`.  The required determinant is therefore, up to the
nonzero factor `det Z`,

```text
K_B=det[1,D1,D^2 1,...,D^B 1].                           (3.4)
```

The entries depend only on `i-j`, so `D` is Toeplitz.  This is the promised
fixed-dimensional algebraic target.  It is now closed for real `q>1` by the
strict-total-positivity theorem cited above.

The same derivation works with geometric nodes `q_j=q^j`, replacing (3.3)
by

```text
D_ij=(i-j)/(q^(i-j)-1).                                  (3.5)
```

## 4. Exact bounded evidence

For `q=2`, exact rational arithmetic gives

| `B` | `K_B` |
|---:|:---|
| 1 | `-1` |
| 2 | `-1/9` |
| 3 | `1/2401` |
| 4 | `1/37515625` |
| 5 | `-6561/333160561500390625` |

For an indeterminate `q`, direct symbolic elimination gives

```text
B=1: -1,
B=2: -(q-1)^2/(q+1)^2,
B=3:  (q-1)^8/(q^2+q+1)^4,
B=4:  (q-1)^20/((q^2+1)^6 (q^2+q+1)^4).
```

The numerator exponent follows `B(B^2-1)/3` in the displayed cases, and the
denominators suggest a cyclotomic product.  Those observations are discovery
data only.  A proof must derive the product or otherwise establish cyclicity;
interpolation from these values would be circular.

The Toeplitz matrix also has the rank-two displacement identity

```text
Q D Q^(-1)-D = J 1 1^t-1 1^t J,   Q=diag(1,q,...,q^B),  (4.1)
```

and is diagonally symmetrizable.  These are plausible inputs for a direct
controllability determinant proof, but neither identity alone proves (3.4).

## 5. Consequence for the Common--Roy branch

The all-`B` theorem `K_B!=0` settles right-unimodularity for this exact
`A=1`, one-extra-node selector family.  It does not settle general additive
degree `A`, nor the balanced height estimate for a polynomial right inverse.
Its value is that it closes a genuine arithmetic-algebraic atom: the
remaining obstruction is no longer an unspecified gcd of exponentially many
minors, but quantitative height and higher additive layers.

Run

```powershell
python computations/check_a1_distributed_selector_toeplitz_controllability.py
```

to verify the block reduction, Lagrange conjugation, bounded exact
determinants, and the stated symbolic formulas.
