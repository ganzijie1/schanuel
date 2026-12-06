# The shifted layer-coupling syzygy completes the first `kappa` differential

## 1. Function-valued row relations

On one angular chart put

```text
A_h(z)=P(partial_z)^h T_h(z),
C_h(z)=P(partial_z)^h(T_(h+1)(z)+zT_h(z)),       h>=3.   (1.1)
```

The coefficients of `A_h` and `C_h` are the actual Hermite-row columns of
Note 1002.  Note 1005 identifies the first, `q=0`, operator syzygy.  For a
finite chart complex one needs the identity at every coefficient shift.

## 2. Exact function identity

### Theorem 2.1

The row-valued functions satisfy

```text
A_(h+1)=P C_h-{zP+(h+1)P'}A_h.                   (2.1)
```

### Proof

Substitute (1.1) in the right side.  The only point is the Weyl formula

```text
P^(h+1)z=zP^(h+1)+(h+1)P'P^h.                    (2.2)
```

Consequently

```text
P^(h+1)(T_(h+1)+zT_h)
-zP^(h+1)T_h-(h+1)P'P^hT_h
=P^(h+1)T_(h+1)=A_(h+1).                         (2.3)
```

This is an identity between row-relation representatives, not merely an
equality of their zero evaluations.

## 3. Coefficient-shift form

If `R_F(q)=[z^q]F(z)` and `Q(X)=sum_j q_jX^j`, define

```text
(Q star R_F)(q)=sum_j q_j (q+j)!/q! R_F(q+j).    (3.1)
```

Let `Z` be the backward shift

```text
(ZR)(q)=R(q-1), q>=1;       (ZR)(0)=0.            (3.2)
```

Taking coefficient `z^q` in (2.1) gives

```text
R_(A_(h+1))(q)
 =(P star R_(C_h))(q)
  -Z(P star R_(A_h))(q)
  -(h+1)(P' star R_(A_h))(q).                    (3.3)
```

At `q=0` the `ZP` term disappears, and (3.3) is precisely the formula in
Note 1005.  Thus its identity is the first coefficient of the full shifted
identity, not a competing formula.

## 4. Source differential

Let a formal source generator be labelled by `(type,h,q)`, where `type` is
`A` or `C`.  Define

```text
d e_(h,q)
 = e_(A,h+1,q)
  -sum_j p_j (q+j)!/q! e_(C,h,q+j)
  +1_(q>0)sum_j p_j (q-1+j)!/(q-1)! e_(A,h,q-1+j)
  +(h+1)sum_j p'_j (q+j)!/q! e_(A,h,q+j).         (4.1)
```

Let `kappa` send each formal generator to its actual row column.  Equation
(3.3) gives the strict chain identity

```text
kappa d=0.                                         (4.2)
```

Reflection gives the upper-chart copy.  A whole-column Appell reversal or
Cech orientation sign may be inserted consistently without changing
(4.2).

## 5. Exact verification and the `L=4` correction

Run

```text
python tools/check-layer-coupling-syzygy.py
```

It verifies (3.3) coefficientwise over `Q` for

```text
L=1,2,3,4;      h=3,4,5,6;      q=0,1,2,3,
```

for 64 exact identities.

At `L=4,T=44`, all-layer columns have

```text
292 columns, rank 276, kernel dimension 16.        (5.1)
```

There are eight active `h=4` shifts on each chart.  Their dependencies are
the truncated instances of (4.1).  The even coupling is necessary in the
presentation, while the differential prevents it from adding a new
minimal homology generator.

## 6. Next attachment

The adjacent-layer strand is now a literal chain complex.  Its first global
attachment is forced by the frequency-grid complete intersection:

```text
d_1=[P(u)  P(v)],
d_2=[-P(v), P(u)]^t,
d_1d_2=0.                                          (6.1)
```

The remaining local task is to identify the actual lower/upper even
coupling torsion classes with the two generators in (6.1), including the
parity-Koszul vertex and Cech signs.  Only after that identification is the
full chart source complex available for the integral SDR/HPL transfer.
