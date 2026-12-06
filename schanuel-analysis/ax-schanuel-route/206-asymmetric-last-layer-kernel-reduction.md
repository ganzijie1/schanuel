# Last-layer reduction for the asymmetric crossing

## 1. The last nonsaturated cutoff

Let `H_L` be the exact asymmetric crossing of note 205 and put

```text
T=H_L-1.                                                     (1.1)
```

The asymmetric source dimension is

```text
D=L(L+1)(2L+1)^2.                                           (1.2)
```

Assume the stable asymmetric central-interval formula from note 203 through
order `T-1`.  Then the coefficient map at cutoff `T` has rank `A_L(T)` and
kernel dimension

```text
c_L=D-A_L(T).                                                (1.3)
```

By the computation in note 205, if `L=4k+s`,

```text
s=0: c_L=7k(5k+1),
s=1: c_L=19k^2+13k+2,
s=2: c_L=(k+1)(3k+2),
s=3: c_L=17(k+1)(3k+2).                                    (1.4)
```

These are candidate dimensions under the stated strictness hypothesis.
Finite-source fold-back can enlarge the actual kernel.

## 2. Abstract last-layer lemma

Let

```text
J_T:V -> W_<T,
j_T:V -> W_T                                                  (2.1)
```

be the cumulative coefficient map and the new order-`T` layer.  Put
`K_T=ker J_T`.

### LEMMA 2.1 -- LAST-LAYER INJECTIVITY

The augmented map

```text
J_(T+1)=(J_T,j_T):V -> W_<T direct_sum W_T                  (2.2)
```

is injective if and only if

```text
j_T|K_T:K_T -> W_T                                           (2.3)
```

is injective.

### Proof

The kernel of (2.2) is exactly `ker J_T intersect ker j_T`, which is the
kernel of (2.3).  QED.

Consequently `ASYMMETRIC MAXIMAL RANK AT CROSSING` is equivalent to a
single `kappa_L`-column terminal rank problem at order `H_L-1`, where

```text
kappa_L=dim ker J_(H_L-1).                                   (2.4)
```

If the stable interval has no finite-source correction then
`kappa_L=c_L`; otherwise `kappa_L` is larger.

## 3. Bundle form

Use the angular projective line of note 83.  Before saturation, the
order-`q` asymmetric image is predicted to be

```text
S^c_r T^c_r H^0(P^1,O(2L-1+2q-2c_r)).                       (3.1)
```

The interval is still consecutive, but its degree is one less than in the
square case.  The same multiplication-by-the-angular-pencil argument as in
note 84 gives natural cohomology for the presentation kernel through the
last nonsaturated cutoff.  In its strongest form the kernel bundle splits

```text
K_T = O^c_L direct_sum O(-1)^(R-c_L).                        (3.2)
```

Only the constant summand contributes scalar kernel vectors under this
conditional splitting.  Therefore
the last-layer map is the bundle morphism

```text
theta_L:O^c_L -> O(2L-1+2T-2c_floor(T/B))                   (3.3)
```

followed by the one-sided central-row coordinates.  Lemma 2.1 says that
the crossing is maximal precisely when `theta_L` has rank `c_L` on global
sections.

This paragraph is conditional on asymmetric central-interval strictness;
it does not assume the desired terminal injectivity.

## 4. Terminal surplus

Under the stable interval count, the number of newly available one-sided
central rows is

```text
h_L(T)=c_L+e_L,                                              (4.1)
```

where `e_L=A_L(H_L)-D` is the overshoot

```text
s=0: e_L=k(29k+3),
s=1: e_L=(5k+1)(9k+4),
s=2: e_L=61k^2+69k+20,
s=3: e_L=(k+1)(13k+8).                                     (4.2)
```

Hence the terminal map (2.3) is a tall matrix with a quadratic row surplus.
The task is not dimensionally tight inside the final layer.

## 5. Spectral interface

Normalize `K_T` by its amplitude-edge coordinates as in note 169.  The
amplitude Wronskian on the edge is unimodular by note 146, while the
frequency operator is the finite Hahn/Jacobi operator of notes 147 and
156.  Under the asymmetric Gorenstein pairing of note 204, the two parity
checkerboards are exchanged.  Therefore the remaining determinant is a
paired endpoint evaluation of the constant kernel summand, not an arbitrary
multivariate interpolation determinant.

### TARGET ASYMMETRIC ENDPOINT CYCLICITY

Show that no nonzero vector in the actual kernel `ker J_(H_L-1)` is
annihilated by every order-`H_L-1` coefficient row.

Equivalently, construct a `kappa_L by kappa_L` nonzero minor of (2.3).  A valid
Hahn/Jacobi proof must retain the opposite-parity pairing of note 204 and
the finite fold-back at frequency degree `2L`; generic Jacobi positivity is
insufficient by note 119.

This target directly proves maximal rank at `H_L`, hence missing-edge
saturation at `Q_L`.  The central-interval analysis is used to model and
bound the residual kernel, but Lemma 2.1 itself does not depend on it.

## 6. Exact finite correction data

The checker

```text
tools/analyze-asymmetric-last-layer.py                         (6.1)
```

computes the actual old kernel and the rank gained in the last layer.  Over
`F_1000003` it gives

```text
L                         1    2    3    4    5
candidate c_L             2    2   34   42   34
actual kappa_L            2    4   34   42   34
last-layer rank gain      2    4   34   42   34.               (6.2)
```

Thus `L=2` disproves unconditional central-interval strictness at the last
nonsaturated cutoff, while last-layer injectivity itself holds in every
tested degree.  Formula (1.4) must not be used as the actual kernel dimension
without separately excluding finite-source fold-back.

### TARGET LAST-PRECROSSING NATURAL COHOMOLOGY

For every `L>=3`, prove

```text
kappa_L=c_L.                                                  (6.3)
```

This is weaker than asserting the one-sided central interval at every
earlier order: it asks only for the cumulative rank at the single cutoff
`H_L-1`.  Together with the exact `L=1,2` certificates, it supplies the
closed quadratic size needed by the endpoint minor of note 207.
