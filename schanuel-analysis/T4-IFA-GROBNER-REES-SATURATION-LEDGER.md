# T4/IFA-1: Groebner--Rees--Smith window ledger

Date: 2026-11-25

## 1. Result and boundary

Fix a positive Roy weight filtration on

```text
A_Z=Z[x_1,...,x_m]/p_Z,
p_Z=p_Q intersect Z[x_1,...,x_m],
```

where `p_Q` is fixed and prime.  The contraction condition is essential: it
makes `A_Z` torsion-free, but by itself it does **not** make the intrinsic
saturated windows finite lattices.  Given a finite ambient integral lattice
for a Roy window, there is an exact algorithm which emits

```text
a basis B_raw(T) of F_raw(T),
a basis B_sat(T) of F_sat(T)=A_Z intersect (Q F_raw(T)),
the integral inclusion C_T with B_raw(T)=B_sat(T) C_T,
and SNF(C_T).
```

For primes satisfying the arithmetic lifting condition in Section 3, this
closes the *decidability and emitted-data* part of IFA-1.  For an unrestricted
fixed prime there is an earlier obstruction: the intrinsic saturated window
can fail to be finitely generated.  The algorithm does not prove IFA-2
strictness, produce a Roy chain lift, or make the saturated basis change
archimedean-small.

Canonical status:

```text
FINITE_AMBIENT_WINDOW_LEDGER_ALGORITHM       PROVED
NONUNIT_SMITH_FACTORS_RETAINED_AS_ENDPOINT  PROVED
LOG_ENDPOINT_EXPONENT_UNDER_ALB              O_p(T)
GENERIC_HNF_BASIS_LOG_HEIGHT                 O_p(r_T(T+log r_T))
PRIME_TORSIONFREE_IMPLIES_FINITE_WINDOWS      FALSE
ARBITRARY_FIXED_PRIME_IFA_1                  OPEN
SUBCRITICAL_METRIC_BASIS_FOR_ALL_PRIMES      OPEN
IFA_2_TO_IFA_5_FROM_THIS_ALGORITHM           NOT CLAIMED
```

Here `r_T=rank F_sat(T)`.  The algorithm never identifies a rational normal
form lattice with the integral quotient lattice.

## 2. The two-layer algorithm

Choose a degree-compatible rational Groebner basis `G` of `p_Q`.  Since only finitely many
comparisons `LT(g)>term(g)` occur, a positive integral weight `w` can be
chosen inside the corresponding Groebner cone, with a sufficiently dominant
total-degree component.  Clear the fixed denominators of `G` by an integer
`D_G`.  A rewrite does not increase total degree and strictly lowers `w` by
at least one.  Thus a monomial from a Roy window of radius `T` has a reduction
tree of depth `O_G(T)` and stays in a linearly comparable finite support;
branching enlarges numerators but does not enlarge the common denominator
beyond

```text
D_G^(c_G T+c_0).                                    (2.1)
```

This rational stage identifies a finite common normal-form support.  It is
not an integral primitivity argument.

On that support form the integer image matrix `M_T` of the actual raw Roy
monomials in a certified ambient integral lattice.  If the integral quotient
lattice is not already in coordinates, compute its bounded intersection
using a strong Groebner basis over `Z`, equivalently the homogenized
contraction module.  Then perform:

1. column HNF of `M_T`, giving `B_raw(T)`;
2. the integral annihilator `K_T=ker_Z(B_raw(T)^t)`;
3. a second integral kernel `B_sat(T)=ker_Z(K_T^t)`;
4. exact solution of `B_sat(T) C_T=B_raw(T)`;
5. Smith normal form of `C_T`.

The double-kernel identity is

```text
ker_Z(ker_Z(L^t)^t)=(Q L) intersect Z^s,             (2.2)
```

so it computes saturation rather than merely a full-rank sublattice.  HNF
transform matrices make both kernels genuine integral kernels; clearing the
columns of a rational nullspace independently would not suffice.

