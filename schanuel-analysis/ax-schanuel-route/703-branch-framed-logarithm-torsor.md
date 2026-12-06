# 703. Branch-framed logarithm torsor

## 1. The explicit torsor

Let

```text
K=Q(alpha_1,...,alpha_n),
T=Spec K[lambda,lambda^(-1),u_1,...,u_n].
```

Write its universal comparison matrix as

```text
C(lambda,u)=
[ lambda  u_1 ... u_n ]
[   0      1  ...  0   ]
[  ...                  ]
```

The group law is the semidirect product `G_m ⋉ G_a^n`:

```text
(lambda,u) (lambda',u') = (lambda lambda', u + lambda u').
```

The dimension is `n+1`, and the extension coordinates `u_i` are independent
over `K` at the generic point.

## 2. A selected branch point

Choose a branch `t_i` with `exp(t_i)=alpha_i` and set

```text
tau_t=(2*pi*i, t_1,...,t_n).
```

The branch-framed torsor is the pair `(T,tau_t)`, not the unmarked torsor `T`.
Changing the branch by `k in Z^n` acts by

```text
t_i -> t_i + 2*pi*i*k_i,
```

which is the integral monodromy action on the additive extension coordinates.
Thus the selected point is well-defined only after the branch framing is part
of the data.

## 3. Finite horizontal comparison

Let `W` be the algebraic exponential graph with coordinates `(x_i,y_i)` and
derivations

```text
delta_i = partial_(x_i) + y_i partial_(y_i).
```

For a relation polynomial `f` over `K`, define the finite comparison map on
jets by evaluation at the selected graph point `p=(t_i,alpha_i)`:

```text
H_t(delta^beta f) = (delta^beta f)(p).                       (3.1)
```

The identity is tautological but important: it is branch-labelled, and the
same branch `t` is used in both the point `p` and the torsor point `tau_t`.
The chain rule for `delta_i` proves that changing local coordinates on `T`
does not alter (3.1).

## 4. What this does and does not provide

The explicit model now supplies, without a generic-period theorem:

1. a number-field torsor model;
2. a selected branch comparison point;
3. the finite horizontal comparison identity through every prescribed `q0`;
4. the exact monodromy action on branch changes.

It does **not** supply the arithmetic functional `nu` required by AFT(q0).
Such a functional must annihilate the selected relation-jet coordinates while
leaving a faithful endpoint nonzero. Choosing evaluation at `tau_t` itself is
not an arithmetic functional, because `t_i` and `2*pi*i` are the periods whose
transcendence is being proved.

## 5. Arithmetic target after the geometric closure

Once Notes 700--702 eliminate the local reflected comparison obstructions, the
remaining AFT target can be stated entirely on this torsor:

```text
find an integral horizontal lattice Lambda in O(T),
an arithmetic functional nu: Lambda -> Kbar,
and a faithful endpoint e,
such that nu(H_t(delta^beta f))=0 for |beta|<=q0,
while e(tau_t) != 0 and the evaluation return square commutes.
```

This is the precise fixed-fibre arithmetic statement still needed for the
Ax--Schanuel contradiction.
