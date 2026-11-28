# H3 exponential Pade seed-content audit

Date: 2026-11-28

## 0. Verdict

Putting `t=e^z-1` identifies an integral seed with an exponential
Hermite--Pade relation on the confluent nodes `0,...,s`.  The classical
perfect-system residue gives a rational relation with the maximal possible
zero `s^2`, but it does **not** prove that the coefficient of the endpoint
can be normalized to one while all other coefficients remain integral.
That missing primitive-content condition is exactly the finite-place issue.

Two new exact seeds are exhibited:

```text
(s,N)=(7,40), (8,52).                                (0.1)
```

Their Taylor identities, not the LLL search that found them, are proof
certificates.  Moreover the endpoint orders at the next levels are

```text
d_(7,7,41)=2, d_(8,8,53)=15,                        (0.2)
```

so `40` and `52` are the maximal integral seed orders for widths seven and
eight.  The seed-shift lemma now proves the target staircase for

```text
4<=q<=41 and every M>=q.                             (0.3)
```

```text
EXPONENTIAL_CONFLUENT_PADE_EQUIVALENCE:              PROVED
PERFECT_SYSTEM_RESIDUE_FORMULA:                      PROVED
PERFECT_SYSTEM_IMPLIES_PRIMITIVE_INTEGER_SEED:       FALSE
S7_ORDER40_INTEGER_SEED:                             PROVED
S8_ORDER52_INTEGER_SEED:                             PROVED
S7_S8_NEXT_ORDER_OBSTRUCTIONS:                       PROVED
Q4_TO_Q41_ALL_M_INTEGER_LOG_HPADE_IDENTITY:          PROVED
ALL_S_PRIMITIVE_CONTENT_FORMULA:                     OPEN
SEED_LOG_HEIGHT_LITTLE_O_ACTIVE_ORDER:               OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exponential Hermite--Pade form

Write

```text
E_r(t)=sum_(j=0)^(s-1)e_(j,r)t^j.
```

Since `t^j=(e^z-1)^j`, the integral binomial change of basis converts

```text
sum_(r<s)E_r(e^z-1)z^r-(e^z-1)^s=O(z^N)             (1.1)
```

into

```text
sum_(k=0)^s A_k(z)e^(kz)=O(z^N),                    (1.2)
deg A_k<s (k<s), A_s=-1.                            (1.3)
```

The changes between powers of `t` and exponentials are integral triangular
binomial transforms.  Thus the requirement `A_s=-1`, rather than merely a
nonzero rational number, is the primitive integral endpoint condition.

After multiplying the coefficient of `z^h` by `h!`, the integer matrix in
the exponential basis `z^r e^(kz)` has entries

```text
B_exp[h;(k,r)]=(h)_r k^(h-r).                        (1.4)
```

It is zero for `h<r`.  This is exactly the ordinary-derivative confluent
Vandermonde matrix.  In the original basis `t^j z^r=(e^z-1)^jz^r`, the
same matrix is

```text
B_t[h;(j,r)]=(h)_r j! Stirling2(h-r,j),              (1.5)
```

again zero outside its natural range.  The two matrices differ by the
integral unimodular binomial transform between `t^j` and `e^(kz)`.

## 2. Classical perfect-system relation

Let

```text
P_s(x)=product_(k=0)^(s-1)(x-k)^s
```

and take the sum of finite residues

```text
H_s(z)=(s!)^s sum_(a in {0,...,s})
       Res_(x=a) e^(xz)/((x-s)P_s(x)).               (2.1)
```

The pole at `s` contributes exactly `e^(sz)`.  Each pole `k<s` has order
`s`, hence contributes `A_k(z)e^(kz)` with `deg A_k<s`.  Expanding `e^(xz)`
inside the residue, the rational function has denominator degree `s^2+1`;
its moments of degrees below `s^2` have zero residue at infinity.  Therefore

```text
H_s(z)=O(z^(s^2)).                                   (2.2)
```

This proves the perfect-system rank and gives an explicit rational maximal
approximant.  It does not prove integral content: derivatives in the
order-`s` residues introduce factorial and node-difference denominators.
Indeed the exact endpoint denominator is already nontrivial at full order
for every audited `s=4,...,10`.

For a truncation order `N`, let `d_s(N)` be the least positive multiplier of
the endpoint in (1.1).  Equivalently,

```text
d_s(N)=Delta_N(B)/Delta_N(B|endpoint),               (2.3)
```

the ratio of top determinantal divisors.  Perfectness says the relevant
rank is full; the desired integer seed says the stronger statement
`d_s(N)=1`.

## 3. Exact `s=7` seed

The rows below list the coefficients of `E_0,...,E_6` in ascending powers
of `t`:

```text
[0,-29682952539240,-74305522811520,-63722529060190,
 -21225681905330,-1768793469023,112128869012]
