# T4 small-prime Hasse endpoint: column-quotient exact sequence

Date: 2026-11-27

## 0. Verdict

The Hasse endpoint gain has a sharper exact owner than the difference of four
determinantal valuations.  If `C_-(k)` and `C_+(k)` are the old and augmented
Hasse column lattices in `Z_p^k`, then truncation induces a surjection

```text
Q_(k+1)=C_+(k+1)/C_-(k+1) -> Q_k=C_+(k)/C_-(k),
```

and its kernel is cyclic.  Its length is exactly the endpoint gain.  Hence the
gain is bounded by the `p`-exponent of `Q_(T+1)`.  This turns the desired
exchange estimate into a concrete finite-window Hermite extension problem.

Both tempting full-quotient shortcuts are false.  One exact half-rank example
needs the additional ceiling layer beyond the `p`-part of `lcm(1,...,T)`, and
a second exact half-rank example exceeds even `ceil(log_p T)`.  Neither
refutes `SaturatedLayerExchange`: in both examples the actual cyclic kernel is
shorter than the ambient quotient exponent and the target inequality holds.

```text
ENDPOINT_COLUMN_QUOTIENT_EXACT_SEQUENCE:             PROVED
ENDPOINT_GAIN_EQUALS_TRUNCATION_KERNEL_LENGTH:       PROVED
ENDPOINT_TRUNCATION_KERNEL_IS_CYCLIC:                PROVED
GAIN_BOUNDED_BY_ENDPOINT_QUOTIENT_EXPONENT:          PROVED
FLOOR_LOG_ENDPOINT_QUOTIENT_EXPONENT_BOUND:          FALSE
CEIL_LOG_ENDPOINT_QUOTIENT_EXPONENT_BOUND:           FALSE
JOHNSON_ALGEBRA_EQUALS_NODEWISE_HASSE_JETS:          FALSE
SATURATED_LAYER_EXCHANGE_LOG_BOUND:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Column lattices

Fix `q=A+1`, a prime `p`, and

```text
E_-={0,...,B-1},       E_+={0,...,B}.
```

For `E` and `k<=q|E|`, let `H_E(k)` be the `k` by `q|E|` Hasse matrix

```text
H_E(k)[n;(a,i)]=binom(n,i)a^(n-i),
0<=n<k, a in E, 0<=i<q.                              (1.1)
```

Its columns span a full-rank lattice

```text
C_E(k)=im(H_E(k):Z_p^(q|E|)->Z_p^k).                 (1.2)
```

If `D_E(k)` is the `p`-valuation of the rank-`k` determinantal divisor,
Smith normal form gives

```text
D_E(k)=length_Zp(Z_p^k/C_E(k)).                      (1.3)
```

Since `C_-(k) subset C_+(k)`, put

```text
Q_k=C_+(k)/C_-(k),
delta_k=length_Zp(Q_k)=D_-(k)-D_+(k).                (1.4)
```

## 2. The exact truncation sequence

Let `pi:Z_p^(k+1)->Z_p^k` delete the last coordinate.  Every Hasse column at
rank `k+1` truncates to the corresponding column at rank `k`, so

```text
pi(C_-(k+1))=C_-(k),       pi(C_+(k+1))=C_+(k).      (2.1)
```

Consequently truncation induces a surjection and a short exact sequence

```text
0 -> K_k -> Q_(k+1) -> Q_k -> 0.                    (2.2)
```

The kernel `K_k` is cyclic.  Indeed, if a class in the kernel is represented
by `x in C_+(k+1)`, then `pi(x)` lies in `C_-(k)`.  Surjectivity in (2.1)
allows subtraction of `y in C_-(k+1)` with the same truncation.  Thus `x-y`
lies on the rank-one last-coordinate line `Z_p e_k`.  This embeds `K_k` into

```text
(C_-(k+1)+Z_p e_k)/C_-(k+1)
  =Z_p e_k/(Z_p e_k intersect C_-(k+1)),             (2.3)
```

a cyclic `p`-primary module.  Taking lengths in (2.2) gives

```text
length(K_k)=delta_(k+1)-delta_k.                     (2.4)
```

For the adjacent characteristic exponent

```text
alpha_E(T)=D_E(T+1)-D_E(T),                          (2.5)
```

equations (1.4) and (2.4) therefore prove the exact identity

```text
alpha_(E_-)(T)-alpha_(E_+)(T)=length(K_T).           (2.6)
```

This also proves nonnegativity without appealing to an informal monotonicity
principle.

## 3. Exponent reduction and its dual meaning

Write `e_k` for the least integer such that `p^e_k Q_k=0`.  Since `K_T` is a
cyclic subgroup of `Q_(T+1)`, (2.6) implies

```text
alpha_(E_-)(T)-alpha_(E_+)(T) <= e_(T+1).            (3.1)
```

The exponent has two exact equivalent descriptions:

```text
p^e C_+(k) subset C_-(k),                            (3.2)

p^e c_(B,i) in C_-(k) for every 0<=i<q,             (3.3)
```

where `c_(B,i)` is the new endpoint Hasse column.  Dualizing (3.2), it is the
least common denominator needed for the finite-window extension statement

```text
f^[j](a) in Z_p for a=0,...,B-1 and 0<=j<q
 ==> p^e f^[i](B) in Z_p for every 0<=i<q            (3.4)
```

for all polynomials `deg(f)<k`.

Thus the following would prove a stronger form of the requested estimate:

```text
FiniteWindowHasseExtension(q,B,T,p):
 q>=2 ceil(T/B), p<=B
 ==> e_(T+1)<=ceil(log_p(max(2,T))).                 (3.5)
