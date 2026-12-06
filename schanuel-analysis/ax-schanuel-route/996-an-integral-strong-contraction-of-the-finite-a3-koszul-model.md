# An integral strong contraction of the finite A3/Koszul model

## 1. The finite complex and its four states

Work in the normalization `B=Z[a,b]` of Notes 143--144 and take the
square amplitude cutoff

```text
P=Q=L+1,       A_L=B/(a^P,b^P).                           (1.1)
```

The four canonical Koszul states are

```text
1, e_a, e_b, e_a wedge e_b.                               (1.2)
```

They are the literal four states supplied by the cited A3/Koszul model.
They should not be confused with four additional homology classes: after
augmentation only the state `1` survives, with coefficient module `A_L`.

Restrict the standard Koszul resolution to the finite multidegree box
`0<=i,j<=2L+1`.  Use the ordered bases

```text
C_0={a^i b^j:0<=i,j<=2L+1},
C_1={a^i b^j e_a:0<=i<=L, 0<=j<=2L+1}
    union {a^i b^j e_b:0<=i<=2L+1, 0<=j<=L},
C_2={a^i b^j e_ab:0<=i,j<=L}.                              (1.3)
```

The differential matrices are monomial signed-permutation matrices:

```text
d_1(a^i b^j e_a)=a^(i+P)b^j,
d_1(a^i b^j e_b)=a^i b^(j+P),
d_2(a^i b^j e_ab)
 =a^(i+P)b^j e_b-a^i b^(j+P)e_a.                           (1.4)
```

Equations (1.3)--(1.4) write every row, column, and nonzero matrix entry.
They are also the exact `d_0` model before any terminal deformation.

## 2. Inclusion and projection

Let

```text
H={u_ij:0<=i,j<=L}.                                        (2.1)
```

Define

```text
i(u_ij)=a^i b^j,
p(a^i b^j)=u_ij if i,j<=L, and 0 otherwise,
p(C_1 direct_sum C_2)=0.                                  (2.2)
```

Thus `H` is the rectangle monomial basis of `A_L`.  Its Gorenstein
endpoint basis and dual endpoint basis are explicitly

```text
u_ij,             u_(L-i,L-j),                            (2.3)
```

ordered, for example, by `(i+j,i,j)`.  Splitting this list by `i-j mod 4`
gives the four character-residue quota lists.  Complementation sends
character `r` to `-r`, as predicted by Note 144 when `P=Q`.

## 3. The contracting homotopy

Choose the `a`-division on the northeast overlap.  On `C_0`, put

```text
h_0(a^i b^j)=
 a^(i-P)b^j e_a,       i>=P;
 a^i b^(j-P)e_b,       i<P and j>=P;
 0,                    i,j<P.                              (3.1)
```

On `C_1`, put

```text
h_1(a^i b^j e_b)=a^(i-P)b^j e_ab,       i>=P,
h_1=0 on every other basis vector.                          (3.2)
```

Finally `h=0` on `C_2`.  Direct substitution gives

```text
d_1h_0=1-ip                         on C_0,
h_0d_1+d_2h_1=1                    on C_1,
h_1d_2=1                            on C_2.                 (3.3)
```

Therefore

```text
dh+hd=1-ip.                                                (3.4)
```

The same monomial formula immediately proves all side conditions:

```text
p i=1,       h i=0,       p h=0,       h^2=0.              (3.5)
```

This is a strong deformation retract over `Z`, hence over the ramified
coefficient ring and after adjoining the fourth root of unity.

## 4. Character and A3 compatibility

Give `a^i b^j` character `i-j mod 4` and assign

```text
char(e_a)=P,       char(e_b)=-P,       char(e_ab)=0.        (4.1)
```

Every map in (1.4), (2.2), and (3.1)--(3.2) preserves this adjusted
character.  Hence the contraction splits into the four `M_r` complexes of
Note 194.  In the simultaneous residue bases, multiplication by `eta=ab`
cycles the internal residue and commutes with this contraction wherever
both monomials remain in the box.  At a wrap it contributes exactly the
`U` or `V` monomial of Note 194.

The two possible overlap choices--divide first by `a^P` as above or first
by `b^P`--are chain-homotopic.  Their difference is supported on the
northeast double-high quadrant and is mediated by the `e_ab` state.  This
is the model form of the opposite Koszul paths and signs used in Notes
196--197.

## 5. Exact small degrees

For `L=1,2,3`, the dimensions `(dim C_2,dim C_1,dim C_0)` and homology are

```text
L=1: ( 4,16,16), dim H= 4;
L=2: ( 9,36,36), dim H= 9;
L=3: (16,64,64), dim H=16.                                 (5.1)
```

In every case

```text
rank d_2=(L+1)^2,
rank d_1=3(L+1)^2,                                         (5.2)
```

and the checker verifies (3.4)--(3.5) entrywise over the integers.  All
entries of `d,i,p,h` lie in `{0,+1,-1}`.  Thus their finite and
archimedean heights are zero, independently of `L`.

Run:

```text
python tools/verify-a3-koszul-strong-contraction.py
```

## 6. Exact scope of the construction

This supplies the requested strong contraction of the *complete model
A3/Koszul rectangle* and makes its four states, residue decomposition,
endpoint bases, and heights explicit.  It also gives canonical inclusion
and projection matrices that may be tensored with the checkerboard
Hilbert--Burch complex.

It does not yet identify the model quotient basis (2.1) with the actual
terminal quota rows.  Notes 172, 196, and 197 prove support, residue, and
incidence compatibility, but they do not write the chain map from the
rectangle monomials `u_ij` to the selected coefficient rows.  Consequently
the next finite object is now sharply defined: construct that one chain
map and conjugate (2.2), (3.1), and (3.2) through it.  The model contraction
itself contributes no denominator and no height growth.
