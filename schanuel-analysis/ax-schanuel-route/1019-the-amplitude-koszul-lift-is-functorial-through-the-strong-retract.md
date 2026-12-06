# The amplitude-Koszul lift is functorial through the strong retract

Status: theorem.  The absence of a multiplicative amplitude comparison
matrix is not an obstruction to lifting the actual spectral pullback as a
complex of rational (or integral) modules.  The strong deformation retract
of Note 998 gives a strict, composition-preserving lift of every linear map
on the amplitude quotient.  The genuinely noncommutative obstruction of
Note 1018 remains in the Weyl--frequency interaction.

## 1. Universal lift through a strong retract

Let

```text
(K,d)  --p-->  (H,0),
        <--i--
```

be a strong deformation retract:

```text
p i=1_H,       d i=0,       p d=0,
d h+h d=1_K-i p.                                (1.1)
```

For any linear map `f:H->H`, define

```text
L(f)=i f p:K->K.                                 (1.2)
```

### Theorem 1.1 -- strict retract lift

For all linear maps `f,g` on `H`,

```text
d L(f)=L(f)d=0,
L(f)L(g)=L(fg).                                  (1.3)
```

In particular, if a matrix `partial=(f_ab)` of maps between finite sums of
copies of `H` satisfies `partial^2=0`, then

```text
D=d+L(partial)                                   (1.4)
```

on the corresponding sums of copies of `K` satisfies `D^2=0`.

### Proof

The first identities follow from `di=0` and `pd=0`.  For composition,

```text
(i f p)(i g p)=i f (p i) g p=i f g p.            (1.5)
```

Thus the two cross terms and the pure `d` square in (1.4) vanish, while
`L(partial)^2=L(partial^2)=0`.

The lift of the identity is `ip`, rather than `1_K`; equation (1.1) says
that these are chain homotopic.  Hence (1.2) retains precisely the quotient
complex and leaves the complementary Koszul summand contractible.

## 2. Application to the amplitude rectangle

Take

```text
A_L=Q[x,y]/(x^(L+1),y^(L+1)),
K_A=K(x^(L+1),y^(L+1)).                           (2.1)
```

Note 998 supplies an integral strong retract with `i_A` the canonical
rectangle representative and `p_A` the monomial remainder projection.
Consequently every linear amplitude operator

```text
f:A_L^r -> A_L^s                                 (2.2)
```

has the strict lift

```text
f_tilde=i_A f p_A:K_A^r -> K_A^s.                (2.3)
```

No `A_L`-linearity or multiplicativity of `f` is required.  This point is
important for the spectral transform: its coefficients depend on the
amplitude labels `(i,j)` and need not be multiplication by one polynomial.

## 3. Lifting the actual spectral pullback

In Note 1009 the spaces `E_T`, `Q_T`, and `Rel_T` are finite linear spaces
whose amplitude coefficients lie in `A_L`.  Choose the canonical rectangle
representative in every amplitude component.  Every matrix in the exact
pullback sequence

```text
G_2 --d_2--> Q_T --pi--> Rel_T                   (3.1)
```

therefore has a strict amplitude-Koszul lift by (2.3).  All identities in
(3.1), including `pi d_2=0`, remain literal identities after lifting by
(1.3).  Reflection also lifts because it is a linear involution on `A_L`
and `L(rho)^2=L(1)=ip`, the identity on the retained summand.

The same construction lifts the spectral row map:

```text
S_T_tilde=i_A S_T.                               (3.2)
```

Projection by `p_A` returns `S_T`.  Thus the phrase "no amplitude-Koszul
lift of `S_T` or `Q_T` is known" in Note 1018 is too strong if "lift" means
a chain-level linear comparison.  Such a lift is canonical from the SDR.

What (2.3) does **not** provide is a multiplicative algebra map or a native
tensor action of every Weyl coefficient.  In particular it does not cancel
the commutator

```text
[P,zP^a+R P'P^(a-1)]=P'P^a.                     (3.3)
```

The latter requires a Weyl--grid chain lift.  Nor does the retract lift
identify the terminal pointed quotient with the circuit Macaulay inverse
system.

## 4. Integral and height control

In the division-adapted bases of Note 998, `i_A` and `p_A` have entries
`0` or `1`.  Therefore

```text
height(L(f)) <= height(f)                        (4.1)
```

in maximum-entry norms in those bases.  Returning to monomial/Appell bases
costs only the already recorded triangular transition height.  The lift
does not introduce a matrix-size multiplier or any division.

## 5. Verification

Run

```text
python tools/check-amplitude-retract-functorial-lift.py
```

The checker uses the division-adapted normal form (homology block plus
explicit contractible identity pairs) for several rectangle ranks and
checks (1.1), (1.3), and (1.4) for exact nonmultiplicative amplitude
matrices.  The identification of the actual rectangle Koszul complex with
this normal form is checked separately by Note 998's full SDR verifier.
