# T2 `Pi_B`: holonomic screen and an explicit projective-margin target

## 0. Outcome

This note treats

```text
Pi_B=det(M_B E) det(N_B adj(J_B)E)
```

as a sequence in its own right.  It does not count the identity
`Pi_B=(det J_B)^2 m_B m_(B+2)` as progress.

There is no all-`B` positivity proof here.  There are two new rigorous
outputs.

1. Exact reduction modulo `p=1000003` excludes, on both parity branches,
   every rational formula `p(B)/q(B)` with
   `deg p<=3, deg q<=3`.  It also excludes the scalar Ore boxes

   ```text
   (order, coefficient degree)
   =(1,0),(1,1),(1,2),(2,0),(2,1),(3,0).
   ```

   These are global no-go results for the displayed ansatz classes, proved
   by finite full-rank certificates.  They are not a claim that `Pi_B` is
   non-holonomic.

2. The fixed-section cross gap admits a stronger, explicit margin target.
   With

   ```text
   T_B=[alpha beta; gamma delta],
   x=-alpha, y=beta, z=-gamma, w=delta,
   ```

   exact computation suggests

   ```text
   odd B>=5:  y/x-w/z > 1/(2 B^4),
   even B>=6: y/x-w/z > 1/(20 B^4).                   (0.1)
   ```

   The inequalities hold exactly for `5<=B<=20`, but this is **FINITE SCAN
   ONLY**.  After clearing denominators they become one explicit signed
   remainder polynomial, given in section 6.  Proving that remainder positive
   for all `B` would be a genuine, quantitatively stronger consumer for an
   asymptotic or interval argument.

## 1. Exact modular sequence

All rational denominators are nonzero modulo

```text
p=1000003.
```

The exact residues are

| `B` | `Pi_B mod p` | `B` | `Pi_B mod p` |
|---:|---:|---:|---:|
| 5 | 222556 | 6 | 951071 |
| 7 | 484739 | 8 | 896705 |
| 9 | 372001 | 10 | 618526 |
| 11 | 516482 | 12 | 101920 |
| 13 | 762392 | 14 | 680592 |
| 15 | 646528 | 16 | 989369 |
| 17 | 219801 | 18 | 633503 |
| 19 | 462807 | 20 | 527646 |

These residues are obtained from the original exact rational matrices, not
from decimal approximations.  Reduction is performed entrywise before the
small determinants are taken, which keeps memory bounded.

## 2. Rational-function exclusion through degree three

For one parity, suppose

```text
Pi_B=p(B)/q(B),       deg p<=3, deg q<=3.              (2.1)
```

At each of the eight sampled parameters, cross multiplication gives one
homogeneous linear equation in the eight coefficients of `(p,q)`.  On both
parities the resulting `8 x 8` matrix has rank eight modulo `1000003`.

Therefore the same matrix has rank eight over `Q`.  No nonzero coefficient
pair `(p,q)` can satisfy all eight exact equations.  In particular, no
global identity of the form (2.1) exists.  Every smaller numerator or
denominator degree is a subspace of this ansatz and is excluded as well.

This is a rigorous global exclusion of a template class: a global formula
would necessarily satisfy the eight samples.  It does not exclude rational
functions of degree four or higher.

## 3. Scalar Ore exclusion

Write the odd and even sequences as `Y_j`, with `B=2j+5` and `B=2j+6`
respectively after shifting the index to start at `j=0`.  Test

```text
sum_(i=0)^r p_i(j) Y_(j+i)=0,       deg p_i<=d.         (3.1)
```

The exact modular ranks are:

| order `r` | degree `d` | equations | columns | odd rank | even rank |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 7 | 2 | 2 | 2 |
| 1 | 1 | 7 | 4 | 4 | 4 |
| 1 | 2 | 7 | 6 | 6 | 6 |
| 2 | 0 | 6 | 3 | 3 | 3 |
| 2 | 1 | 6 | 6 | 6 | 6 |
| 3 | 0 | 5 | 4 | 4 | 4 |

Every displayed coefficient matrix has full column rank.  Thus no nonzero
recurrence in any displayed box can hold globally.

The next unresolved rectangular Ore boxes are not merely a matter of more
linear algebra.  For example, `(r,d)=(1,3)` has eight coefficient columns
but only seven equations from eight terms.  `(2,2)` has nine columns and six
equations.  More exact terms are required before either can be falsified.

No independent holonomic-order bound is known.  Consequently these rank
certificates cannot be promoted to a non-holonomicity theorem.

## 4. Why creative telescoping has no present input certificate

Creative telescoping needs a summand or integral representation with a
proved holonomic annihilator in the parameter.  The current definition of
`Pi_B` contains:

* a top-cap solve whose entries move with `B`;
* a product of `Theta(B)` regular transfer matrices;
* a parity-dependent defect row pair;
* the nonlocal coordinate connection `J_B`.

No fixed hypergeometric summand, fixed-dimensional proper-hypergeometric
multiple sum, or previously certified holonomic matrix product is available.
The companion identity from the preceding audit reconstructs its lower
blocks using `B+4` data and therefore is not an annihilating operator.

Running a guessing package on the residue list would not produce a
certificate.  A valid creative-telescoping route must first express the
moving product as a fixed summation/integral object and prove the telescoper
applies without singular parameters.

## 5. A quantitative projective gap

Let

```text
C_B=M_B E=[a b; c d],
C_(B+2)=[A H; C D],
T_B=C_(B+2)C_B^(-1)=[alpha beta; gamma delta].          (5.1)
```

