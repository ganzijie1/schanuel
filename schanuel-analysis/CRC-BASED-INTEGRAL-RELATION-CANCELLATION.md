# Based integral relation cancellation for CommonRoyCertificate

Date: 2026-11-25

## 1. Purpose and exact scope

The coordinate Koszul theorem proves unit Smith data for a special split
relation complex.  A fixed non-coordinate prime needs a more flexible
interface: a based finite free resolution (for example a Schreyer or
mapping-cone resolution), strict integral truncation, a saturated normal-form
lattice, and a controlled endpoint filtration.

This note isolates sufficient hypotheses under which:

1. the common relation bulk cancels integrally in adjacent presentations;
2. no bulk Smith factor remains;
3. the endpoint relation obstruction is killed by `D_p^L_p`;
4. that finite divisor belongs to the same rank-one quotient used by
   `CommonRoyCertificate`.

These are sufficient hypotheses, not automatic consequences of primeness.

## 2. Based integral relation-resolution interface

Fix a relation model `p` and a finite window `N`.  A
`BasedIntegralRelationResolution(p,N)` consists of the following data.

### BIR-1. Saturated target

There is a finite free lattice

```text
R_N^sat = span_Q(im(S_<=N -> S_Q/p_Q))
          intersect S/(p_Q intersect S),             (2.1)
```

with a chosen basis containing the primitive constant `1`.  The raw image of
bounded-degree integral polynomials may be smaller and is not a substitute.

### BIR-2. Based finite free resolution

There is an augmented complex of finite based free abelian groups

```text
0 -> C_m -> ... -> C_1 -> C_0 --rho_N--> R_N^sat -> 0 (2.2)
```

which is exact over `Z`.  The bases, differentials, augmentation, and signs
are part of the data.  Exactness only over `Q` is insufficient.

It follows from (2.2), rather than being an extra assumption, that every
nonzero Smith factor of each differential in this complete finite complex is
one.  Indeed, every cokernel is either `R_N^sat` or the image of the next
differential, hence is free.

### BIR-3. Strict filtration and window closure

The resolution has the multiplier/jet/Rees filtration used by the orbit map,
and every differential is strict on the retained window:

```text
d(F_s C_k)=im(d) intersect F_s C_(k-1).              (2.3)
```

Every retained cell has all of its forward differential in the window or in
an explicitly listed endpoint.  Truncating a free resolution without (2.3)
can create artificial homology and nonunit Smith factors.

### BIR-4. Chain lift and evaluation augmentation

The Roy differential has a chain lift through (2.2), including its lower
filtered terms.  At the selected relation point `z`, evaluation is a chain
augmentation

```text
epsilon_z:C_0 -> C,
epsilon_z d_1=0,
epsilon_z=epsilon_R rho_N,
epsilon_R(1)=1.                                     (2.4)
```

Thus relation boundaries and later source syzygies are killed by the same
evaluation used in the certificate diagram.

### BIR-5. Common based bulk

After taking forward closure of the constant row, low strands, relation
endpoints, and returned window faces, the adjacent presentations have exact
sequences

```text
0 -> E_A -> K_A -> N_bulk -> 0,
0 -> E_B -> K_B -> N_bulk -> 0.                      (2.5)
```

The quotient is literally the same based integral complex `N_bulk`, not just
a rationally quasi-isomorphic complex.  The inclusions are primitive and the
quotient bases agree.  This is the mapping-cone form of common-bulk
cancellation.

### BIR-6. Endpoint Bockstein filtration

Let `T_rel` be the finite relation endpoint obstruction group; it need not be
cyclic.  It has a filtration

```text
0=F_0 subset F_1 subset ... subset F_L_p=T_rel       (2.6)
```

such that

```text
D_p F_i subset F_(i-1)                               (2.7)
```

for one fixed structural integer `D_p`.  Equivalently every graded quotient
`F_i/F_(i-1)` is killed by `D_p`.  The filtration length must be proved from
the fixed resolution and the universal window.  In the current T4 ledger the
target bound is

```text
L_p <= ell(a-1)+beta_p+O_p(1).                       (2.8)
```

### BIR-7. Adjacent cyclic consumer

The surviving certificate quotient has rational rank one and the induced
constant-line image is

```text
im(Q_N -> Z*1)=a_N Z*1.                              (2.9)
```

There is an exact consumer sequence

```text
T_rel -> Z/a_N Z -> T_0 -> 0,                        (2.10)
```

and `D_0 T_0=0`.  Thus the image of `T_rel` is precisely the relation part of
the cyclic constant obstruction, while `T_0` contains the other endpoint
factors.  This hypothesis states where the resolution output is consumed; a
bound on an unrelated cokernel is not enough.

## 3. Integral bulk cancellation theorem

Under BIR-1--BIR-5, the common bulk in (2.5) contributes neither a finite
Smith defect nor an independent determinant-line factor to the adjacent
ratio.

The reason is exact and based.  Multiplicativity of determinant lines gives

```text
det K_A = det E_A tensor det N_bulk,
det K_B = det E_B tensor det N_bulk.                 (3.1)
```

The two copies of `det N_bulk` are the same based line and cancel.  At every
prime, the corresponding mapping cone contains the common block
`Cone(id_N_bulk)`, which has an integral contraction and torsion one.  No
denominator from a localized homotopy is inserted into the certificate.

The primitive inclusions in (2.5) are essential.  A rational decomposition
or a non-saturated sublattice can leave a finite index even when the rational
complex is contractible.

## 4. Bockstein exponent theorem

From (2.7), induction gives

```text
D_p^i F_i=0,
D_p^L_p T_rel=0.                                    (4.1)
```

