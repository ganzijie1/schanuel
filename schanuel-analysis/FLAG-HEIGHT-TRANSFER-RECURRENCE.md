# Height transfer and local symmetric-power blocks

## 1. State refinement of the colored excursions

For a flag monomial put `t_i=alpha_i+beta_i` and let

```text
h_i = 2(i+1)-sum_(j=0)^i t_j.
```

The monomial is allowed exactly when all `h_i>=0` and `h_(n-1)=0`, where
`n=A+1`. If the incoming height is `h` and the next height is `h'`, then

```text
t = h+2-h' >= 0,
0 <= h' <= h+2.                                      (1)
```

There are `t+1` colors, corresponding to

```text
p^alpha r^(t-alpha),       0<=alpha<=t.
```

Thus the one-step transfer weight is

```text
T_(h,h') = h+3-h'          if 0<=h'<=h+2,
             0             otherwise.                (2)
```

Starting with `M_0(0)=1`, define

```text
M_(k+1)(h') = sum_(h>=max(0,h'-2)) M_k(h) T_(h,h').  (3)
```

Then the flag-space dimension is exactly `M_n(0)`.

## 2. Highest-layer decomposition

Immediately before the final step, equation (1) and final height zero force
`t_last=h+2`. Therefore the number of allowed monomials whose highest
additive block has total exponent `t` is

```text
(t+1) M_(n-1)(t-2),        2<=t<=2n.                 (4)
```

For `A=2` this gives

```text
t:       2   3   4   5   6
count:  66  64  50  24   7,
```

exactly the distribution independently found in the support matching. For
`A=1,2,3` the complete decompositions are

```text
A=1: 9, 8, 5
A=2: 66, 64, 50, 24, 7
A=3: 633, 632, 525, 312, 147, 48, 9.
```

## 3. Representation-theoretic meaning

The `t+1` colors at one additive layer are not an arbitrary multiplicity:

```text
span{p^alpha r^(t-alpha)} = Sym^t(span{p,r}),
dim Sym^t(K^2) = t+1.                                 (5)
```

Hence the flag target is a path-indexed assembly of local `sl_2`
symmetric-power blocks. This is the missing combinatorial interface with the
local `sl_2` evaluation matrices in the Feigin--Makedonskyi fusion proof.

This does not yet identify the orbit-minor source with a Weyl module. It does
specify the exact graded pieces on which a local Casoratian transition matrix
must be surjective.

## 4. Inductive Fitting-ideal target

Filter the coefficient map by the height before the top additive layer. The
associated-graded target is the direct sum

```text
direct_sum_(h=0)^(2n-2) M_(n-1,h) tensor Sym^(h+2)(K^2).  (6)
```

The desired induction should construct, for every `h`, enough Plucker charts
whose local transition matrices cover the symmetric-power factor in (6).
Their Fitting ideals should generate `(1)` after inverting `q(q-1)` and the
Euler factors. Strictness of the height filtration would then lift the
surjectivity from the associated graded map to the full coefficient map.

This is more flexible than a single triangular basis and is compatible with
the exact multi-chart behavior observed at `A=2`.