The letter `H` is used for the upper-right target entry to avoid confusing
it with the parameter `B`.  On the exact range `5<=B<=20`,

```text
x=-alpha>0,  y=beta>0,  z=-gamma>0,  w=delta>0.        (5.2)
```

The determinant condition is

```text
yz-xw>0.                                               (5.3)
```

Instead of merely asking for (5.3), define the projective gap

```text
Delta_B=y/x-w/z=(yz-xw)/(xz).                          (5.4)
```

The exact finite data satisfy the stronger margins

```text
odd B:  Delta_B>1/(2B^4),
even B: Delta_B>1/(20B^4).                             (5.5)
```

The constants deliberately leave room below the smallest checked scaled
gaps.  On `5<=B<=20`, the observed minima are

```text
min_odd B^4 Delta_B > 0.91,
min_even B^4 Delta_B > 0.058.
```

These decimal bounds are descriptive only.  The checker proves (5.5) by
exact rational comparison.

## 6. Denominator-free signed remainder

Define the four numerator bilinears

```text
A0=A*d-H*c,          B0=H*a-A*b,
G0=C*d-D*c,          D0=D*a-C*b.                       (6.1)
```

They satisfy

```text
m_B alpha=A0,        m_B beta=B0,
m_B gamma=G0,        m_B delta=D0.                     (6.2)
```

Since all four entries of `T_B` have the finite sign pattern in (5.2), the
corresponding numerator signs on the checked range are

```text
A0>0, B0<0, G0>0, D0<0                               (6.3)
```

because `m_B<0`.  Direct expansion gives

```text
A0*D0-B0*G0=m_B*m_(B+2).                              (6.4)
```

For `k=2` on the odd branch and `k=20` on the even branch, put

```text
R_B^(k)
 =k B^4 (A0*D0-B0*G0)-A0*G0.                          (6.5)
```

Using (6.2),

```text
R_B^(k)=m_B^2 [k B^4(yz-xw)-xz].                       (6.6)
```

Therefore, under `x,z>0`,

```text
R_B^(k)>0  <=>  Delta_B>1/(kB^4).                     (6.7)
```

Equation (6.5) is the genuinely new consumable inequality.  It is a
polynomial in the eight adjacent fixed-section entries and `B`; it has no
division and provides an explicit positive margin rather than restating
`m_Bm_(B+2)>0`.

The exact all-`B` target is now:

```text
odd B>=5:  A0>0, B0<0, G0>0, D0<0, R_B^(2)>0;
even B>=6: A0>0, B0<0, G0>0, D0<0, R_B^(20)>0.         (6.8)
```

Proving (6.8) would imply `m_B<0` by the two base cases.  Unlike the bare
cross-product inequality, the remainder has a specified `B^-4` separation
that an effective asymptotic estimate or rational interval enclosure can
consume.

## 7. Asymptotic evidence boundary

The scaled values `B^4 Delta_B` do not yet form one proved monotone sequence.
On the finite window, the odd branch falls toward a value still above `0.9`,
while the even branch first falls and then rises.  Hence neither monotonicity
nor a limiting constant is asserted.

A valid signed-remainder expansion would have to prove, separately by
parity,

```text
Delta_B=c_parity/B^4 + error_B,
|error_B| <= eta_parity/B^4,
c_parity-eta_parity > 1/k.                            (7.1)
```

No such expansion with a rigorous error term is currently available.  The
finite values only motivate the safe margins in (5.5); they do not prove
(7.1).

## 8. Why Sturm is still unavailable

The remainder (6.5) is polynomial in adjacent matrix entries, but those
entries have not been shown to be fixed-degree rational functions of `B`.
The degree-three rational-function certificate in section 2 proves that
`Pi_B` itself has no such low-degree representation.

Therefore there is no scalar polynomial in `B` to which Sturm's theorem can
honestly be applied.  A Sturm route becomes valid only after deriving a
fixed rational formula or a finite recurrence with a proved order/degree
bound and controlled singular set.

## 9. Exact status

### Proved globally for the displayed ansatz classes

* no rational formula `p(B)/q(B)` with both degrees at most three;
* no scalar polynomial-coefficient recurrence in the six Ore boxes of
  section 3.

### Proved as algebraic identities

* the projective-gap formula (5.4);
* the numerator identities (6.2)-(6.4);
* equivalence of the signed remainder and the quantitative margin (6.6)-(6.7).

### Finite scan only

* the signs (5.2)-(6.3) for `5<=B<=20`;
* the margin inequalities (5.5) and remainder positivity on that range.

### Open

* the all-`B` sign and remainder target (6.8);
* every larger Ore box not covered by the rank table;
* any holonomic-order theorem or creative-telescoping certificate;
* any asymptotic expansion with a signed effective remainder;
* `Pi_B>0` and `m_B<0` for all `B`.

## 10. Reproduction

Run the low-memory core checker:

```powershell
python computations/check_t2_pi_holonomic_margin_audit.py
```

For a slower reconstruction of all exact finite margin samples, run:

```powershell
python computations/check_t2_pi_holonomic_margin_audit.py --full-margin-scan
```

The checker verifies the modular full-rank certificates from the stored exact
residues, reconstructs initial residues from the original rational matrices,
and checks the signed-remainder identity.  The optional mode reconstructs the
full `5<=B<=20` margin window.  It explicitly reports that the all-`B`
remainder inequality remains open.
