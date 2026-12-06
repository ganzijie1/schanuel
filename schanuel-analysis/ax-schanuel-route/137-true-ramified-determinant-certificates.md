# True ramified 3-adic determinant certificates

## 1. Why mixed characteristic matters

After the row/column scaling suggested by notes 126--127, use a uniformizer

```text
rho^2=3.                                          (1.1)
```

An amplitude-order-`h` contribution to a double-cover entry is

```text
rho^h c_h(e,r) 2^(-k-ell) D(k,a)D(ell,b),        (1.2)
```

where

```text
D(k,a)=3^a [s^a]h(s)^k in Z_3.                  (1.3)
```

The first residues of `D(k,a)` are the Cartier coefficients of note 136.
For higher precision, calculations must be performed in

```text
O=Z_3[rho]/(rho^2-3),                            (1.4)
```

not in an equal-characteristic power-series ring.  Carries such as
`2*2=1+rho^2` change higher obstruction maps.

## 2. Exact norm representation

Write an element of `O` as `a+b rho`.  Multiplication on the `Z_3` basis
`(1,rho)` is represented by

```text
a+b rho  |->  [[a,3b],
                [b, a]].                         (2.1)
```

Thus an `N` by `N` terminal matrix `M` over `O` gives a `2N` by `2N`
matrix `NormMat(M)` over `Z_3`.  Its determinant is

```text
det NormMat(M)=Norm_(O/Z_3)(det M).              (2.2)
```

Because `Norm(rho)=-3`,

```text
v_3(det NormMat(M))=v_rho(det M).                (2.3)
```

Therefore a nonzero determinant modulo `3^P` with valuation `<P` is a
rigorous certificate for the original ramified determinant.

## 3. Exact coefficient construction

Put

```text
H(U)=tanh(sqrt(3U))/sqrt(3U)=sum c_n U^n.         (3.1)
```

The differential equation for `tanh` gives the exact recurrence

```text
c_0=1,
(2n+1)c_n=-3 sum_(i+j=n-1)c_i c_j.              (3.2)
```

Each `c_n` is 3-integral.  Taking powers of (3.1), multiplying coefficient
`a` by `4^(-a)`, and using

```text
D(k,a)=4^(-a)[U^a]H(U)^k                         (3.3)
```

constructs (1.3) exactly modulo `3^P`.  Formula (1.2), summed over all
allowed amplitude orders, then gives the two components `a,b` in (2.1).

The checker implementing this construction is

```text
tools/verify-ramified-determinant.py.             (3.4)
```

It uses exact rational recurrence (3.2), modular inverses of denominators
prime to three, and a composite-modulus determinant.  No floating point or
equal-characteristic carry approximation occurs.

## 4. Certified determinants

The exact outputs are

```text
L=1:
 N=36,   precision P=30,
 v_rho(det M)=6,
 leading unit=1 mod 3;

L=2:
 N=225,  precision P=300,
 v_rho(det M)=292,
 leading unit=1 mod 3.                            (4.1)
```

The angular-parity factorization of note 132 splits these valuations as

```text
L=1: 2+4=6,
L=2: 146+146=292.                                (4.2)
```

Since the displayed valuations are strictly below the modulus precision,
both terminal determinants are rigorously nonzero over characteristic zero.

The equal-characteristic digit diagnostic had suggested valuation `196`
for `L=2`; (4.1) disproves that value and confirms that mixed-characteristic
carries are essential.

For `L=3`, each angular sector has source size `392`.  Direct elimination in
the ramified DVR, implemented after the original norm-matrix experiments,
gives

```text
angular-even: v_rho(det M)=1452, leading unit=1 mod 3;
angular-odd:  v_rho(det M)=1448, leading unit=1 mod 3;
total:        v_rho(det M)=2900.                 (4.3)
```

The even certificate uses coefficient precision `3^800`, hence available
ramified precision `rho^1600`; the odd certificate uses `3^1200`, hence
`rho^2400`.  Both displayed valuations lie strictly below their available
ramified precision.  The checker asserts at every elimination step that the
computed quotient times the pivot equals the eliminated entry modulo the
working precision.

The direct checker is

```text
tools/verify-ramified-dvr-elimination.py.         (4.4)
```

It avoids the `784` by `784` norm matrix and proves terminal saturation for
`L=3` as well as reproducing all `L=1,2` valuations.

## 5. Finite determinacy lemma

### LEMMA 5.1 -- DVR PERTURBATION STABILITY

Let `A` be a full-rank matrix over a DVR with Smith exponents `nu_i`.  If

```text
A'=A mod rho^P,       P>max_i nu_i,              (5.1)
```

then every lift of `A'` has the same Smith exponents.

### Proof

Write `A=U diag(rho^nu_i)V`.  A perturbation `E` divisible by `rho^P`
satisfies

```text
A+E=U diag(rho^nu_i)(I+F)V,                      (5.2)
```

where every entry of `F` lies in the maximal ideal because
`P>max nu_i`.  Hence `I+F` is invertible.

This lemma can replace a full norm determinant when the true mixed-
characteristic Smith exponents are computed by a carry-aware lifting
algorithm.  The current equicharacteristic multi-digit tool does not meet
that hypothesis.

## 6. Remaining all-degree problem

The exact certificates prove terminal saturation for `L=1,2,3`.  For an
all-`L` theorem one needs either:

1. a carry-aware ramified Smith recursion whose obstruction maps are
   identified with the Koszul--Veronese complex; or
2. a direct norm-determinant factorization valid for every `L`.

The deterministic Cartier automaton remains the first associated-graded
layer of either proof, but it cannot by itself close the determinant.
