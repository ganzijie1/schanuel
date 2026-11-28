# Origin-jet monomial seed and Hermitian extension audit

Date: 2026-11-28

## 0. Verdict

There is a useful rank-one reduction of the Archimedean part of
`ActiveAdjacentPrimitiveSmallSplitting`.  Work first in the restricted box

```text
E^-=span_Z{Z^iW^j:0<=i<=A-q, 0<=j<=B}.
```

If `P in E^-` has exact origin order `T`, then

```text
P,ZP,...,Z^(q-1)P                                  (0.1)
```

are `q` independent classes in the full quotient `F_T/F_(T+q)`, and their
coefficient norms are exactly the norm of `P`.  Thus one short exact-order
seed supplies all `q` Archimedean directions without the derivative-orbit
cost.

The integral conclusion is weaker.  If `c=J_T(P)`, the adjacent determinant
of (0.1) is exactly

```text
c^q F_(T,q),
F_(T,q)=product_(a=0)^(q-1) (T+a)!/T!.             (0.2)
```

Writing `d_adj=Delta_(T+q)/Delta_T` for the full-box adjacent Smith index,
the index of the seed packet in the actual adjacent image lattice is

```text
[J_[T,T+q)(F_T):J_[T,T+q)(span_Z{Z^aP})]
   =|c|^q F_(T,q)/d_adj.                            (0.3)
```

This index need not be one.  At the active scales its universal factorial
term has

```text
log F_(T,q)=(q(q-1)/2)log T+O(q^3/T)
            =N^(6/5+o(1)),                         (0.4)
```

which is larger than the `N^(1+o(1))` individual-height scale.  It is an
index, not a coefficient-height cost, and may cancel against `d_adj`; it
cannot be discarded or charged twice.

The graded-content plateau theorem provides a better integral compiler than
the monomial packet.  Put `g_s=Delta_(s+1)/Delta_s`.  The chain
`g_s|g_(s+1)` splits `[T,T+q-1]` into constant plateaux.  One generator at
the end of each plateau, followed by its `D`-derivative orbit, gives an exact
basis of the full adjacent image lattice with no saturation.  Consequently
the monomial packet is useful as a zero-cost Archimedean comparison and as a
warning about factorial content, but the production height target is the
rank-one extension estimate below at every plateau end.

For the restricted rank-one seed problem, the Bost--Kunnemann extension
distance, Christoffel norm and Smith content admit one exact formula.  Put

```text
M=J_T^-, r=the T-th jet row,
Pi=I-M^t(MM^t)^(-1)M,
kappa_T=r Pi r^t,
a_T=Delta_(T+1)(J_(T+1)^-)/Delta_T(J_T^-).          (0.5)
```

Then `r(F_T^-)=a_T Z`.  If `s_perp=a_T Pi r^t/kappa_T` is the real
orthogonal lift and

```text
delta_T=min{||P-s_perp||_2:P in F_T^-, rP=a_T},     (0.6)
```

the shortest primitive exact-order seed has the exact squared norm

```text
H_seed^2=a_T^2/kappa_T+delta_T^2.                   (0.7)
```

Moreover `a_T/sqrt(kappa_T)` is precisely the intrinsic covolume of the
rank-one Hermitian quotient.  Hence the three proposed charges are now
separated without ambiguity, but no current theorem bounds (0.7) by
`exp(N^(1+o(1)))`.  Mahler perfectness proves rational nonvanishing, while
Bombieri--Vaaler controls an unmarked homogeneous minimum; neither bounds
the affine extension distance `delta_T`.

