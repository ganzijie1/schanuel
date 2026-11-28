# T4/CRC-6 joint-growth height ledger

Date: 2026-11-26

## 1. Verdict

For the actual coefficient-Toeplitz column

```text
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s)m^(t-s)(k)_(r-t+s)j^(k-r+t-s),          (1.1)
```

with

```text
0<=s<=q, 0<=m<M, 0<=k<E,
0<=j<=B, 0<=r<=R,
```

there is a uniform maximum-column bound

```text
||Phi_col||_1
 <= (R+1)(B+1)^E 2^((M-1)B)
       max(1,M+E-2)^R.                                      (1.2)
```

It is independent of `q`.  A fixed second-order conormal/Koszul
Hasse--Schmidt block contributes at most a further factor
`C_p(M+1)^2`; the Spencer collar return has exact maximum coefficient
`(q+1)(E-1)`.

Under the canonical Roy scaling

```text
q,R <= N^t0,   B<=N^t1,   E<=N^s0,   M<=N^s1,
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),                (1.3)
```

the logarithm of the maximum decorated column is

```text
O_p(N^(32/25) log N)=o(N^(27/20)),                           (1.4)
```

with exact power margin `u-s0=7/100`.  Thus the CRC-6
**per-column Roy-smallness transfer is subcritical** for this actual
`Phi_q` height ledger.

This does not make a raw Gram or determinant estimate subcritical.  If one
uses Hadamard before cancelling the common based bulk or restricting to the
primitive rank-one quotient, the rank multiplier produces power `107/25`,
far above `u=27/20`.  Maximum column height, matrix cardinality, and
determinant/Gram charge are therefore three distinct ledgers.

## 2. Proof of the column bound

Put `v=t-s` and `a=r-v`.  On the support of (1.1),

```text
0<=v<=r,       0<=a<=k,       v+a=r.                         (2.1)
```

For fixed `j,r`, summing all target degrees `t=s+v` gives

```text
sum_v |Phi[(s+v,j,r),(s,m,k)]|
 <=2^(mj)(j+1)^k sum_v binom(r,v)m^v k^(r-v)
 = 2^(mj)(j+1)^k(m+k)^r.                                    (2.2)
```

Here `|(k)_a|<=k^a`, and `j^(k-a)<=(j+1)^k` also covers `j=0` with the
standard `0^0=1` convention.  Since

```text
m<=M-1, k<=E-1, j<=B, r<=R,
```

summing (2.2) over the `(B+1)(R+1)` pairs `(j,r)` proves (1.2).  The proof
also shows why `q` does not occur: changing `s` only translates the supported
target degree `t`, without changing a coefficient.

## 3. Second-order relation height

For a weighted one-axis Roy derivation

```text
delta_m=partial_U+mV partial_V+mW partial_W
```

and the fixed relations

```text
f=V-U^2,          g=W-UV,
```

the first two derivatives are

```text
delta_m f=mV-2U,
delta_m^2 f=m^2V-2,
delta_m g=mW-V-mUV,
delta_m^2 g=m^2W-2mV-m^2UV.                                 (3.1)
```

Including the coefficient `2` in the lower-middle block of

```text
J_2(d)=[d,0,0; d',d,0; d'',2d',d],                          (3.2)
```

every coefficient-column norm is at most `8(m+1)^2`.  For an arbitrary
fixed relation prime and fixed resolution the same argument is

```text
H_rel,2 <= C_p(M+1)^2.                                      (3.3)
```

The constant may depend on the relation data, as permitted by Roy's
quantifier order.  Its logarithm is only `O_p(log(M+1))`.  Hence multiplying
(1.2) by (3.3) does not change the power exponent in (1.4).

The collar arrow is scalar multiplication by `-sk`, so

```text
H_collar=(q+1)(E-1).                                        (3.4)
```

Even though its value can have power `t0+s0`, its **logarithmic height** is
only `O(log N)`.  Confusing a polynomial coefficient with its logarithmic
height would create a false supercritical term.

## 4. Roy exponent substitution

Taking logarithms in (1.2) gives

```text
log H_Phi <=
  (M-1)B log 2
  +E log(B+1)
  +R log max(1,M+E-2)
  +log(R+1).                                                 (4.1)
```

The corresponding power exponents are

| term | exponent |
|---|---:|
| mode-colour `MB` | `s1+t1=63/50` |
| Euler-colour `E log(B+1)` | `s0=32/25` |
| ordinary-degree `R log(M+E)` | `t0=6/5` |
| second conormal factor | `0` |
| collar coefficient | `0` |

Thus