When a certified finite lifting cutoff is available, the same construction
is implemented as a module-intersection calculation

```text
(F_raw(T) tensor Q) intersect A_Z.
```

Strong `Z`-Groebner/Hermite algorithms terminate because the certified
support is finite.  Primality is used to select the torsion-free integral
model, not to infer finiteness of the intersection or that `C_T` is
unimodular.

## 3. Arithmetic lifting condition and rank-free exponent

The additional condition needed by the general argument is:

```text
(ALB-0) A_Z intersect Q = Z;
(ALB-1) every F_sat(T) is a finite lattice;
(ALB-2) F_sat(T) subset F_raw(c_p T+c_0) for fixed c_p,c_0.     (3.1)
```

`ALB-2` is supplied, for example, by a finite saturated Rees module together
with its emitted homogeneous generators.  It is then algorithmically
verifiable.  A positive-weight rational Groebner reduction proves that a
*given input of degree at most T* has reduction depth `O_p(T)`; it does not
by itself prove ALB-2, because an integral element with a low-degree rational
representative may have only much higher-degree integral representatives.

The rank-free exponent bound is best seen on the Rees special fiber.  Let
`gr_F A_Z` be the associated graded algebra of the raw filtration.  It is a
finitely generated `Z`-algebra.  Its `Z`-torsion ideal is finitely generated,
so a fixed positive integer `D_p` kills all of it.  A strong integral
Groebner computation on the Rees homogenization computes such a `D_p`.

Assume ALB from now on.  A finite saturated Rees presentation supplies the
constants effectively; in the two prototypes below they are visible
directly.

Take `x in F_sat(T)` and let `m` be its least raw filtration degree.  If
`m>T`, some nonzero integer sends `x` into `F_raw(T)`, hence the leading class
of `x` in `gr_m` is torsion.  Therefore

```text
D_p x in F_raw(m-1).
```

Iterating and using ALB-2 gives

```text
D_p^((c_p-1)T+c_0) F_sat(T) subset F_raw(T),         (3.2)
exp(F_sat(T)/F_raw(T)) | D_p^((c_p-1)T+c_0),
log exp(F_sat(T)/F_raw(T))=O_p(T).                   (3.3)
```

This is an exponent statement, not an order statement.  It is independent
of the Hilbert rank and is exactly the form that may be inserted once into a
named finite endpoint.  It also explains why multiplying all Smith factors
would be the wrong cost model.

Under the Roy scaling `T=N^(t_0+o(1))` with `t_0<u`, (3.3) is `o(N^u)`.

### Why ALB is not automatic

Take the fixed prime

```text
p_Q=(X-1/2),       p_Z=p_Q intersect Z[X]=(2X-1).    (3.4)
```

Then `A_Z=Z[1/2]` is a torsion-free domain, but

```text
F_raw(0)=Z,
A_Z intersect (Q F_raw(0))=Z[1/2].                  (3.5)
```

The right side is not a finitely generated abelian group.  Indeed
`X^n=2^(-n)` lies in the intrinsic saturated zero window for every `n`.
Thus no finite basis, Smith ledger, or bound `D^(cT)` exists even at `T=0`.
This also pinpoints the gap in the tempting rational-rewrite proof: reducing
the high-degree integral representative `X^n` takes `n` steps, not `O(T)`
steps with `T=0`.

Hence arbitrary-prime IFA-1 requires either ALB (in particular no inverted
integer on the constant line) or a revised integral model that records the
localization separately.  Primeness, contraction, and torsion-freeness alone
are insufficient.

## 4. The remaining height obstruction under ALB

Let `r_T=O_p(T^d)` be the window rank.  Normal-form columns have logarithmic
height `O_p(T)`, but generic HNF/minor estimates give only

