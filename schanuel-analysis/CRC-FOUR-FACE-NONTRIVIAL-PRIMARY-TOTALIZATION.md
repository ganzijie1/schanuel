# Four-face same-object totalization with a nontrivial primary consumer

Date: 2026-11-25

## 1. Exact verdict

For the homogeneous principal relation

```text
g=2X-t
```

in degree `T>=1`, the complete finite signed four-face complex, the integral
relation presentation, the labelled constant, the evaluation row, the Smith
modulus, and a prototype Euclidean Gram quotient fit in one based endpoint
matrix.  Its cyclic consumer is nontrivial:

```text
coker(Phi_T) = Z/2^T Z.
```

The factor `2^T` is not an artificially adjoined cyclic summand.  It is the
index of the actual labelled constant `t^T` inside the primitive free quotient
of the same integral relation complex.

This closes the missing nontrivial `S`-primary test for this finite principal
prototype only.  It is not an arbitrary-prime result, an adjacent-window
theorem, a Roy smallness estimate, or the actual T2 metric comparison.

## 2. The relation lattice and its actual constant defect

Use the degree-`T` monomial basis

```text
e_k=t^(T-k)X^k,              0<=k<=T.
```

The degree-`T` multiples of `2X-t` form the columns

```text
d_rel(k)=2e_(k+1)-e_k,       0<=k<T.                 (2.1)
```

Appending `e_T` to `d_rel` gives an integral unimodular matrix.  Thus

```text
coker(d_rel)=Z[e_T],
[e_k]=2^(T-k)[e_T],
[e_0]=2^T[e_T].                                      (2.2)
```

In particular, the `2^T` defect is already present before any Smith
calculation: it is the coordinate of the actual labelled constant
`e_0=t^T` in the primitive quotient basis `e_T=X^T`.

## 3. Signed four-face totalization

Let

```text
K_2=Z^4 -> K_1=Z^12 -> K_0=Z^9
```

be the complete four-face complex from the WMTT audit.  Its eight named
lower/upper multiplier/jet faces have an explicit integral contraction onto
the constant coordinate of `K_0`.

Totalize it, with Koszul signs, against (2.1).  The resulting complex has

```text
T_3=Z^(4T)
 -> T_2=Z^(16T+4)
 -> T_1=Z^(21T+12)
 -> T_0=Z^(9T+9).                                    (3.1)
```

The checker verifies both square-zero identities and explicitly totalizes
the two integral contractions.  Hence

```text
H_0(Tot)=Z,
H_i(Tot)=0 for i>0,
```

and every nonzero Smith factor of the three total differentials is `1`.
The homology generator is the constant `K_0` coordinate tensored with `e_T`.

## 4. One original-lattice endpoint, not a direct-sum consumer

Write `d_tot:T_1->T_0` for the total degree-one boundary and lift the labelled
constant `e_0` into the constant coordinate of `K_0`.  Define

```text
Phi_T = [ d_tot | 1_K tensor e_0 ]
      : Z^(21T+13) -> Z^(9T+9).                      (4.1)
```

This is the only endpoint matrix.  There is no extra target summand and no
separately attached map to `Z/2^T Z`.  Passing (4.1) to the already computed
homology quotient sends its last column to

```text
[e_0]=2^T[e_T].
```

Therefore

```text
coker(Phi_T)=Z[e_T]/Z[2^T e_T]=Z/2^T Z.              (4.2)
```

This also proves the Smith form for every `T>=1`:

```text
SNF(Phi_T)=diag(1,...,1,2^T).                        (4.3)
```

The cleared evaluation row is

```text
epsilon=(constant augmentation on K_0)
        tensor [2^T,2^(T-1),...,2,1].                (4.4)
```

It annihilates `d_tot`, sends the last column of (4.1) to `2^T`, and takes
value `1` on the primitive row corresponding to `e_T`.  Consequently
reduction of (4.4) modulo `2^T` induces an isomorphism

```text
coker(Phi_T) -> Z/2^T Z,                             (4.5)
```

not merely a map to an externally selected cyclic group.

Delete that primitive `e_T` row from `Phi_T` and call the result `B_T`.
Since the coefficient of that row in the primitive annihilator (4.4) is
one, projection of `ker(epsilon)` onto the remaining coordinates is
unimodular.  Hence

```text
Delta(B_T)=1,       Delta(Phi_T)=2^T,
a_T=Delta(Phi_T)/Delta(B_T)=2^T.                     (4.6)
```

Thus Smith, the oriented cyclic consumer, and evaluation all arise from the
same original-lattice endpoint.

## 5. Same-matrix prototype Gram

For `T=3`, the endpoint is a `36 x 76` integer matrix.  Exact arithmetic gives

```text
SNF(Phi_3)=diag(1^35,8),
Delta(B_3)=1,       Delta(Phi_3)=8,
covol(Q_3)^2
 =8^2 det(B_3 B_3^T)/det(Phi_3 Phi_3^T)
 =22.                                                    (5.1)
```

Both Gram determinants in (5.1) use literal rows of (4.1), so no isomorphic
replacement or separately normalized quotient enters the computation.

This is only a finite Euclidean prototype.  It does not identify (5.1) with
the weighted 45-dimensional T2 mode-color metric and supplies no asymptotic
distortion estimate.

## 6. What is and is not closed

The construction proves, for this principal prototype:

```text
complete signed four-face totalization             PROVED;
integral contraction and unit boundary Smith       PROVED;
same-original-lattice nontrivial SL-6 consumer     PROVED;
one constant-evaluation/Smith/prototype-Gram endpoint PROVED;
actual Roy-column CRC-6 identity and smallness      OPEN;
one-copy finite cost log(a_T)=T log 2               PROVED.
```

It does not prove:

1. the ambient conormal-defect cancellation required for an arbitrary
   Schanuel relation prime;
2. literal common-bulk identity for two actual adjacent Roy windows;
3. Roy all-box smallness for columns of `Phi_T`;
4. comparison with the actual T2 weighted Gram or subcritical distortion;
5. Gate I or Schanuel's conjecture.

The methodological gain is narrower but reusable: **a localized valuation
label should be recovered by inserting the actual labelled constant into the
fully totalized original-lattice endpoint, then deriving the cyclic consumer
as its cokernel.  A cyclic group attached afterward is not evidence.**

## 7. Exact checker

Run

```text
python computations/crc_four_face_nontrivial_primary_totalization.py
```

The checker uses exact integer/rational arithmetic.  It verifies `T=1,2,3`
and computes (5.1) at `T=3`; the displayed contraction and quotient formulas
are defined for every `T>=1`.
