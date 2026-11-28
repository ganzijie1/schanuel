# T4 Pascal window and Newton strictness audit

## 0. Outcome

Complete consecutive Pascal windows are unimodular, and every consecutive
truncated window has saturated column image.  The normalized Newton diagonal
from level `u` to level `r` has exactly the factorial cost `r!/u!`.

These facts do not split the actual highest-coordinate kernel saturation into
independent complete and truncated blocks.  An exact half-rank example has a
nonzero residual although the raw truncated Pascal block has Smith exponent
zero.  The missing assertion is filtered strictness: all non-strictness must
be concentrated in one Bockstein connecting map, whose exponent must then be
bounded by `ceil(log_p T)`.

## 1. Newton bases preserve the highest-coordinate kernel

Put

```text
(x)_m=x(x-1)...(x-m+1).                               (1.1)
```

The transition from `1,x,...,x^(n-1)` to
`1,(x)_1,...,(x)_(n-1)` is integral unit lower triangular.  It therefore:

```text
- has determinant one;
- preserves every determinantal ideal of the Hasse matrix;
- preserves the highest coefficient because every (x)_m is monic;
- carries J_B(n) to the same one-dimensional kernel lattice. (1.2)
```

The normalized Newton polynomial

```text
binom(x,m)=(x)_m/m!                                   (1.3)
```

has leading coefficient `1/m!`.  Hence a strict advance of one Newton flag
from level `u` to level `r` changes its leading-coefficient ideal by exactly

```text
v_p(r!/u!)=sum_(u<j<=r) v_p(j).                       (1.4)
```

This is the factorial baseline.  Equation (1.4) is a graded statement; using
it for the saturated Hasse lattice requires strictness of the Newton
filtration.

## 2. Complete and truncated Pascal windows

For a starting index `s>=0`, define

```text
P_(q,s)=(binom(s+j,i))_(0<=i,j<q).                    (2.1)
```

Evaluation of the binomial basis at `q` consecutive integers, or successive
finite differences, gives

```text
det P_(q,s)=1.                                        (2.2)
```

More strongly, for `1<=k<=q`, the first `k` columns and first `k` rows form
`P_(k,s)`, again of determinant one.  Thus every consecutive truncated
Pascal window has saturated image and all its nonzero Smith factors are one.

Applied to the tail identity

```text
v_(a+1,i)=sum_(j>=i) binom(j,i)v_(a,j),               (2.3)
```

this proves that neither a complete coefficient window nor the unique raw
truncated coefficient window carries intrinsic `p`-torsion.

## 3. Why independent window charging is false

A tempting split assertion is:

```text
highest-kernel index
 = complete Newton diagonal cost
   + Smith exponent of the raw truncated Pascal window. (3.1)
```

The second term is always zero by Section 2.  Nevertheless, exact integer
Smith forms at the half-rank point

```text
(q,B,T,p)=(4,9,18,3),  q=2 ceil(T/B),                 (3.2)
```

give

```text
(D_9(18),D_10(18),D_9(19),D_10(19))=(9,9,14,13),
(alpha_9(18),alpha_10(18))=(5,4),
gain=1,
v_3(floor(18/9)!/floor(18/10)!)=v_3(2!/1!)=0.        (3.3)
```

Thus `gain-baseline=1` while the raw truncated Pascal Smith exponent is zero.
The residual is created by the non-transverse intersection of the tail image
with the old saturated relation lattice.  It is a Bockstein/extension effect,
not torsion of the coefficient window.

This does not refute the desired logarithmic inequality: here
`1<=ceil(log_3 18)=3`.  It refutes only the direct-sum or independent-block
proof of that inequality.

## 4. Dual integer-valued-polynomial formulation

Let

```text
I_B^q(n)={f in Q_p[x], deg f<n:
          f^[i](a) in Z_p for 0<=a<B, 0<=i<q}.        (4.1)
```

This is the dual lattice of `L_B(n)`.  Since

```text
J_B(n-1)=p^(alpha_B(n-1)) Z_p e_(n-1),               (4.2)
```

the exact leading-coefficient ideal is

```text
lc(I_B^q(n))=p^(-alpha_B(n-1)) Z_p.                  (4.3)
```

Adding endpoint `B` shrinks `I_B^q(n)` to `I_(B+1)^q(n)`, and the index of
their leading-coefficient ideals is exactly the moving gain.  The
Pascal-tail kernel lemma is therefore equivalent to

```text
length_Zp(lc(I_B^q(T+1))/lc(I_(B+1)^q(T+1)))
 <= v_p(r!/u!)+ceil(log_p T).                         (4.4)
```

This formulation makes the Newton baseline natural and isolates the problem:
leading coefficient is not automatically strict for the filtration obtained
by imposing successive Hermite-integrality conditions.

## 5. Corrected sufficient lemma

### Half-rank Newton-strictness with one Bockstein lemma

Filter the dual Hermite integer-valued-polynomial lattices in (4.1) by the
falling-factorial degree flag.  For `q>=2 ceil(T/B)`, the comparison
`I_(B+1)^q(T+1) subset I_B^q(T+1)` admits a filtered model satisfying:

1. every complete graded Newton step is strict and the total diagonal change
   from `u=floor(T/(B+1))` to `r=floor(T/B)` is `v_p(r!/u!)`;
2. all failure of strictness is carried by one connecting morphism attached
   to the unique incomplete Hermite block;
3. that connecting morphism is killed by `p^ell`, where
   `ell=ceil(log_p T)`.

The associated-graded diagonal and the one connecting map then give (4.4).
Unlike (3.1), this lemma allows a saturated intersection to create residual
torsion even though the raw Pascal window is unimodular.

What remains is to construct this filtration on the actual dual lattice and
prove item 3.  Window unimodularity proves the coefficient-level input but
does not prove filtered strictness.

## 6. Status

Proved:

```text
- falling-factorial unitriangularity and leading-coordinate preservation;
- exact Newton factorial diagonal (1.4);
- complete and truncated Pascal-window unimodularity;
- exact dual leading-coefficient ideal (4.3);
- independent window charging is false by (3.2)-(3.3).
```

Open:

```text
- Newton strictness with one Bockstein;
- the half-rank Pascal-tail kernel-index lemma;
- the mixed Monge bound and Schanuel's conjecture.
```

The checker verifies the symbolic identities and exact Smith example.  It
does not infer the open strictness statement from finite computation.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_pascal_window_newton_strictness.py
```