[29682952539240,89245140544560,116340259845810,83279198637320,
 30612100610175,4156667956944,-36812789822]
[-98141463420,-19152576643200,-47209027742520,-40988648150870,
 -14516889057210,-1665532316757,5232409270]
[1164957153360,3674693383200,5666198523930,4913201833560,
 2050738822785,294568403160,-412346299]
[8127598500,-541777052880,-1398055800240,-1211695200480,
 -395840479230,-32230578240,19011702]
[10463418000,35155628640,53414488800,42651986400,
 15805630800,1876680720,-486480]
[268844400,-2351808000,-7214076000,-6476184000,
 -1954665000,-71884800,5400].                        (3.1)
```

Exact rational arithmetic proves

```text
sum_(r=0)^6 E_r(t)log(1+t)^r=t^7 mod t^40.          (3.2)
```

The next-order determinantal ratio is `d_7(41)=2`, so no integral seed with
right side exactly `t^7` exists modulo `t^41`.

## 4. Exact `s=8` seed

Again rows are `E_0,...,E_7` in ascending powers of `t`:

```text
[0,1229779565176982820,4153342872204656130,4491411711105969650,
 1625012474176484855,-62094537275557521,-120443208187442007,
 1270387717390226]
[-1229779565176982820,-4617347048878363800,-5129668657736993370,
 -826988984543025150,1640860835084407685,813475694294601303,
 86484491406679786,-422848351532469]
[-150885605914783740,1240216266190301400,4504669519155726690,
 4802063967883766010,1807904426184370185,99647726910140451,
 -19819313389626898,62324522751306]
[-2651591928187582380,-9229860864090640620,-12084738470030299500,
 -7223283421541432700,-1851534925951373670,-132949097810461422,
 1756359789172590,-5274889569006]
[-4855502571020640,202662166977018000,629396828241877080,
 660262670311141800,267013321018050600,28601062929608400,
 -29013237584100,276960357060]
[-82889574913479600,-288432305248374000,-376553581802571600,
 -223293216154050000,-56257515836613000,-3987145236702600,
 -12020924197800,-9024316200]
[-26179507368000,1871585418528000,5718338344404000,
 5956977945492000,2374809350382000,239367918862800,
 962928792000,169012800]
[-418279751064000,-1455441666840000,-1884831329304000,
 -1089463522680000,-254941631820000,-13193525916000,
 -46007460000,-1404000].                             (4.1)
```

Exact arithmetic proves

```text
sum_(r=0)^7 E_r(t)log(1+t)^r=t^8 mod t^52.          (4.2)
```

Here `d_8(53)=15`, proving maximality of order `52` for an integral seed.

## 5. Coverage and height

The seed-shift lemma gives coverage intervals

```text
s=7: [7,40-7-3]=[7,30],
s=8: [8,52-8-3]=[8,41].                             (5.1)
```

Together with the previous seeds, these overlap and prove (0.3).

The seed coefficient heights are

```text
max |e_(j,r)| =116340259845810       (s=7),
max |e_(j,r)| =12084738470030299500  (s=8).          (5.2)
```

Their weighted forward-difference sums are respectively

```text
4213298866542328,
458546385424547178404.                               (5.3)
```

Thus the corresponding literal ordinary-derivative certificates satisfy

```text
||c||_infty <=4213298866542456*2^(M-7)-1,            (5.4)
||c||_infty <=458546385424547178660*2^(M-8)-1.       (5.5)
```

This proves `log ||c||=O(M)` but not `o(M)`.  Since the active truncation is
`M+q+3`, the requested little-`o` height is not established by these literal
forward-difference certificates.

## 6. What the observed orders say

Exact HNF/SNF computations give the following maximal primitive orders and
first obstructions:

```text
s       4   5   6   7   8   9   10
N_s    14  21  32  40  52  65   85
d_s(N_s+1)
         3   9   4   2  15  25    7.                (6.1)
```

The values are broadly quadratic, and all audited values satisfy
`N_s>=4s^2/5`, but neither observation is a theorem.  The varying first
obstruction primes show that `N_s` is controlled by arithmetic content, not
only by perfect-system dimension.  There is not enough evidence for a
credible exact polynomial formula.

An all-`s` result now has a precise target: prove a uniform primitive-minor
statement such as `d_s(floor(c s^2))=1` for some fixed `c>0`, together with
coefficient control.  That would make the seed coverage endpoints grow
quadratically and hence overlap indefinitely.  The residue formula proves
the rational rank component but leaves this integral-minor statement open.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_exponential_pade_seed_content.py
```