```text
g_col=max(63/50,32/25,6/5)=32/25
     <27/20=u,          u-g_col=7/100.                       (4.2)
```

This agrees with the independent fixed-relation Roy-smallness transfer: a
column initially bounded by `exp(-N^u)` remains

```text
exp(-N^u+O_p(N^(32/25)log N))
 =exp(-N^u+o(N^u)).                                         (4.3)
```

## 5. Cardinality is not column height

The same scaling gives the following counts:

```text
number of source columns  =Theta(qME),
number of target rows     =Theta((q+R)BR),
forward collar cells      =Theta(MEq),
cancellable bulk cells    =Theta(Mq^2).                      (5.1)
```

Their exponents are respectively

```text
157/50,       3,       157/50,       153/50.                 (5.2)
```

The last two formulas use `q<E`, which follows from `t0<s0`.  Therefore the
canonical growing window never enters the fixed-`E` stable regime
`q>=E-2`.  Applying the stable collar count `ME(E+1)/2` here would be an
incorrect asymptotic substitution.

Cardinality contributes only `log(number of columns)=O(log N)` when one
sums a bounded family once.  It must not be multiplied into (4.1) merely
because the ambient Hilbert space is large.  Conversely, a determinant does
multiply logarithmic column height by a rank, so cardinality cannot be
discarded from a determinant ledger.

## 6. Explicit raw determinant barrier

A direct Hadamard estimate on the uncancelled `Phi_q` has rank bounded by

```text
rho <= min(N^(157/50+o(1)),N^(3+o(1)))=N^(3+o(1)).            (6.1)
```

Combining (6.1) with (4.2) yields the method cost

```text
rho log H_Phi <= O(N^(3+32/25+o(1)))
               =O(N^(107/25+o(1))).                          (6.2)
```

Since `107/25>27/20`, (6.2) is unusable for the Roy contradiction.  This is
a failure of the raw Hadamard method, not a lower bound on the actual
determinant.

Likewise, charging every collar cell separately in a determinant gives

```text
O(N^(157/50+o(1))),                                         (6.3)
```

already supercritical.  Therefore neither the full determinant nor an
ambient Gram determinant follows from the maximum-column theorem.

The correct downstream consumer must first use literal common-bulk
cancellation and then compute the intrinsic primitive rank-one quotient or
the actual T2 leverage.  A Gram ratio may cancel rank terms, but that requires
the still-open same-object T2 theorem; it cannot be inferred from (1.2).

## 7. Exact completion boundary

This ledger proves:

```text
actual Phi maximum-column height under joint growth       subcritical;
fixed second conormal/Koszul height                       subcritical;
Spencer collar coefficient height                         subcritical;
CRC-6 entrywise Roy-smallness preservation                subcritical.
```

It does not prove:

```text
raw full determinant/Gram charge                           subcritical;
bounded coefficients for an arbitrary certificate solver;
the actual T2 weighted primitive quotient on this endpoint;
arbitrary-prime all-window resolution compatibility.
```

In particular, column count can enter CRC-6 only logarithmically after an
explicit bounded linear combination is supplied.  If that combination is
constructed by an uncontrolled determinant or inverse, the supercritical
barrier (6.2) returns.

## 8. Low-memory checker

Run

```text
python computations/t4_joint_growth_height_ledger.py
```

It checks (1.2) on 192 exact parameter boxes without constructing a large
matrix, verifies (3.1) and the second Hasse bound, and performs the rational
exponent ledger.  It emits

```text
crc6_per_column_smallness_subcritical=True,
raw_gram_or_determinant_subcritical=False,
hilbert_rank_multiplier_used_in_crc6=False,
JOINT_GROWTH_HEIGHT_LEDGER=PASS.
```

## 9. Joint B/R support correction

The sentence in Section 6 that the downstream consumer “must first use
literal common-bulk cancellation” is only a conditional method requirement,
not an available standard-coordinate construction. The exact support graph
in `T4-JOINT-BR-TARGET-COLLAR-AND-SCHUR.md` proves more sharply:

```text
B growth: every old source column enters the target-seeded collar;
R growth: the same holds once M>=2 and B>=1.
```

Thus standard-coordinate joint B/R collar cancellation has zero common
source rank. The column-height theorem in this ledger remains valid, but its
downstream consumer must now be either an explicit low-height integer Schur
elimination

```text
B_tail=Y A_old,       C_new=A_old Z,
```

or a controlled rational isogeny with a named finite denominator and the
same cyclic consumer. Neither follows from the maximum-column estimate.
Cardinality still cannot be charged through a raw determinant.