```

Assertion (3.5) is false; Section 4 gives an exact counterexample.  Thus the
ambient quotient cannot prove the desired exchange estimate without first
removing a baseline subquotient or otherwise restricting to the actual cyclic
truncation kernel.

## 4. Why the floor logarithm is not enough for the full quotient

The identity

```text
D=log(1+Delta)=sum_(m=1)^T (-1)^(m-1)Delta^m/m      (4.1)
```

suggests the clearing factor `lcm(1,...,T)`, whose `p`-valuation is
`floor(log_p T)`.  That factor is correct for one derivative on the global
integer-valued polynomial algebra.  It does not kill every finite-window
endpoint quotient under the half-rank hypothesis.

The exact checker gives

```text
(q,B,T,p,k)=(17,7,51,2,52),
q=17>=2 ceil(51/7)=16.                               (4.2)
```

For the old `52` by `119` matrix and the `17` endpoint columns, exact Hermite
reduction gives

```text
e_52=6,   floor(log_2 51)=5,   ceil(log_2 51)=6.    (4.3)
```

More explicitly, if `H` is a Hermite basis for the old column lattice and
`V` is the endpoint block, the largest 2-adic denominator among the entries
of `H^(-1)V` is `2^6`; the entry indexed by degree `51` and endpoint Hasse
order `16` is

```text
606676496589548256000363133276944166621/64.         (4.4)
```

The determinant-index check gives the same exact order: adjoining that
endpoint column changes the lattice index by a factor `64`.  Thus this is an
ambient quotient exponent certificate, not a floating-point computation.
It satisfies the stated half-rank condition, while the endpoint quotient
exponent is

```text
e_(T+1)=ceil(log_p T)>floor(log_p T).                (4.5)
```

For the same data the exact adjacent exponents are

```text
alpha_-=16, alpha_+=15, gain=1, baseline=0,          (4.6)
```

so the target reads `1<=6`.  The example still satisfies (3.5), and its
actual endpoint gain is far shorter than the ambient quotient exponent.
Therefore it refutes only the floor-log ambient
quotient shortcut; it does not refute `SaturatedLayerExchange` or the more
delicate lcm bridge after removal of a baseline subquotient.

The ceiling logarithm also fails for the full quotient.  Take

```text
(q,B,T,p,k)=(26,6,78,2,79),
q=26=2 ceil(78/6).                                   (4.7)
```

Exact Hermite reduction of the old `79` by `156` column lattice gives a
unique largest denominator in degree row `78`, new endpoint Hasse order `25`:

```text
47766249969995435388257390588187881809574336122391479193/256.
                                                               (4.8)
```

Independently, adjoining only that order-`25` endpoint column changes the
old lattice index by exactly `256`: its 2-adic determinant valuation drops
from `339` to `331`.  Hence

```text
e_79 >= 8 > 7=ceil(log_2 78),                        (4.9)
```

which rigorously refutes (3.5).  For the adjacent kernel itself, exact Smith
lengths are

```text
D_5(78)=314, D_5(79)=339, D_6(78)=302, D_6(79)=325,
alpha_-=25, alpha_+=23, gain=2.                     (4.10)
```

The factorial baseline is `v_2(13!/11!)=2`, so the desired target inequality
still holds, already at the baseline.  This isolates the loss: the oversized
torsion lies elsewhere in `Q_79`, not in the new cyclic truncation kernel.

## 5. Johnson shuffle does not identify the owner

Johnson's residue-class shuffle is valid for finite sets, so finiteness by
itself is not the obstruction.  The obstruction is that an `r`-removed
ordering controls integrality of all relevant mixed divided differences,
whereas the T4 lattice imposes only same-node Hasse jets.

Already over `Z_2`, on `E={0,2}`, let

```text
f(X)=(-X^3+3X^2)/4.                                  (5.1)
```

Then

```text
f(0)=0, f(2)=1, f^[1](0)=f^[1](2)=0,                (5.2)
```

so the nodewise first Hasse jets are integral.  But

```text
f[0,2]=(f(2)-f(0))/2=1/2 notin Z_2.                 (5.3)
```

Hence the removed-ordering algebra is strictly smaller.  Its shuffle cannot
be transferred to `Q_k` without a new comparison theorem.

## 6. Exact remaining alternatives

The requested assertion remains

```text
alpha_(E_-)(T)-alpha_(E_+)(T)
 <=v_p(floor(T/B)!/floor(T/(B+1))!)
      +ceil(log_p(max(2,T))).                        (6.1)
```

under `q>=2ceil(T/B)` and `p<=B`.  This audit proves the left side is the
cyclic-kernel length (2.6).  Either of the following would close (6.1):

1. construct a baseline subquotient of length
   `v_p(floor(T/B)!/floor(T/(B+1))!)` and prove that the residual cyclic kernel
   is killed by the ceiling-log factor.

The former alternative of bounding the exponent of all of `Q_(T+1)` by the
ceiling logarithm is eliminated by (4.7)--(4.9).

The global `D=log(1+Delta)` identity and Johnson's shuffle do not by themselves
supply either descent to the finite-window saturated quotient.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_smallprime_endpoint_column_quotient.py
```

The checker verifies exact Smith/Hermite data, the quotient-kernel identity,
both full-quotient logarithmic counterexamples, the
nodewise-Hasse/divided-difference mismatch, and the report status contract.
Finite scans are used only to locate candidates; the recorded counterexamples
are independently certified by exact rational coordinates and integer lattice
indices.
