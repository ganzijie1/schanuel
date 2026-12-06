# Explicit Smith factors of the coordinate-edge Jacobi operator

## 1. Tridiagonal coefficients

On a coordinate amplitude edge, note 147 gives

```text
J_L(t^h)
 =-2h t^(h-1)+(2L-3h)t^h+(L-h)t^(h+1),
0<=h<=L.                                        (1.1)
```

For the monic characteristic-polynomial recurrence attached to this
tridiagonal matrix, the diagonal coefficients are

```text
b_h=2L-3h,                                      (1.2)
```

and the recurrence products are

```text
lambda_h=(-2h)(L-h+1)=-2h(L-h+1),
1<=h<=L.                                        (1.3)
```

The sign is immaterial for Smith height. Miller--Stanton's theorem works
over the universal polynomial ring and does not require positive
specialization.

## 2. Exact invariant factors

### THEOREM 2.1 -- EDGE JACOBI SMITH FORM

The moment/Gram lattice of the edge recurrence has special Smith factors

```text
d_0=1,
d_s=product_(h=1)^s lambda_h
   =(-2)^s s! L!/(L-s)!,       1<=s<=L.        (2.1)
```

### Proof

Apply Theorem 1.1 of note 193 to (1.2)--(1.3), then multiply the elementary
factors:

```text
product_(h=1)^s h=s!,
product_(h=1)^s(L-h+1)=L!/(L-s)!.
```

This gives (2.1). QED.

### COROLLARY 2.2 -- EDGE MAXIMUM SLOPE

For every `s<=L`,

```text
log|d_s|<=2s log(2L)=O(L log L).                (2.2)
```

The same bound holds place by place after extension to the fixed number
field and after any integral monic change of the two polynomial flags.

## 3. Compatibility with the actual amplitude edge

The edge amplitude basis

```text
B_r(t)=(1+t)^(L-r)(2+t)^r
```

has coefficient determinant `+/-1` by Theorem 3.1 of note 146. Hence its
change to the Taylor lattice is integral unimodular and contributes no
Smith factor or Arakelov degree. Note 147 proves `J_LB_r=rB_r`, so the
endpoint vector is cyclic and the spectrum is the distinct set
`0,...,L`.

Consequently, once the single-edge restriction of the terminal kernel is
identified with a consecutive edge primary band, both required facts are
already exact:

```text
pointed endpoint minor !=0,
pointed quotient height=O(L log L).             (3.1)
```

The first follows from note 156 and the second from (2.2).

## 4. Reduced all-degree gate

Combining notes 169, 193, and this note, the rank-two terminal arithmetic
problem is reduced to two purely integral comparison statements:

1. `MISSING-EDGE RECTANGLE SATURATION`: any one amplitude edge detects the
   entire terminal kernel;
2. the detected image is a consecutive primary band for (1.1), with the
   first quota row mapped to its endpoint coordinate.

No further spectral theorem, Smith-form estimate, or amplitude-edge height
bound remains.

