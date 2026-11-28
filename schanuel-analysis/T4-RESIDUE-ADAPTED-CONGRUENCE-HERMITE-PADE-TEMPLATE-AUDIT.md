# T4 residue-adapted congruence-constrained Hermite--Pade template

Date: 2026-11-28

## 0. Verdict

At the active scales

```text
A=N^(6/5+o(1)),
B=N^(3/5+o(1)),
T=Theta(N^(27/20)/log N),
R=N^(33/50+o(1)),
```

there is a natural residue-adapted Hermite--Pade template which preserves a
labelled relative class of exact order two and is stable on its coefficient
class modulo 16.

Write

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,
L=partial_Z+W partial_W,
J_T(P)=((L^hP)(0,1))_(0<=h<T),
K_Z=ker_Z J_T.
```

Define the marked exact template

```text
K_Z^mark={P in K_Z:
          p_1(0)=0 mod 2,
          p_1'(0)=0 mod 2,
          p_1(1)=1 mod 2}.                           (0.1)
```

For every `P` in (0.1), its old/new three-jet orbit under

```text
S(P)=P(Z+1,2W)
```

has a labelled class of exact order two. The detector is the coefficient of
`Z^0W^1` modulo two. Every polynomial congruent to `P` coefficientwise modulo
16 retains this certificate.

The analytic side is better than the preceding audits suggested. If a member
of (0.1) lies in the declared coefficient box `log H<=N`, then exact origin order `T`
forces the whole non-origin Roy disk halo to be

```text
exp(-c N^(27/20)+o(N^(27/20)))                       (0.2)
```

for some `c>0`. The reason is the Taylor-tail margin

```text
T >> B R,
27/20-(3/5+33/50)=9/100.                             (0.3)
```

Thus the non-origin halo is not an independent obstruction once exact order,
active bidegree, and short coefficient height belong to the same polynomial.

What remains open is precisely the marked affine minimum

```text
mu_mark(A,B,T)=min{||P||_infinity:P in K_Z^mark}.     (0.4)
```

One needs `log mu_mark<=N` (up to the already declared fixed normalization)
uniformly at the active scales. Ordinary
homogeneous Siegel lemma proves a vector of height `exp(N^(9/10+o(1)))` in
`K_Z`, but it does not force that vector into the nonzero parity coset (0.1).
Finite exact models show that (0.1) is nonempty, but no all-parameter parity
transversality theorem is currently proved.

```text
RESIDUE_ADAPTED_EXACT_TEMPLATE:                    DEFINED BY (0.1)
RELATIVE_ORDER_TWO_MARK_ON_TEMPLATE:               PROVED
COEFFICIENT_MOD16_STABILITY:                       PROVED
EXACT_ORDER_PLUS_SHORT_HEIGHT_IMPLIES_ROY_HALO:    PROVED
HOMOGENEOUS_EXACT_KERNEL_SIEGEL_EXPONENT:          9/10
MARKED_AFFINE_SIEGEL_BOUND:                        OPEN
FINITE_MARKED_EXACT_MODELS:                        PROVED
ACTIVE_SAME_OWNER_TEMPLATE_EXISTS:                 OPEN ONLY AT (0.4)
SCHANUEL_PROVED:                                   FALSE
```

## 1. Three objects which must not be identified

Let `Lambda_(A,B)` be the coefficient lattice of the active box. There are
three different kernels or owners.

### 1.1 Exact integral kernel

```text
K_Z=ker(J_T:Lambda_(A,B)->Z^T).                     (1.1)
```

This is saturated because the target is torsion-free. A vector in `K_Z` has
literal origin order at least `T`.

### 1.2 Modulo-16 kernel

```text
K_16=ker(J_T mod 16) subset Lambda_(A,B)/16Lambda.  (1.2)
```

In general

```text
image(K_Z mod 16) subsetneq K_16.                    (1.3)
```

The difference is measured by the Bockstein class

```text
beta_16(g)=[J_T(g)/16] in coker J_T.                 (1.4)
```

The fixed Hurwitz-null mask already gives finite examples where (1.4)
vanishes and examples where it does not. Membership in (1.2) is therefore not
an exact Hermite--Pade lift.

### 1.3 Roy-small owner

Let `Body_N` denote the actual coefficient and disk-evaluation body. The
owner required by the final argument is

```text
S_N=K_Z intersect Body_N.                            (1.5)
```

The desired object lies in `S_N` and has reduction in the marked set. A short
vector in another copy of the kernel, a marked vector outside the body, or a
mod-16 vector with nonzero Bockstein cannot be substituted for it.

## 2. Exact jet matrix and capacity

In coefficient order `(i,j)`, the matrix of `J_T` is

```text
J[h;(i,j)]=(h)_i j^(h-i) if h>=i,
            0               if h<i.                  (2.1)
