# Perturbed interpolation curves restore nonvanishing

## 1. Correction to the scalar-line claim

For `m>1`, the scalar curve

```text
t |-> (t c,exp(t c))
```

is not Zariski dense in `G_a^m x G_m^m` over `C`: its additive projection
lies in the complex line `C c`. Therefore the nonvanishing assertion in the
original version of note 43 did not follow from Zariski density.

This does not destroy the multicenter construction. The scalar line can be
perturbed away from the interpolation nodes while preserving every imposed
zero and the rational anchor.

## 2. A node-preserving perturbation

Let

```text
h_N(t)=product_(j=0)^N (t-j).
```

For `w in C^m`, define

```text
z_w(t)=t c+h_N(t)w,
g_(P,w)(t)=P(z_w(t),exp(z_w(t))).
```

Then

```text
z_w(j)=j c       for j=0,1,...,N.
```

In particular,

```text
g_(P,w)(0)=P(0,1).
```

Suppose the relative jet conditions of note 43 hold. The multivariable
entire function

```text
F_P(z)=P(z,exp(z))
```

has all partial derivatives of total order `<T` equal to zero at `z=kc`,
because

```text
partial_z^alpha F_P(kc)=D^alpha P(kc,exp(kc)).
```

Composition with any holomorphic curve through `kc` therefore gives a zero
of order at least `T`. Hence `g_(P,w)` has zeros of order at least `T` at
`1,...,N` for every `w`.

## 3. Generic arbitrarily small perturbations are nonzero

### LEMMA 3.1

Let `P` be a nonzero Laurent polynomial. In every neighborhood of `0` in
`C^m` there is a `w` for which `g_(P,w)` is not identically zero.

### Proof

The functions `exp(nu dot z)`, for distinct integer vectors `nu`, are
linearly independent over `C[z]`. Consequently

```text
F_P(z)=P(z,exp(z))
```

is not identically zero on `C^m`.

Assume instead that `g_(P,w)` is identically zero for every `w` in some
open neighborhood `U` of zero. Choose a complex number `t_0` outside
`{0,...,N}`. Since `h_N(t_0)!=0`, the set

```text
{t_0 c+h_N(t_0)w : w in U}
```

is open in `C^m`. The assumed identities would make `F_P` vanish on this
open set, hence identically, a contradiction. QED.

No arithmetic property of `w` is required: it is part of the auxiliary
analytic path, not a coefficient of `P` and not the value used in the
product formula.

## 4. Growth on the Jensen disk

Fix a disk radius `R>N`. On `|t|<=R`,

```text
|h_N(t)| <= (R+N)^(N+1).
```

By Lemma 3.1 choose a nonvanishing parameter satisfying

```text
0<||w|| <= delta (R+N)^(-(N+1))
```

for any fixed `delta>0`. Then

```text
||h_N(t)w|| <= delta
```

throughout the disk. If `P` belongs to the box `A_L`, the standard monomial
estimate gives

```text
log ||g_(P,w)||_R
 <= h_sigma(P)+C_c L R+O_m(L log(R+2)+L delta+log dim A_L).
```

Thus the perturbation changes only lower-order/bounded terms. It does not
replace the main exponential type `tau=O_c(L)` by a degree-`N` growth cost,
because `w` is chosen after `R` and is exponentially small in `N log R`.
There is no height cost for this choice.

## 5. Corrected multicenter conclusion

### THEOREM 5.1 (analytic nonvanishing gate)

Let a nonzero algebraic-coefficient `P` satisfy all relative jet conditions
of note 43 and suppose `P(o)!=0`. For every `R>N` there is an entire
one-variable function `g_(P,w)` such that:

1. `g_(P,w)(0)=P(o)`;
2. it has a zero of order at least `T` at every `1,...,N`;
3. it is not identically zero;
4. its disk growth has the same leading bound `O_c(LR)` as the original
   scalar restriction.

Therefore the two-radius argument of note 42 remains valid after replacing
the scalar restriction by this node-preserving perturbation. No projective
genericity assumption on `[c_1:...:c_m]` is needed.

The remaining unproved gate is still exact anchor consistency
`P(o)!=0`; this note closes only the analytic nonvanishing issue.