```text
MONOMIAL_SEED_GIVES_Q_RATIONAL_DIRECTIONS:          PROVED
MONOMIAL_ORBIT_ADDED_COEFFICIENT_HEIGHT:            ZERO
MONOMIAL_PACKET_DETERMINANT:                        c^q F_(T,q)
EXACT_PACKET_INDEX_FORMULA:                         PROVED
FACTORIAL_LOG_INDEX_ACTIVE_POWER:                   6/5
RANK_ONE_QUOTIENT_COVOLUME:                         a_T/sqrt(kappa_T)
SEED_NORM_PYTHAGOREAN_EXTENSION_FORMULA:            PROVED
ACTIVE_SHORT_PRIMITIVE_SEED:                        OPEN
MONOMIAL_PACKET_ALWAYS_PRIMITIVE:                   FALSE
PLATEAU_SEED_EXTENSION_FORMULA:                     PROVED
SHORT_GRADED_CONTENT_GENERATORS:                    OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Triangular monomial packet

For `f(z)=P(z,e^z)`, multiplication by `Z^a` becomes multiplication by
`z^a`.  The ordinary derivative identity is

```text
(d/dz)^n(z^a f)(0)=(n)_a f^(n-a)(0).               (1.1)
```

Suppose `f^(k)(0)=0` for `k<T` and `f^(T)(0)=c!=0`.  In adjacent row
`n=T+b`, the column belonging to `Z^aP` is

```text
(T+b)_a f^(T+b-a)(0).                              (1.2)
```

It vanishes for `b<a`; on `b=a` it equals

```text
(T+a)_a c=((T+a)!/T!)c.                            (1.3)
```

The adjacent matrix is triangular, so multiplying (1.3) proves (0.2).
The degree restriction gives

```text
deg_Z(Z^aP)<=A-q+q-1=A-1,                          (1.4)
```

and shifting coefficients by `a` places preserves both the coefficient
`l_1` norm and the coefficient sup norm exactly.

Let `I=J_[T,T+q)(F_T)` in the full coefficient box and let `I_P` be the
image of (0.1).  Standard determinantal-divisor calculus gives

```text
[Z^q:I]=d_adj,             [Z^q:I_P]=|c|^qF_(T,q).
```

Since `I_P subset I`, multiplicativity of indices proves (0.3).  In
particular, the quotient in (0.3) is automatically an integer for every
literal seed; this divisibility is a useful consistency check on any
proposed seed construction.

## 2. Exact rank-one Hermitian quotient

Assume `M` and `[M;r]` have row ranks `T` and `T+1`.  The Euclidean
orthogonal projector onto `ker_R M` is the matrix `Pi` in (0.5).  Therefore
the squared dual norm of `r|ker M` is

```text
||r|ker M||_*^2=r Pi r^t=kappa_T.                  (2.1)
```

The least-norm real vector in `ker M` with `rP=a_T` is consequently
`s_perp`, and

```text
||s_perp||_2^2=a_T^2/kappa_T.                      (2.2)
```

Every integral primitive lift is uniquely `s_perp+u` with `u in ker r`
inside `ker M`.  Orthogonality gives

```text
||s_perp+u||_2^2=||s_perp||_2^2+||u||_2^2,         (2.3)
```

and minimizing (2.3) proves (0.7).  The second summand is exactly the
distance of the orthogonal splitting to the integral-splitting torsor in
this rank-one Bost--Kunnemann extension.

The intrinsic quotient norm has an independent determinant verification.
For a full-row-rank integer matrix `U`, the primitive kernel lattice obeys

```text
covol(ker_Z U)=sqrt(det(UU^t))/Delta_rank(U).       (2.4)
```

Schur complementation gives

```text
det(J_(T+1)^- (J_(T+1)^-)^t)
 /det(J_T^- (J_T^-)^t)=kappa_T.                    (2.5)
```

Taking the ratio of (2.4) for `T` and `T+1`, and using the definition of
`a_T`, yields

```text
covol(F_T^-)/covol(F_(T+1)^-)=a_T/sqrt(kappa_T).   (2.6)
```

Thus Smith content and the Christoffel residual must be combined as in
(2.6).  Bounding them separately can miss their cancellation.

## 3. Active factorial audit

For `q=o(T)`, Taylor expansion of `log(T+s)` gives

```text
log F_(T,q)
 =sum_(a<q)sum_(s=1)^a log(T+s)
 =(q(q-1)/2)log T+O(q^3/T).                        (3.1)