```

The exponential functions form a perfect system, so `J_T` has row rank `T`
when

```text
D=(A+1)(B+1)>=T.                                     (2.2)
```

At the active exponents,

```text
D=N^(9/5+o(1)),       D/T=N^(9/20+o(1)) log N.       (2.3)
```

Hence the exact kernel has rank `D-T`, much larger than `T`. This is genuine
Hermite--Pade capacity, unlike multiplication by `Z^r` or by Hurwitz masks,
whose attainable order is only `O(A+B)`.

## 3. Universal order-two certificate

Put

```text
a_k=L^kP,
b_k=S L^kP,              0<=k<=2,
c=b_2/2.                                              (3.1)
```

### 3.1 The half-column is always integral

On the `W^0` block, `b_2` is the second ordinary derivative of an integral
polynomial after translation. Every coefficient of a second derivative is
divisible by two. On the `W^j` block with `j>=1`, substitution `W->2W`
supplies the factor `2^j`. Therefore

```text
b_2 in 2 Lambda_(A,B)                                (3.2)
```

for every integral `P`, without an origin hypothesis.

### 3.2 Fixed character

Let

```text
chi(Q)=[Z^0W^1]Q mod 2.                              (3.3)
```

If the first two congruences of (0.1) hold, then

```text
chi(a_0)=chi(a_1)=chi(a_2)=0.                        (3.4)
```

Indeed these values are respectively

```text
p_1(0),
p_1'(0)+p_1(0),
p_1''(0)+2p_1'(0)+p_1(0),                            (3.5)
```

and every coefficient of `p_1''` is even. Also

```text
chi(b_0)=chi(b_1)=chi(b_2)=0                         (3.6)
```

because their `W^1` blocks have a factor two. After division,

```text
chi(c)=p_1(1) mod 2=1.                               (3.7)
```

Thus `2[c]=[b_2]=0` in the quotient by the six raw columns, while (3.3)--
(3.7) prove `[c]!=0`. The class has exact order two. This is a labelled
certificate; it does not infer a complete Smith spectrum or rank six.

### 3.3 Modulo 16 stability

If `P'=P+16Q`, every raw orbit column changes by a multiple of 16. Its even
last new column satisfies

```text
b_2(P')/2=b_2(P)/2+8 b_2(Q)/2.                       (3.8)
```

Therefore (3.7) is unchanged modulo two. The residue of any member of
`K_Z^mark` defines a stable marked mod-16 cylinder inside `K_16`.

## 4. Homogeneous coefficient height

For `0<=h<T`, every entry of row `h` of (2.1) is bounded by

```text
T^A B^h.                                             (4.1)
```

Thus

```text
log ||row_h||_2 <= (1/2)log D+A log T+h log B.       (4.2)
```

The covolume of the saturated kernel is at most the product of the row
norms. Minkowski or Bombieri--Vaaler therefore supplies a nonzero
`P in K_Z` with

```text
log ||P||_infinity
 <=O(log D+[T^2 log B+A T log T]/(D-T)).              (4.3)
```

At the active scales the first quotient has power exponent

```text
2*(27/20)-(6/5+3/5)=9/10<1,                          (4.4)
```

and the second has exponent

```text
6/5+27/20-9/5=3/4<1.                                 (4.5)
```

Consequently the homogeneous exact kernel has a vector with coefficient
height `exp(N^(9/10+o(1)))`, safely within the `exp(N^(1+o(1)))` budget.

This does not prove the same bound in `K_Z^mark`. The latter is an affine
parity coset, not a homogeneous kernel.

## 5. Exact order pays the non-origin halo

Let `H=||P||_infinity`, suppose `P in K_Z`, and let `|z|<=R`. Since the
Taylor polynomial through degree `T-1` cancels exactly, expand each term
`z^i exp(jz)` only from its tail. Put

```text
q=T-A,       x=BR.                                   (5.1)
```

