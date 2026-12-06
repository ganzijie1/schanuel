# The middle Newton surplus is exactly a Grassmannian Chow weight

Status: THEOREM for the Chow-weight identity and its Katz specialization;
ARITHMETIC INPUT for, but not by itself an application of, the
Evertse--Ferretti projective-variety theorem.

Let `V` have dimension `r`, let `Y=Gr(k,V)` in its Pluecker embedding

    Y subset P(wedge^k V),       N=binom(r,k),

and write `n=k(r-k)` and `D=deg(Y)`.  Give the basis vector `e_i` the
weight `a_i`, and the Pluecker coordinate indexed by a `k`-subset `J` the
induced weight

    w_J=sum_(j in J) a_j.                                      (1.1)

Put `C=max_J w_J`, `m=min_J w_J` and

    c_J=(C-w_J)/(C-m).                                         (1.2)

Thus `0<=c_J<=1`, as required in the normalization of Evertse--Ferretti
Theorem 2.1.

## 1. Exact Chow-weight identity

For every real tuple `a=(a_1,...,a_r)`,

    e_Y((w_J)_J)=(n+1)D (k/r) sum_i a_i.                       (1.3)

Indeed, the diagonal one-parameter subgroup with weights `a_i` acts on
`wedge^k V` with weights (1.1).  The Chow point of the Grassmannian is a
semi-invariant.  Its restriction to `SL(V)` has trivial character, while
the centre is determined by the fact that the Chow form has degree `D` in
each of its `n+1` blocks.  Hence its character is exactly the right-hand
side of (1.3).  Rational weights prove the formula algebraically; real
weights follow by continuity of the Chow weight.

Adding a constant `A` to all projective coordinate weights adds
`(n+1)DA` to the Chow weight.  Applying this to (1.2) gives

    E_Y(c)
      =e_Y(c)/((n+1)D)
      =(C-(k/r)sum_i a_i)/(C-m).                               (1.4)

This is an equality, not merely the general lower bound for Chow weights.

## 2. Katz slopes

Take

    a_i=e_i=i+v_7(i!),        0<=i<r,                          (2.1)

and `k=floor(r/2)`.  Since the `e_i` are increasing,

    C=sum_(i=r-k)^(r-1)e_i,
    m=sum_(i=0)^(k-1)e_i.                                     (2.2)

The numerator in (1.4) is precisely the Harder--Narasimhan surplus of
Note 976:

    C-(k/r)sum_(i<r)e_i=S_(r,k).                              (2.3)

Consequently

    E_Y(c)=S_(r,k)/(C-m)=1/2+O((log r)/r).                    (2.4)

The last equality follows from `e_i=(7/6)i+O(log r)`.  Thus the intrinsic
quadratic Katz surplus is exactly the amount by which the top Pluecker
coordinate lies below the normalized Chow mean after reversing the
weights.  It is not a raw determinant factor and it is invariant under a
common shift of all Newton slopes.

## 3. What this closes, and what it does not

For a fixed Grassmannian and fixed local weight system, (1.4) supplies the
exact exponent `E_Y(c)` appearing in Evertse--Ferretti, Theorem 2.1.  In
particular a top-tail coordinate point, whose only nonzero coordinate has
weight zero, has twisted height `1` and lies below
`Q^(E_Y(c)-delta)` for every fixed `delta<E_Y(c)` and sufficiently large
`Q`.

This does **not** make all coordinate `k`-planes simultaneously small for
one fixed weight system.  Changing which plane is the top tail changes the
weight system, exactly as in the fixed-form obstruction of Note 980.  Nor
does the projective-variety theorem turn the finite permutation packet
into a contradiction: Note 982 records the additional nonlinear
exceptional-set obstruction.

Primary source for the normalization and conclusion used here:
J.-H. Evertse and R. G. Ferretti, *A generalization of the Subspace
Theorem with polynomials of higher degree*, Theorem 2.1,
https://arxiv.org/abs/math/0408381.

The checker `tools/check_grassmannian_chow_newton_weight.py` verifies the
subset-weight identities, shift invariance, exact Katz ratios, and their
convergence to `1/2` in finite ranks.

