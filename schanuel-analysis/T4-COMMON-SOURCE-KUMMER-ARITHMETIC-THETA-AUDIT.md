# Common-source Kummer O_{3,6}: arithmetic theta potential audit

Date: 2026-11-27

## 1. Verdict

Let

```text
O_{3,6}=[Z -> G_m^2],             1 |-> (3,6).        (1.1)
```

This is the correct Kummer 1-motive for retaining one common source together
with the two periods `log(3)` and `log(6)`.  Its rank-three realization has
one weight-zero line and two toric weight-minus-two lines.  In the covariant
convention its relative integral Smith data are

```text
SNF(F)=(1,p,p),       SNF(V)=(1,1,p),       FV=pI_3. (1.2)
```

The two nonunit Frobenius factors are genuine, but they are exactly the two
toric weight factors already present in the realization.  The return owns
the complementary factor, and the complete round trip has determinant
`p^3`.  There is no corrected post-Smith gain.

At `p=2,3`, logarithmic monodromy has boundary vectors

```text
mu_2=column(0,1),          mu_3=column(1,1).           (1.3)
```

Both are primitive and rank one.  Their Smith form is `(1)`, so the log
boundary preserves the common source but contributes no nonunit index.

No natural rank-two subquotient keeps all the required information:

```text
toric rank-two quotient:  F=(p,p), keeps two torus labels but loses source;
mixed rank-two quotient:  F=(1,p), keeps source but only one character
                          r log(3)+s log(6).
```

Exterior powers do not repair this:

```text
Lambda^2 F: (p,p,p^2),   Lambda^2 V: (1,p,p), round p^2 I_3;
Lambda^3 F: (p^2),       Lambda^3 V: (p),     round p^3.       (1.4)
```

Every factor in (1.4) is a product of the original factors in (1.2), not an
independent multiplicity provider.

The motive retains the labelled values `3,6`, but the T4 node resultant and
the T2 bottom index are external maps on different based lattices:

```text
T4 node evaluation Smith:       (1,3),
T2 literal bottom return Smith: (1,72),
relative index:                 72/3=24.              (1.5)
```

At `p=3`, the raw equality `v_3(det F)=2=v_3(72)` is numerical only.  `F`
does not map to the T2 bottom lattice, and its two factors are canceled by
the F/V return ledger.  At `p=2`, `v_2(det F)=2` is smaller than
`v_2(72)=3`, while the node resultant has no 2-primary factor.  Monodromy is
primitive at both primes.  Thus no prime supplies a nonzero net multiplicity
after return, boundary, saturation, resultant, and bottom costs are charged.

```text
COMMON_SOURCE_AND_TWO_LOG_PERIODS: RETAINED IN FULL RANK3 OBJECT
RANK3_FROBENIUS_SMITH: (1,p,p)
RANK3_VERSCHIEBUNG_SMITH: (1,1,p)
RANK3_ROUND_TRIP: pI_3
P2_P3_MONODROMY_SMITH: (1), PRIMITIVE RANK ONE
MIXED_RANK2_FROBENIUS_SMITH: (1,p)
MIXED_RANK2_PERIOD_DIMENSION: ONE
TORIC_RANK2_FROBENIUS_SMITH: (p,p)
LAMBDA2_FROBENIUS_SMITH: (p,p,p^2)
LAMBDA2_CORRECTED_GAIN: ZERO
LAMBDA3_FROBENIUS_SMITH: (p^2)
LAMBDA3_CORRECTED_GAIN: ZERO
T4_NODE_RESULTANT_SMITH: (1,3)
T2_BOTTOM_RETURN_SMITH: (1,72)
T4_TO_T2_RELATIVE_INDEX: 24
SIMULTANEOUS_INTRINSIC_OWNER_OF_LOGS_SOURCE_3_AND_72: NONE
NET_ARITHMETIC_THETA_MULTIPLICITY_GAIN: ZERO
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Rank-three crystalline F/V calculation

Choose an integral basis `(e_0,t_3,t_6)` compatible with the weight
filtration, where `e_0` is the source-lattice grade and `t_3,t_6` are the
two toric grades.  Up to semilinearity and integral extension entries, the
linearized operators have the form

```text
F = [1 a b],             V = [p -a -b],
    [0 p 0]                  [0  1  0]
    [0 0 p]                  [0  0  1].               (2.1)