For large `N`, `q>2x`. The elementary exponential-tail bound gives

```text
|P(z,exp z)|
 <=2 H D R^A (eBR/(T-A))^(T-A).                      (5.2)
```

Indeed the `j=0` tails vanish because `T>A`, and for `j>=1` the tail begins
at least at `T-i>=T-A`.

Taking logarithms,

```text
log |P(z,exp z)|
 <=log(2HD)+A log R
   -(T-A)log((T-A)/(eBR)).                            (5.3)
```

Now

```text
u-(t_1+s_1)=27/20-3/5-33/50=9/100.                  (5.4)
```

Since `T=Theta(N^u/log N)`, the last term of (5.3) is

```text
-(9 c_T/100)N^u+o(N^u),                              (5.5)
```

where `c_T>0` is the leading constant in `T`. The positive charges have
power exponents

```text
log H: at most 1,
A log R: 6/5,
BR: 63/50,
```

all strictly below `u=27/20`. This proves (0.2), uniformly on the full Roy
disk. Cauchy's estimate then gives the declared derivative halo through any
order with exponent below `u`, including `32/25`.

The conclusion belongs only to the same exact polynomial. A nearby mod-16
representative without exact order does not inherit (5.2).

## 6. The remaining affine minimum

Let

```text
K_00={P in K_Z:p_1(0)=p_1'(0)=0 mod 2}.              (6.1)
```

The template (0.1) is either empty or one coset of the index-at-most-two
sublattice

```text
{P in K_00:p_1(1)=0 mod 2}.                          (6.2)
```

Two separate statements are required:

```text
ParityTransversality(A,B,T): K_Z^mark is nonempty;
MarkedMinimum(A,B,T):        log mu_mark<=N^(1+o(1)). (6.3)
```

Homogeneous rank and volume prove neither statement. A primitive-kernel toy
model makes the second failure explicit. The kernel of

```text
[M,1,0,...,0]: Z^(d+1)->Z                             (6.4)
```

contains many unit coordinate vectors, but every vector whose first
coordinate is odd has norm at least `M`. Thus the homogeneous shortest
vector can be tiny while a designated nonzero parity coset is arbitrarily
long. The special confluent matrix (2.1) may rule this out, but that requires
a theorem about its 2-primary saturated kernel, not generic Siegel lemma.

## 7. Finite exact evidence

The checker constructs primitive integer rational-nullspace vectors and
solves the three parity conditions over `F_2`. It finds exact marked members
for

```text
(A,B,T)=(2,3,5), (3,5,8), (4,6,12).                 (7.1)
```

For every witness it verifies all `T` integral jets vanish, conditions
(0.1), integrality of `b_2/2`, annihilation of all six raw columns by `chi`,
and `chi(b_2/2)=1`.

These are proofs for the three finite triples only. They do not establish
ParityTransversality at the active growing parameters and do not estimate
the active marked minimum.

## 8. Consequence and next theorem

The requested construction is now reduced to one exact, same-owner
arithmetic statement:

```text
ActiveMarkedHermitePade:
  for all sufficiently large active N, there exists
  P_N in K_Z^mark with log ||P_N||_infinity<=N.                (8.1)
```

Once (8.1) is proved:

1. `P_N` is in the exact origin kernel;
2. its reduction is in the mod-16 kernel and retains the labelled relative
   order-two class;
3. (5.2) puts this same `P_N` in the non-origin Roy halo;
4. no separate affine covering theorem is needed for this chosen class.

A viable proof of (8.1) must analyze the 2-primary Smith/Bockstein tower of
the confluent jet matrix while retaining a short representative. Fixed-mode
canonical Pade approximants are not enough: their factorial height is of
order `T log B=Theta(N^(27/20))`, above the coefficient budget. Generic
homogeneous Siegel lemma is also not enough because it forgets the marked
coset. The missing tool is a residue-adapted, inhomogeneous Siegel lemma for
this particular integer-valued-polynomial matrix.

## 9. Reproduction

Run

```powershell
python .\check_t4_residue_adapted_congruence_hermite_pade.py
```

The checker uses exact integer/rational arithmetic and bounded matrices. It
verifies the finite marked witnesses, the universal half-column character,
the exponent ledger, the Taylor-tail inequalities, and the strict separation
of exact, mod-16, and Roy-small objects.
