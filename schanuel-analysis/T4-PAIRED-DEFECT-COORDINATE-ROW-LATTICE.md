# T4 paired translated defect: coordinate row-lattice theorem

## Scope

This note concerns the actual translated relation family with

```text
M=2, E=3, R=B=1.
```

It strengthens the previous statement that the combined colour/jet readout
has Smith factors `1^q,2^q`.  Smith factors determine an abstract quotient,
but do not by themselves identify the row lattice in the native relation
coordinates.  Here that coordinate lattice is determined exactly.

This is not yet a complete signed four-face complex or an identification with
the full production endpoint.

## 1. Translation symbol

Order the two relation coordinates in each cell by the two local translated
relations, and interleave the two colour and two jet readout rows.  The
combined readout is the lower block-Toeplitz truncation of

```text
J(z) = J0 + z J1 + z^2 J2,

J0 = [ -2  -5 ]    J1 = [  4   8 ]    J2 = [  0   0 ]
     [  4  -2 ]         [ -2   0 ]         [  0   8 ]
     [  2   2 ]         [ -4  -2 ]         [  2  -1 ]
     [  4   2 ],        [ -4  -4 ],        [ -2   2 ].
```

Call its finite `4q x 2q` truncation `J_q`.

## 2. Explicit local row combinations

Define the following `2 x 4` polynomial matrix of degree two:

```text
Q(z) =
[ -990-1112z-z^2    746+7z^2    -977-758z-56z^2   -752-543z-56z^2 ]
[  701+788z+z^2    -528-5z^2     693+538z+40z^2    532+385z+40z^2 ].
```

Direct integer multiplication gives the exact identity

```text
Q(z) J(z) = diag(2,1).                              (2.1)
```

No division or rational change of basis occurs in (2.1).  Let `Q_q` be the
lower block-Toeplitz truncation of `Q(z)`.  Polynomial convolution then gives,
for every `q>=1`,

```text
Q_q J_q = diag(diag(2,1),...,diag(2,1)).            (2.2)
```

The bandwidth is two cells and is independent of `q`.  Equation (2.2) also
handles the first and last two cells: lower truncation introduces no negative
cell, while all positive-degree coefficients of the product in (2.1) vanish.
There is therefore no hidden boundary correction.

## 3. Exact coordinate row lattice

Let `e_(s,0),e_(s,1)` be the native relation coordinates in cell `s`.  Every
entry in the first column of each of `J0,J1,J2` is even.  Thus

```text
Row_Z(J_q) <= direct_sum_(s=0)^(q-1)
              (2 Z e_(s,0) + Z e_(s,1)).           (3.1)
```

Conversely, (2.2) explicitly places every generator `2e_(s,0)` and
`e_(s,1)` in `Row_Z(J_q)`.  Hence

```text
Row_Z(J_q) = direct_sum_(s=0)^(q-1)
              (2 Z e_(s,0) + Z e_(s,1)).           (3.2)
```

This proves, in the original coordinate system and not merely up to unimodular
equivalence,

```text
Z^(2q) / Row_Z(J_q) = (Z/2Z)^q,
Smith(J_q) = diag(1^q,2^q),
exponent = 2.
```

The `2` is paid once as an exponent owner; it is not multiplied into `2^q`.
The displayed certificate has degree/bandwidth two and fixed coefficient
norms (`row l1 <= 5998`, `column l1 <= 3593`), independent of `q`.

## 4. What this does and does not close

Closed for this translated abstract relation packet:

- the exact native-coordinate row lattice;
- an all-`q` integral generator certificate;
- boundary compatibility of that certificate;
- the fixed largest Smith factor `2`.

Still not supplied here:

- a signed four-face differential with `d^2=0`;
- an integral lift through synchronized source growth;
- identification of this abstract relation packet with the full actual
  production endpoint;
- compatibility with the augmentation and returned-face maps;
- a same-object weighted Gram bound.

The executable certificate is
`computations/t4_paired_defect_coordinate_row_lattice.py`.