```

Direct multiplication gives `FV=VF=pI_3`.  The unit in the upper-left
corner makes the first Smith factor one.  Every `2x2` minor is divisible by
`p`, one such minor equals `p`, and the determinant is `p^2`.  Hence

```text
SNF(F)=(1,p,p).                                        (2.2)
```

For `V`, there are unit entries, the gcd of the `2x2` minors is one, and
the determinant is `p`, giving

```text
SNF(V)=(1,1,p).                                        (2.3)
```

The extension entries `a,b` do not change either result.  Inverting `F`
requires `p` denominators on the two-dimensional toric quotient; returning
with `V` gives the same complete index bookkeeping.  Saturating `im F`
removes the apparent toric index rather than converting it into gain.

At primes away from `6`, this is the ordinary crystalline realization.
Andreatta--Barbieri-Viale construct crystalline realizations of Deligne
1-motives and their de Rham comparison in
[Crystalline realizations of 1-motives](https://arxiv.org/abs/math/0302161).
At `p=2,3` equation (2.1) describes the weight-graded Frobenius of the
logarithmic realization; the boundary data must additionally be included.

## 3. Log boundary and nilpotent monodromy

Raynaud's geometric monodromy for a toric 1-motive is the valuation map

```text
mu_p: Z -> X_*(G_m^2)=Z^2,
1 |-> (v_p(3),v_p(6)).                                (3.1)
```

Thus (1.3) follows.  Both columns are primitive:

```text
gcd(0,1)=1,                 gcd(1,1)=1.               (3.2)
```

Raynaud's primary treatment is
[1-motifs et monodromie geometrique](https://www.numdam.org/article/AST_1994__223__295_0.pdf).

In the Dieudonne-direction convention compatible with `FNV=N`, the
nilpotent operator may be displayed as

```text
N(e_0)=0,
N(t_3)=v_p(3)e_0,
N(t_6)=v_p(6)e_0.                                    (3.3)
```

It has `N^2=0` and rank one at both bad primes.  Changing variance reverses
the displayed direction but not its rank or Smith factors.  The relation
between logarithmic Barsotti--Tate monodromy and Raynaud monodromy, including
`FNV=N`, is established by Bertapelle--Candilera--Cristante:
[Monodromy of logarithmic Barsotti--Tate groups attached to 1-motives](https://arxiv.org/abs/math/0307059).

Log-prismatic Dieudonne theory realizes the same log `p`-divisible object on
the absolute log-prismatic site; it does not add a second copy of the prism
ideal or of `p`.  See Wurthen--Zhao,
[Log prismatic Dieudonne theory](https://arxiv.org/abs/2310.15732).

The important finite conclusion is (3.2): boundary saturation has index one.
There is no hidden factor `2` or `3` in `N` that can survive as theta gain.

## 4. All natural rank-two subquotients

There are two weight types.

### 4.1 The toric quotient

The canonical weight-minus-two quotient has basis `(t_3,t_6)` and

```text
F_T=pI_2,             V_T=I_2.                        (4.1)
```

It retains the two torus-coordinate labels but discards `e_0`.  Therefore it
does not retain the Kummer extension classes `log(3),log(6)` as extensions
from a common source.  Its `(p,p)` factors are precisely the two already
counted in (2.2).

### 4.2 Mixed Kummer quotients

Every primitive torus character `(r,s):G_m^2->G_m` gives a quotient

```text
O_{3,6} -> M(3^r 6^s).                                (4.2)
```

Its realization has one weight-zero and one toric line, so

```text
SNF(F_(r,s))=(1,p),       SNF(V_(r,s))=(1,p),
F_(r,s)V_(r,s)=pI_2.                                  (4.3)
```

Its single extension period is

```text
r log(3)+s log(6).                                    (4.4)
```

Thus it retains the common source but collapses the ordered pair of periods
to one scalar.  If `(r,s)` is not primitive, saturation divides by
`gcd(r,s)` and charges the corresponding finite isogeny; it cannot improve
the ledger.

There is no rank-two Kummer **submotive** containing the common source and a
one-dimensional subtorus containing `(3,6)`: the only multiplicative relation

```text
3^r 6^s=1
```

has `r=s=0`.  Hence the smallest subtorus containing the point is all of
`G_m^2`.  The full rank-three object is minimal for simultaneously retaining
the source and both node periods.

## 5. Exterior powers

Use the basis

```text
e_0 wedge t_3,       e_0 wedge t_6,       t_3 wedge t_6.
```

Taking the second exterior power of (2.1) gives, up to signs fixed by the
basis order,

```text
Lambda^2 F = [p 0 -bp],       Lambda^2 V = [p 0  b],
             [0 p  ap]                     [0 p -a]
             [0 0 p^2],                    [0 0  1]. (5.1)
