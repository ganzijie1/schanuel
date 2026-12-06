# The positive Hahn--Newton entry formula

## 1. Positive power coefficients

In the quotient algebra `A_L` of note 106, expand

```text
X^m=sum_(k=0)^(2L) c_(m,k) p_k(X).              (1.1)
```

The centered Hahn recurrence gives

```text
c_(0,0)=1,
c_(m+1,k)=c_(m,k-1)+beta_(k+1)c_(m,k+1),        (1.2)
```

with the usual zero boundary convention.

### THEOREM 1.1 -- HAHN-WALK-POSITIVITY

Every `c_(m,k)` is nonnegative.  It is positive exactly when

```text
m>=k,       m-k is even.                         (1.3)
```

### Proof

Equation (1.2) is the path recurrence on the vertices `0,...,2L`; an up
edge has weight one and a down edge from `k` has weight `beta_k>0`.
Thus `c_(m,k)` is the total positive weight of length-`m` walks from `0`
to `k`.  Such a walk exists exactly under (1.3): take `k` up steps and use
backtracking pairs for the remaining even length.  The finite upper boundary
does not obstruct these walks.

## 2. Exact transformed matrix

Use the Newton amplitude basis of note 104 and the tensor Hahn basis of note
106.  A source column is labelled

```text
(e,r,k,l),
-L<=e<=L,       0<=r<=L-|e|,       0<=k,l<=2L.  (2.1)
```

Write

```text
(1+t)^|e|(2+t)^r=sum_h U_(e,r,h)t^h.             (2.2)
```

All `U_(e,r,h)` are positive for `0<=h<=|e|+r`.

### THEOREM 2.1 -- POSITIVE-ENTRY-FORMULA

The entry in row `(q,n)` and column `(e,r,k,l)` is

```text
sum_h U_(e,r,h) c_(u,k)c_(v,l)/(u!v!),           (2.3)
u=(q-r-h+n-e)/2,
v=(q-r-h-n+e)/2,                                (2.4)
```

where terms with nonintegral or negative `u,v` are omitted.  In particular,
every transformed entry is a nonnegative rational number.  It is positive
exactly when some `h` in the range of (2.2) makes

```text
u>=k, u-k even,       v>=l, v-l even.            (2.5)
```

### Proof

Equation (2.3) follows by taking the coefficient of `t^qz^n` in

```text
z^e t^r (1+t)^|e|(2+t)^r exp(t(az+b/z)),         (2.6)
```

then expanding `a^u` and `b^v` in the monic Hahn bases using (1.1).
The Newton and Hahn changes are invertible.  Positivity and the zero
criterion follow from Theorem 1.1 and (2.2).

The parity condition in (2.5) also gives

```text
n == e+k-l (mod 2),                              (2.7)
```

which is precisely the centered Krawtchouk block decomposition.

## 3. Exact computational checks

The tool `analyze-newton-staircase.py --hahn-walks --matrix-rank` constructs
(2.3) directly.  Modulo both `1000003` and `1000033` it gives

| `L` | square size | rank |
|---:|---:|---:|
| 1 | 36 | 36 |
| 2 | 225 | 225 |
| 3 | 784 | 784 |

The zero pattern alone has perfect matchings through `L=4`, of square sizes
`36,225,784,2025`.  It also has alternating cycles in every tested degree.
Consequently Hall's theorem proves only structural rank; it cannot rule out
determinant cancellation.

## 4. Planar-network reduction

Each factor `c_(u,k)` already has a planar path model on a finite strip, and
the amplitude coefficient `U_(e,r,h)` is a product of binomial path weights.
The entry (2.3) couples two Hahn paths by their common total time and angular
difference.

### SUPERSEDED TARGET COUPLED-HAHN-LGV-ORDERING

Construct a planar network, separately in the two parity sectors, whose
path matrix is the selected terminal Hahn--Newton matrix up to positive
diagonal scalings and unitriangular operations.  Order the boundary sources
and sinks so that the identity pairing is nonpermutable.  The
Lindstrom--Gessel--Viennot determinant formula will then express each parity
determinant as a positive sum over vertex-disjoint path families.

This target is stronger than a perfect matching and exactly addresses the
alternating cycles found above.  It is the current concrete form of
`JACOBI-PATH-STAIRCASE-REGULARITY`.

Note 109 shows that such an LGV ordering cannot exist uniformly for arbitrary
positive Jacobi weights.  Any successful construction must use the special
centered-Hahn relations, not only positivity of the individual paths.