```

With `q=N^(3/5+o(1))` and `T=N^(27/20+o(1))`, the main power is `6/5`
and the error power is `9/5-27/20=9/20`.  Dividing the main logarithm by
`q` gives only `N^(3/5+o(1))`; nevertheless such averaging is legitimate
only after an integral saturation theorem distributes the packet index.
An abstract rational saturation does not control the coefficient heights
of the resulting representatives.

Small exact examples show that the residual index is real, not just a
formal possibility:

```text
(A,B,T,q)    a_T^-   d_adj                 F_(T,q)   packet index
(4,2,4,2)       2    4  (Smith 2,2)              5       5
(6,3,7,3)       2    384 (Smith 2,8,24)         576      12
(7,4,9,3)      24    13824 (Smith 24,24,24)     1100    1100.
```

Here `a_T^-` is the primitive tail content in the restricted box.  Even a
primitive seed packet can therefore miss the full adjacent lattice by a
nontrivial and nonuniform index.

## 4. Alignment with graded-content plateaux

The rank-one calculation of Section 2 is not restricted to the narrow box.
Apply it in the full coefficient box at level `s`.  With

```text
Pi_s=I-J_s^t(J_sJ_s^t)^(-1)J_s,
kappa_s=j_s Pi_s j_s^t,
s_s^perp=g_s Pi_s j_s^t/kappa_s,
delta_s=min{||P-s_s^perp||:P in F_s,j_s(P)=g_s},    (4.1)
```

the shortest graded-content generator has exactly

```text
H_s^2=g_s^2/kappa_s+delta_s^2.                      (4.2)
```

For a window `[T,T+q-1]`, the required seed set is

```text
S={s:T<=s<T+q-1 and g_s!=g_(s+1)} union {T+q-1}.    (4.3)
```

The terminal index is essential: a completely constant window has no
content jump but still needs one seed.  Combining (4.2) with the exact
plateau-orbit theorem gives the equivalent metric form

```text
ShortGradedContentGenerators
 <=> max_(s in S) log sqrt(g_s^2/kappa_s+delta_s^2)
       <=N^(1+o(1)).                                (4.4)
```

Here `g_s/sqrt(kappa_s)` is the intrinsic Hermitian quotient norm and
`delta_s` is its Bost--Kunnemann integral extension distance.  Thus neither
an average slope nor a determinant estimate can be substituted for (4.4).
The plateau theorem solves the multi-rank Smith assembly exactly; (4.4) is
the remaining Archimedean/inhomogeneous input.

In the finite packet `(A,B,T,q)=(3,4,8,3)`, the contents are
`(16,48,48)`, so (4.3) is `{8,10}`.  This also illustrates why the target
cannot be phrased as generators only "at content jumps": the terminal seed
at level ten is required although `g_9=g_10`.

## 5. Exact remaining inequalities for the monomial alternative

The rank-one route closes the Archimedean seed selection precisely if one
proves

```text
RankOneRestrictedSeedExtension:
  log(a_T^2/kappa_T+delta_T^2)<=2N^(1+o(1)).        (5.1)
```

To turn the monomial packet into `ActiveAdjacentPrimitiveSmallSplitting`,
one additionally needs a same-object saturation theorem for

```text
R_(T,q)=(a_T^q F_(T,q))/d_adj,                     (5.2)
```

showing that saturation can be performed without losing the height saved
by (5.1).  This extra saturation problem is avoided by the derivative
plateau compiler, provided (4.4) is proved.  Perfectness only proves
`kappa_T>0` over `Q`; average Bost slope
does not bound `delta_T`; and the determinant identity (2.6) controls a
rank-one product but not the affine closest-vector term.  These are the two
precise missing inequalities, rather than a generic appeal to a short right
inverse.

## 6. Reproduction

Run

```powershell
python computations/check_t4_origin_jet_monomial_seed_extension.py
```

The checker verifies the triangular packet identity in literal ordinary
coordinates, the exact packet index in the three displayed examples, the
Christoffel/Schur/covolume identities, the Pythagorean splitting formula,
the plateau-end alignment, and the active exponent calculation.