```

Therefore

```text
SNF(Lambda^2 F)=(p,p,p^2),
SNF(Lambda^2 V)=(1,p,p),
(Lambda^2 F)(Lambda^2 V)=p^2 I_3.                    (5.2)
```

The two mixed wedge directions can still distinguish the two torus labels,
but both have Frobenius factor `p`; there is no unit grade and hence no
`(1,p)` packet.  The third factor `p^2` is their exterior product, not a new
arithmetic operator.

On the determinant line,

```text
Lambda^3 F=p^2,       Lambda^3 V=p,
(Lambda^3 F)(Lambda^3 V)=p^3.                        (5.3)
```

The induced derivation `Lambda^2 N` has rank one and primitive Smith factor
one at `p=2,3`; `Lambda^3 N=0`.  Thus neither exterior construction creates
a nonunit boundary factor.  Counting `p^2` from (5.2) or (5.3) in addition
to the two factors of (2.2) would count the same slopes twice.

## 6. T4 node resultant is not intrinsic Frobenius data

The T4 two-node matrix acts on the production-grade basis `(1,x)`:

```text
C_(3,6)=[1 3],       det C_(3,6)=3,
          [1 6]
SNF(C_(3,6))=(1,3).                                  (6.1)
```

The Kummer motive contains the point `(3,6)` in its torus, but it does not
canonically identify the production-grade lattice `(1,x)` with either its
weight-zero/toric filtration or a mixed rank-two quotient.  In particular,
the constant column in (6.1) is not the Kummer source line together with one
of the toric lines by definition; an intertwining based map is required.

Returning from node values to grade coefficients uses denominator `3`.
Saturating the image of (6.1) removes the index `3`; retaining it makes it a
resultant owner that must be charged once.  It cannot simultaneously be
called a Frobenius factor.

## 7. T2 bottom index 72

The fixed `B=5` T2 rank-two bottom return has

```text
SNF(R_T2)=(1,72),             72=2^3 3^2.             (7.1)
```

This is the exact restricted-return obstruction proved in
`T2-B5-MINIMAL-RANK2-CHAIN-EXTENSION-AUDIT.md`.  Saturating its first row
costs `72` and gives a unimodular return.  Comparing it with (6.1) leaves

```text
72/3=24=2^3*3.                                       (7.2)
```

Equation (7.2) is a relative index, not an additional number to add to both
`72` and `3`.  An actual bridge must choose a factorization and assign each
prime factor to one map exactly once.

The local ledger is:

| prime | node resultant | T2 bottom | raw `det F` | log boundary | corrected Kummer gain |
|---|---:|---:|---:|---:|---:|
| `2` | `v_2=0` | `v_2=3` | `v_2=2` | primitive | `0` |
| `3` | `v_3=1` | `v_3=2` | `v_3=2` | primitive | `0` |

At `p=3`, the matching exponent `2` between `det F` and `72` is tempting but
invalid for three independent reasons:

1. `F` acts on the Kummer realization, not the T2 returned lattice;
2. `V`/inversion/saturation cancels its full toric index;
3. the same two slopes reappear in exterior powers and may not be recounted.

At `p=2`, even the uncorrected exponent is insufficient.  No combination of
the primitive monodromy column and the node resultant supplies the missing
third factor.

## 8. Simultaneous-retention test

The full rank-three motive satisfies exactly:

```text
two Kummer periods: yes;
one common source: yes;
labelled torus point (3,6): yes.
```

It does not intrinsically contain:

```text
the production-grade basis (1,x);
the evaluation determinant 3 as a realization Smith factor;
the T2 exterior lines tau_5,sigma_*;
the literal T2 bottom return of index 72;
the actual T2 weighted Gram;
a label-preserving Gamma-to-grade map.
```

Keeping all of (1.1) therefore requires rank three, while both T4 evaluation
and T2 bottom return are rank-two external consumers.  Every natural
rank-two Kummer quotient loses one of the two logarithm directions.  Every
exterior-power attempt changes the weight packet and pays the matching
return.  There is no single same-object diagram currently carrying all four
of

```text
(log(3),log(6)), common source, resultant 3, bottom index 72.             (8.1)
```

Consequently `O_{3,6}` is the correct arithmetic host for the periods and
common source, but it is not by itself an arithmetic theta-multiplicity
provider.  A new comparison theorem would have to map its rank-three
filtered log-prismatic realization to the actual T4 and T2 based lattices,
prove compatibility with `F,V,N`, and charge the relative index `24` and
metric norms.  No such theorem is supplied by ordinary Kummer, crystalline,
or log-prismatic realization theory.

## 9. Reproduction

Run

```text
python computations/check_t4_common_source_kummer_theta_potential.py
```

The checker verifies exactly:

```text
rank-three F/V matrices for arbitrary integral extension entries;
Smith data and round trips on Lambda^1, Lambda^2, and Lambda^3;
p=2,3 primitive monodromy and its induced exterior actions;
the two types of natural rank-two quotient;
the one-character period formula for mixed quotients;
node Smith (1,3), T2 Smith (1,72), and relative index 24;
the once-paid local valuation ledger.
```

