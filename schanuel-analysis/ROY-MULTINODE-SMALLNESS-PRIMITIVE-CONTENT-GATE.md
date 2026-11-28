# Roy multinode smallness versus primitive adjacent content

Date: 2026-11-28

## 0. Verdict

The Waldschmidt--Roy hypotheses do not, by themselves, imply a
subcritical upper bound for an adjacent determinantal divisor.  They give
Archimedean smallness of one selected coefficient vector on a large box;
primitive content is a finite-place invariant of a specified integral
endpoint.  A same-object identity between these two packets is essential.

This is not only a typing warning.  Section 2 gives integral adjacent
systems with arbitrarily large primitive return and an observation packet
which vanishes identically on the selected vector.  Hence any theorem of
the form

```text
many small observations of P  =>  small adjacent primitive content
```

is false unless it includes a structural intertwining hypothesis.

For the production tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),
D=(A+1)(B+1)=N^(9/5+o(1)),
K=N^(32/25+o(1)),
```

the rectangular spectral--Hermite mechanism has

```text
r=D/K=N^(13/25+o(1)).                              (0.1)
```

Paying the coefficient height once per contact gives exponent

```text
1+13/25=38/25>27/20.                               (0.2)
```

The deficit is `17/100`.  Multinode smallness does not erase (0.2): an
exact origin zero of order `Theta(N^u/log N)` already implies all the
required Roy-box small values, while consuming only
`N^(u+o(1))=o(D)` homogeneous conditions.  Thus smallness is compatible
with a very large coefficient kernel and is not a genericity statement
excluding contact-type arithmetic.

There is, however, a precise conditional Roy-only bound.  If the actual
selected endpoint has one common based integral presentation whose
rank-one return ideal satisfies

```text
a(P_N) divides g_A B! D_fixed D_p^(c_p A+O_p(1)),   (0.3)
```

then

```text
log a(P_N)=O(N+N^(3/5)log N+N^(6/5))
           =N^(6/5+o(1))=o(N^(27/20)).              (0.4)
```

Formula (0.4) is proved in Section 4.  What remains unproved is not its
exponent arithmetic but the actual selected-`P_N` intertwining and
primitive-return divisibility (0.3).  The rectangular counterexample shows
that (0.3) cannot be replaced by degrees, consecutive jets, or multinode
smallness alone.

```text
ADJACENT CONTENT / RETURN-IDEAL IDENTITY:             PROVED
MULTINODE SMALLNESS ALONE CONTROLS CONTENT:            FALSE
ACTIVE RECTANGULAR REPEATED-HEIGHT EXPONENT:           38/25
AVAILABLE ROY SMALLNESS EXPONENT:                      27/20
DEFICIT:                                               17/100
CONDITIONAL ROY-SELECTED SUBCRITICAL BOUND:            PROVED
ACTUAL SELECTED-P_N SAME-OBJECT DIVISIBILITY (0.3):    OPEN
SCHANUEL:                                              NOT CLAIMED
```

## 1. Exact adjacent content identity

Let

```text
B:Z^n -> Z^r,             rank B=r,
M=[c;B]:Z^n -> Z^(r+1),   rank M=r+1.                (1.1)
```

Write `Delta_j(X)` for the gcd of the nonzero `j` by `j` minors of an
integer matrix `X`.  Put

```text
L=ker_Z B,
I_c=c(L) subset Z,
a=positive generator of I_c.                         (1.2)
```

Then

```text
Delta_(r+1)(M)=a Delta_r(B).                         (1.3)
```

Indeed, put `B` in Smith form by unimodular source and target changes:

```text
B=[diag(d_1,...,d_r) 0],       d_1|...|d_r.          (1.4)
```

Subtracting rational combinations of the first `r` rows from `c` does not
change the maximal minors involving all rows.  Every maximal minor is then
`(product_i d_i)` times one coordinate of `c|L`.  Their gcd is
`Delta_r(B) gcd(c(L))`, proving (1.3).  Equivalently, `a` is the index of
the adjacent constant line after the common transverse image has been
saturated.

Consequently the finite-place target is exactly a bound for one primitive
return ideal.  Bounding all raw maximal minors by Hadamard, or multiplying
one coefficient-height cost by the number of contact fibres, discards the
common quotient and produces (0.2).

## 2. Strict separation from an arbitrary smallness packet

For every integer `L>=1`, take

```text
B_L=[0 1],             c_L=[L 0],
M_L=[L 0; 0 1].                                         (2.1)
```

The primitive selected source vector `x=e_1` lies in `ker B_L`, and

```text
Delta_1(B_L)=1,
Delta_2(M_L)=L,
c_L(ker_Z B_L)=L Z.                                    (2.2)
```

Now append any number `S` of Archimedean observation rows which kill `x`;
for instance

```text
R_S=[0 1; ...; 0 1],        R_S x=0.                    (2.3)
```

The selected vector is smaller than `exp(-U)` at every observation for
every `U`, while its adjacent primitive return is the arbitrary integer
`L`.  The example remains true after adding redundant rows, changing their
real norms, or taking exterior powers of the observation packet.

This does not assert that (2.1) is the actual Roy endpoint.  It proves the
logical boundary: numerical smallness can control (2.2) only after a based
same-object theorem identifies the observations with the integral adjacent
presentation.  Rank counts and the phrase "same selected polynomial" do
not provide that identification.

## 3. Why the full Roy box does not supply generic avoidance

Write

```text
P(Z,W)=sum_(i<=A,j<=B) p_(i,j) Z^i W^j,
F_P(z)=P(z,exp z),
J_T(P)=(F_P^(h)(0))_(0<=h<T).                         (3.1)
```

The exponential perfect-system matrix `J_T` has rank `T` whenever
`T<=D=(A+1)(B+1)`.  Hence its exact integral kernel has rank `D-T`.
The standard row-volume form of Siegel's lemma gives a nonzero integral
kernel vector with

```text
log H(P)
 <=O(log D+(T^2 log B+A T log T)/(D-T)).             (3.2)
