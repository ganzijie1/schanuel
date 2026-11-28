# Mahler adjacent rank-one factorization

## 1. Adjacent perfect-system transfer

Let `A(z|rho)` be Mahler's normalized type-I approximation matrix for a
perfect system of `b` functions.  Increase one profile coordinate,

```text
rho'=(rho_1+1,rho_2,...,rho_b),
P(z|rho'/rho)=A(z|rho')A(z|rho)^(-1).                (1)
```

Mahler's explicit formulas in Sections 32--33 show that `P` has degree one
and, after putting the changed coordinate first, has the block form

```text
P(z)= [ z+alpha   beta ],
      [ gamma       I  ].                            (2)
```

Here `beta` is a row, `gamma` is a column, and the lower-right block is the
identity.  The determinant quotient for adjacent profiles is

```text
det P(z)=z                                             (3)
```

when all approximation points are the origin.

Primary source: K. Mahler, *Perfect systems*, Compositio Math. 19 (1968),
Sections 30--34, especially the displayed formulas on pp. 135--137:
https://www.numdam.org/article/CM_1968__19_2_95_0.pdf

## 2. Exact elementary-modification factorization

Taking the Schur complement of the identity block in (2) and using (3)
gives

```text
alpha=beta gamma.
```

Consequently

```text
P(z)
 = [1 beta] [z 0] [1 0    ].                        (4)
   [0   I ] [0 I] [gamma I]
```

Thus an adjacent Mahler profile change is exactly two constant shears around
one rank-one multiplication by `z`.  It is not a full Wronskian inversion.
After a permutation, the same statement holds when any profile coordinate
is increased.

For exponential functions `1,e^z,...,e^(Bz)`, perfectness therefore equips
the origin-filtered coefficient spaces with a chain of rank-one elementary
modifications.  This is the structural mechanism required by the
rank-one certificate quotient: only the changed boundary line carries the
new origin factor; all other directions are transported by shears.

## 3. Consequence for the Pluecker problem

Over a field, (4) proves that successive Mahler profiles have identical
primitive exterior data away from one boundary direction.  It also explains
the finite certificates: the flag target can be reached by composing sparse
adjacent moves instead of inverting one complete confluent Wronskian.

Over an integral lattice one cannot simply demand that the two shears in (4)
be small separately.  The exponential system exhibits large reciprocal
weights in the two factors, as the next section makes explicit.  The useful
object is the coupled factorization and its primitive Pluecker ratio, not
either shear by itself.

## 4. Exact equal-profile coefficients

Take the spectrum `0,1,...,B`, an equal profile
`rho=(n,...,n)`, and increase coordinate `c`.  Put

```text
d_j=product_(ell!=j)(j-ell)=(-1)^(B-j) j!(B-j)!.
```

Direct partial-fraction construction of the type-I approximants gives, for
`h!=c`,

```text
gamma_h=-(d_h/d_c)^n,
beta_h =n/(c-h) (d_c/d_h)^n,                         (5)
beta_h gamma_h=n/(h-c).                              (6)
```

Thus an individual shear can have logarithmic height `Theta(nB)`: endpoint
and central values of `d_j` differ by an exponential factor in `B`.  This
rules out the proposed strategy of making every adjacent shear separately
small or integral at subcritical cost.  At the same time, the dangerous
Vandermonde powers cancel exactly between the paired shears in (6).

`computations/mahler_exponential_adjacent_audit.py` reconstructs Mahler's
matrices from the defining origin conditions and verifies (2)--(6) exactly
for the audited profiles.

## 5. Balanced spectral gauge theorem

The cancellation in (6) extends to every profile, not only equal ones.  For
the spectrum `0,1,...,B`, define

```text
w_j(rho)=rho_j! product_(ell!=j)(j-ell)^rho_ell,
S_rho=diag(w_0(rho),...,w_B(rho)).                   (7)
```

The same partial-fraction calculation gives, when coordinate `c` is
increased,

```text
R_c(rho;z)=S_rho^(-1) P_c(rho;z) S_rho,

R[h,c]=-1,                              h!=c,
R[c,h]=rho_h/(c-h),                     h!=c,
R[c,c]=z+sum_(h!=c) rho_h/(h-c),
R[h,k]=delta_(h,k),                     h,k!=c.       (8)
```

Thus every exponentially large spectral Vandermonde weight is a removable
diagonal gauge.  The only denominators in the balanced adjacent transfer are
node distances, so they are all cleared by

```text
L_B=lcm(1,...,B),       log L_B=O(B).                (9)
```

The change of gauge between adjacent profiles is itself diagonal and local:

```text
w_c(rho+e_c)/w_c(rho)=rho_c+1,
w_h(rho+e_c)/w_h(rho)=h-c,             h!=c.        (10)
```

Hence a moving balanced lattice introduces only one additive factorial chain
and spectral-distance factors, rather than the raw `Theta(AB)` height of the
Mahler leading-coefficient normalization.  Formula (8) is verified directly
from the defining origin equations by
`computations/mahler_exponential_adjacent_audit.py`.

## 6. Correct remaining arithmetic lemma

The required statement must use the balanced lattices (7) before passing to
the primitive adjacent Pluecker quotient.  It then has to show that the
diagonal gauge changes (10) contribute the exponent of one additive
factorial chain and one spectral `L_B`, not their determinant product over
all profile coordinates.  The surviving costs may include the harmonic
entries in (8), the block Hermite denominator, and one boundary factorial,
but not the separate heights of `beta` and `gamma`.

Together with the block vector `Hx=D e_r`, such a coupled cancellation theorem
would lift the `O(A log A)` associated-graded cost through the Mahler flag
while paying it once.  Compatibility with translated Roy jets and curve
reduction would then remain; generic full interpolation inversion is neither
needed nor affordable.
