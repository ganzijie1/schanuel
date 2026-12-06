# Exact cone shifts and the local two-periodic chart complex

## 1. Cone coordinates on coefficient rows

Let

```text
ell_(q,n)(F)=[w^q s^n]F.
```

Precomposition with multiplication by

```text
A=z_1=sw,       B=t=w,       C=z_2/a=w/s
```

acts on coefficient rows by

```text
A^* ell_(q,n)=ell_(q-1,n-1),
B^* ell_(q,n)=ell_(q-1,n),
C^* ell_(q,n)=ell_(q-1,n+1),                      (1.1)
```

where a row with negative radial index is zero.

### THEOREM 1.1 -- EXACT ROW-SHIFT CONE

The three row shifts commute and satisfy

```text
A^*C^*=(B^*)^2.                                   (1.2)
```

Hence the coefficient-row module is an exact module over

```text
R=K[A,B,C]/(AC-B^2),                               (1.3)
```

not merely an associated-graded approximation.

### Proof

Both sides of (1.2) send `ell_(q,n)` to `ell_(q-2,n)`.  All other
commutations follow by adding the two shift vectors in (1.1).

## 2. The matrix factorization on rows

Substitute the row shifts into the matrices of note 63:

```text
phi=[[-B,-C],       psi=[[ B, C],
     [ A, B]],           [-A,-B]].                 (2.1)
```

### COROLLARY 2.1 -- EXACT SHIFT MATRIX FACTORIZATION

On the infinite coefficient-row lattice,

```text
phi(A^*,B^*,C^*) psi(A^*,B^*,C^*)=0,
psi(A^*,B^*,C^*) phi(A^*,B^*,C^*)=0.              (2.2)
```

At `q=0`, the missing negative rows produce the finite boundary homology;
away from that radial boundary, (2.2) is the ordinary odd-Veronese
two-periodic complex.

## 3. Lower boundary chart

On the lower blowup put

```text
w=sz.
```

Then

```text
A=s^2z,       B=sz,       C=z.                    (3.1)
```

The matrices become

```text
phi=z J(s),       psi=-z J(s),
J(s)=[[-s,-1],
      [s^2,s]].                                    (3.2)
```

### THEOREM 3.1 -- CHART NILPOTENT EXACTNESS

Over `K[s]`,

```text
J(s)^2=0,
ker J(s)=im J(s)=K[s](1,-s)^T.                    (3.3)
```

### Proof

Direct multiplication gives `J^2=0`.  The equation
`J(f,g)^T=0` is `sf+g=0`, so every kernel vector is
`f(1,-s)^T`.  The second column of `J` is `-(1,-s)^T`, proving equality with
the image.

The upper chart has the reflected formula obtained by `s ->1/s` and
interchanging the two generators.

## 4. Frequency normal ordering

Let `Q=P(D_z)`.  The matrix `J(s)` is independent of `z`, so it commutes
with every frequency operator.  The only noncommuting factor in (3.2) is
multiplication by `z`.

For every `h>=1`,

```text
Q^h zJ
 =zJQ^h+hP'(D_z)Q^(h-1)J.                        (4.1)
```

### THEOREM 4.1 -- COUPLING AS MATRIX NORMAL ORDERING

The scalar multi-layer coupling of note 57 is the lowest-weight component
of the exact matrix normal-ordering identity (4.1).  All higher
same-chart coupling corrections are obtained by iterating (1.2) of note 70
on the single factor `zJ`.

### Proof

Use `[Q^h,z]=hP'Q^(h-1)` and commute `J` through all scalar operators.  On
the lowest-weight generator `(1,-s)^T`, (4.1) is precisely the combination
`Q^hT_(h+1)+hP'Q^(h-1)T_h`.

## 5. The local bicomplex

The lower-chart relation module is governed by two exact structures:

```text
vertical:   ... --zJ--> K[s,z]^2 --zJ--> K[s,z]^2,
horizontal: B primary Weyl--Appell lowering chains for Q.            (5.1)
```

The normal-ordering formula (4.1) is the connecting map between them.  Its
associated graded is the tensor product used in note 66.

### TARGET CHART-TOTAL-EXACTNESS

Form the total complex of (5.1), including the layerwise `ker Q^h` terms,
and prove that its only homology is:

1. the four first-block and two later-block chart chains already proved in
   note 56;
2. one extremal class on each chart in every odd Veronese shift;
3. the finite `q=0` vertex module computed by the Koszul complex of note 64.

The matrices and connecting map are now explicit.  What remains is a
homology calculation for a tensor product of a rank-one nilpotent complex
and finite Jordan chains.

## 6. Global gluing

The lower and upper complexes agree on the overlap by the reflection of
Theorem 3.1 in note 62.  If `CHART-TOTAL-EXACTNESS` holds, their Cech gluing
has no additional punctured-cone homology.  The only possible global
correction is supported at the vertex, where note 64 gives the exact
Koszul answer.

Thus `WEYL-VERONESE-CHAIN-LIFT` has been reduced to the explicit local
homology computation in Section 5 and its reflection-compatible gluing.