```

At the production exponents the two nonlogarithmic powers on the right are

```text
2u-(t0+t1)=9/10,       t0+u-(t0+t1)=u-t1=3/4.       (3.3)
```

Thus this exact kernel really contains a nonzero vector of height
`exp(N^(9/10+o(1)))`, safely inside Roy's `exp(N)` coefficient box.
For `P in ker J_T`, coefficient height `H`, and `|z|<=R`, the elementary
Taylor-tail estimate is

```text
|F_P(z)|
 <=2 H D R^A (eBR/(T-A))^(T-A).                      (3.4)
```

Choose

```text
T=c N^u/log N,       R=N^(s1+o(1)),
log H<=N.                                                (3.5)
```

Since

```text
u-(t1+s1)=27/20-3/5-33/50=9/100,                    (3.6)
```

the negative term in the logarithm of (3.4) is
`-(9c/100+o(1))N^u`.  Taking the fixed constant `c` large enough gives the
Waldschmidt--Roy smallness constant.  Cauchy estimates preserve this scale
through derivative order `N^s0`, because `s0<u`.

But

```text
T/D=N^(-9/20+o(1)),                                  (3.7)
```

so the simultaneous smallness is generated inside a kernel of rank
`D(1-o(1))`.  It therefore cannot be used as a claim that the chosen vector
is arithmetically generic or avoids the rectangular contact locus.

A complete coexistence theorem between this exact origin kernel and every
open condition in `RECTANGULAR-SPECTRAL-HERMITE-CONTACT-PENCIL.md` is not
proved here.  The needed combined rank statement would be:

> **OriginContactTransversality.**  After imposing `T` origin rows, the
> rectangular contact maps at `r` rational fibres retain rank
> `min(rK,D-T)` and meet the local exact-span and deleted-row opens.

This statement would show directly that essentially all `N^(13/25)`
contact fibres survive the Roy halo.  It is an explicit unproved lemma, not
used in the strict separation theorem of Section 2.

## 4. Conditional selected-Roy primitive bound

Fix the relation prime and one selected Roy polynomial `P_N`.  Assume a
literal based endpoint

```text
M_N=[c_N;B_N],
a(P_N)=Delta(M_N)/Delta(B_N),                         (4.1)
```

where both determinants mean their top nonzero determinantal divisors.
Assume further that the common integral cancellation is on this same
endpoint and proves (0.3), with `D_p,c_p,D_fixed` fixed after the relation
datum is fixed and

```text
g_A=content of the leading Z-coefficient of P_N.      (4.2)
```

Since `g_A<=H(P_N)<=exp(N)`, Stirling and the production degrees give

```text
log g_A<=N,
log(B!)=N^(3/5+o(1)),
(c_p A+O_p(1))log D_p=N^(6/5+o(1)),
log D_fixed=N^(6/5+o(1))                              (4.3)
```

under the already declared fixed-owner budget.  Therefore

```text
log a(P_N)<=N^(6/5+o(1)).                             (4.4)
```

Because

```text
27/20-6/5=3/20>0,                                    (4.5)
```

(4.4) is `o(N^u)`.  This proves the conditional theorem.

The important saving is structural: `log H(P_N)` is paid once through
`g_A`, and the relation depth is `O(A)`.  There is no factor
`D/K=N^(13/25)` multiplying `log H(P_N)`.  This is exactly the saving which
the universal rectangular pencil forbids without the common presentation.

## 5. Minimal missing theorem

The remaining supplier should not be stated as "multinode smallness excludes
contacts".  The smallest adequate statement is:

```text
SelectedRoyPrimitiveReturn:
  input:
    the same selected P_N, relation prime, labelled Roy source,
    saturated target, and Roy-small evaluation packet;
  output:
    a based integral adjacent endpoint M_N=[c_N;B_N],
    a literal intertwining with that evaluation packet,
    and the divisibility (0.3);
  constraints:
    every saturation, Vandermonde/resultant, factorial and relation
    denominator has one declared owner;
    all source/target basis changes have log condition number o(N^u);
    no quotient or complement is chosen after inspecting P_N unless its
    selection height is included.
```

The finite-place divisibility is the conditional T4 target.  Its open
production fields are the arbitrary-relation integral endpoint, the
returned-face/common-bulk comparison, and the same-metric attachment to the
actual Roy evaluation rows.  Multinode rows such as the fixed legal pair
`3,6` remove some forced residue primes, but they do not prove that the
selected output ideal is the unit ideal or establish (0.3) at all primes.

## 6. Reproduction

Run

```powershell
python computations/check_roy_multinode_smallness_primitive_content_gate.py
```

The checker verifies (1.3) on exact bounded matrices, the family (2.1)--
(2.3), and every rational exponent comparison in Sections 0, 3 and 4.