```text
log ||B_sat(T)||,
log ||C_T||,
log ||U_HNF(T)|| = O_p(r_T (T+log r_T)).              (4.1)
```

There is no deduction from (3.3) to a small HNF transformation: a lattice
may have small Smith exponent and badly conditioned or large canonical
bases.  Consequently (4.1) can be of order `T^(d+1)` and need not be
subcritical after substituting the Roy parameters.

This locates the exact unresolved growth.  The *finite cyclic endpoint* is
subcritical by (3.3); the *archimedean metric cost of changing to an arbitrary
saturated HNF basis* is not.  A complete arbitrary-prime IFA package must
either construct a local/triangular saturated frame of logarithmic height
`O_p(T log T)`, or keep the raw coordinates and use a controlled isogeny
whose condition number is proved separately.  No Hilbert-rank determinant
may be silently inserted.

## 5. Exact test 1: `(Y-2X^2)`

For ordinary total degree, substitute `Y=2X^2`.  At cutoff `T=N`,

```text
F_raw(N)
 = <1,X,...,X^N, 2X^(N+1), 4X^(N+2),...,2^N X^(2N)>,
F_sat(N)=<1,X,...,X^(2N)>.
```

Therefore

```text
SNF(C_N)=diag(1^(N+1),2,4,...,2^N),
exp(F_sat(N)/F_raw(N))=2^N.                           (5.1)
```

The rational lexicographic basis with `LT=X^2` rewrites
`X^2 -> Y/2`; for example `NF_Q(X^6)=Y^3/8`.  This is useful support data,
but it visibly cannot be called an integral primitive basis.

The Rees homogenization is

```text
Y T-2X^2.                                             (5.2)
```

At `T=0` it becomes `-2X^2`, so the special fiber has torsion killed by
`D_p=2`; the lifting constant is `c_p=2`.  Formula (3.2) gives `2^N`, exactly
the largest Smith factor in (5.1).  All nonunit factors remain in the one
named saturation endpoint.

## 6. Exact test 2: a non-complete-intersection prime

Use the twisted cubic prime

```text
p=(AC-B^2, AD-BC, BD-C^2) subset Z[A,B,C,D],          (6.1)
(A,B,C,D)=(s^3,s^2t,st^2,t^3).
```

It has height two and three independent quadratic minimal generators, hence
is not a complete intersection.  Its two Hilbert--Burch syzygies are

```text
Cg_1-Bg_2+Ag_3=0,
Dg_1-Cg_2+Bg_3=0.                                    (6.2)
```

At polynomial degree `k`, products of `A,B,C,D` map to every binary monomial
`s^i t^(3k-i)`, `0<=i<=3k`, with coefficient one.  Consequently every
window through `N` has

```text
rank=sum_(k=0)^N (3k+1),
SNF(C_N)=identity.                                    (6.3)
```

This test exercises a prime with genuine higher syzygies; it does not use a
regular-sequence or triangular-complete-intersection shortcut.

## 7. Checker and conclusion

`computations/t4_ifa_grobner_rees_saturation.py` verifies exactly:

- the rational denominator `NF_Q(X^6)=Y^3/8`;
- the Rees specializations in (5.2);
- the complete Smith ledgers (5.1) for `0<=N<=7`;
- the double-integral-kernel saturation algorithm;
- the Hilbert--Burch identities and non-complete-intersection degree count;
- unit Smith ledgers (6.3) for `0<=N<=5`;
- the inverted-integer obstruction (3.4)--(3.5) through denominators `2^n`.

Thus the actual per-window IFA-1 ledger is algorithmic once a finite ambient
lattice/ALB certificate is emitted, and it is exact in two opposite
prototypes.  For an arbitrary fixed saturated integral prime, ALB is a newly
isolated first obstruction; after ALB, the remaining IFA-1 issue is a
uniformly subcritical *metrized choice of emitted bases*.  IFA-2 degreewise
strictness and all consumer diagrams remain logically separate.