This is the complete Bockstein argument: multiplying once lowers the
filtration by one, so `L_p` multiplications reach zero.  It controls the
**exponent**, not the order, of a potentially noncyclic endpoint group.

For `x in Z/a_N Z`, the class of `D_0 x` in `T_0` is zero, so `D_0 x` comes
from `T_rel`.  Equation (4.1) then kills it after multiplication by
`D_p^L_p`.  Because the middle group in (2.10) is cyclic, BIR-7 implies

```text
a_N divides D_0 D_p^L_p.                            (4.2)
```

Thus the relation-prime finite-place contribution is compressed to
`D_p^L_p` without a Hilbert-rank power.  Equation (4.2) is not valid merely
from a length bound on some ambient cokernel; the filtered group must map to
the cyclic obstruction in (2.9).

One copy of `D_p` is false in general.  The cyclic extension `Z/8Z` has a
three-step filtration whose graded pieces are killed by `2`, while the whole
group has exponent `2^3`.  Splitting over every DVR, or vanishing of the
relevant Bockstein maps, is an additional hypothesis required to replace
`D_p^L_p` by `D_p`.

## 5. CommonRoyCertificate output

BIR-1--BIR-7 provide the finite relation component of

```text
CommonRoyCertificate(p,N):
  Phi_N:F_N -> R_N^sat,
  Q_N=Phi_N^(-1)(Z*1)/ker(Phi_N),
  im(Q_N -> Z*1)=a_N Z*1,
  a_N | D_0 D_p^L_p,
  epsilon_z Phi_N descends to Q_N.                   (5.1)
```

The same `Phi_N`, primitive constant, and augmentation must be retained when
the T2 metric is attached.  The relation cancellation theorem does not by
itself prove:

1. the T2 structured matrix is this `Phi_N`;
2. the pullback Gram metric has subcritical distortion;
3. every evaluated column lies in Roy's small-value box;
4. `rank Q_N=1` for the actual orbit--jet map;
5. the final Gate I inequality.

It is therefore a finite-place supplier to CommonRoyCertificate, not a proof
of Gate I.

## 6. Non-coordinate, non-principal exact prototype

Let

```text
S=Z[X,Y,Z],
psi:S -> Z[t],
psi(X)=t^3, psi(Y)=t^4, psi(Z)=t^5.                  (6.1)
```

The kernel is the prime toric ideal

```text
p=(f_1,f_2,f_3),
f_1=Y^2-XZ,
f_2=YZ-X^3,
f_3=Z^2-X^2Y.                                       (6.2)
```

It is neither principal nor a coordinate ideal.  Its Hilbert--Burch/Schreyer
complex is

```text
0 -> S(-13) direct_sum S(-14) --d_2-->
     S(-8) direct_sum S(-9) direct_sum S(-10) --d_1--> S,

d_1=(f_1,f_2,f_3),
d_2 columns=(Z,-Y,X) and (X^2,-Z,Y).                 (6.3)
```

The weights are `wt(X,Y,Z)=(3,4,5)`.  The signed identities are

```text
Z f_1-Y f_2+X f_3=0,
X^2 f_1-Z f_2+Y f_3=0.                              (6.4)
```

Truncation by weighted degree is a direct sum of homogeneous pieces, so it
does not cut through a differential.  The normal-form augmentation sends a
monomial `X^aY^bZ^c` to `t^(3a+4b+5c)`; its target is a free semigroup
lattice with primitive constant.

The exact checker
`computations/crc_hilbert_burch_prime_prototype.py` uses cutoff `18` and
obtains

```text
rank C_2 -> rank C_1 -> rank C_0 -> rank H_0
       7          30          40          17,

rank d_2=7,
rank d_1=23,
every nonzero Smith factor of d_1,d_2 is 1,
H_1=H_2=0 over Z,
H_0 is saturated.                                   (6.5)
```

Evaluation at the nonzero relation point

```text
t=2, (X,Y,Z)=(8,16,32)                              (6.6)
```

factors through the same normal-form lattice and kills every relation
boundary.  A small source map with columns `2,3,X,Y,Z` has rank-one constant
preimage quotient, positive generator `a=1`, and descended evaluation.

The checker separately verifies the `D_p=2,L_p=3` cyclic Bockstein example
with exponent `8`.  That example illustrates theorem (4.1); it is not
claimed to be the torsion of the monomial-curve prototype, whose displayed
finite resolution is saturated and has relation index one.

## 7. Strict non-extrapolation boundary

The prototype and theorem do not show that every prime ideal satisfies
BIR-1--BIR-7.  In particular:

1. a Schreyer resolution over `Q` may require denominators over `Z`;
2. a prime `p_Q` does not make an arbitrary integral model saturated;
3. truncation can destroy exactness unless the filtration is strict and
   forward closed;
4. a Groebner basis need not be monic in the chosen integral chart;
5. different adjacent presentations may have only rationally isomorphic,
   rather than identically based, bulk complexes;
6. the fixed resolution shifts do not automatically prove (2.8) for the Roy
   orbit filtration;
7. graded pieces killed by `D_p` need not form a split extension;
8. annihilating an ambient endpoint group does not bound `a_N` unless the map
   to the cyclic constant obstruction is part of the diagram;
9. finite Smith cancellation does not control the archimedean basis-change
   norm.

The next general theorem must construct BIR-1--BIR-7 for every fixed relation
prime in the actual orbit--jet/Rees window and then identify that endpoint
with T2.  The Hilbert--Burch prototype proves that the interface handles a
genuine higher-syzygy prime beyond coordinate and principal ideals; it does
not supply that uniform construction.
