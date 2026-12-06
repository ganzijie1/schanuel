# Monic division contracts the full frequency-grid Koszul complex

Status: THEOREM for arbitrary monic separated polynomials; application to
the full frequency grid of Note 87.

## 1. A separated monic complete intersection

Let `R` be a commutative ring, let `f(x),g(y)` be monic polynomials of
degrees `P,Q`, and put `S=R[x,y]`.  Consider

```text
C_2=S e_xy --d_2--> C_1=S e_x direct_sum S e_y --d_1--> C_0=S,
d_1(a e_x+b e_y)=f a+g b,
d_2(c e_xy)=-g c e_x+f c e_y.                            (1.1)
```

For any `q in S`, write ordered monic division

```text
q=f Q_f(q)+R_f(q),       deg_x R_f(q)<P,
R_f(q)=g Q_g(R_f(q))+R_gR_f(q),       deg_y R_gR_f(q)<Q. (1.2)
```

Let `pi(q)=R_gR_f(q)` and include this remainder rectangle back into `S`.

## 2. Explicit contraction

Define

```text
h_0(q)=Q_f(q)e_x+Q_g(R_f(q))e_y,                          (2.1)
h_1(a e_x+b e_y)=Q_f(b)e_xy.                             (2.2)
```

### THEOREM 2.1 -- MONIC-DIVISION STRONG RETRACT

The maps in (2.1)--(2.2) satisfy

```text
d_1h_0=1-i pi,
h_0d_1+d_2h_1=1,
h_1d_2=1,                                                 (2.3)
```

and `pi i=1`, `pi h=h i=h^2=0`.  Hence (1.1) retracts
integrally onto the standard remainder module

```text
R[x,y]/(f,g),       deg_x<P, deg_y<Q.                     (2.4)
```

### Proof

The first identity is exactly (1.2).  To check degree one, divide the
second component as `b=fQ_f(b)+R_f(b)`.  Ordered division of `fa+gb` gives

```text
h_0(fa+gb)=(a+gQ_f(b))e_x+R_f(b)e_y.                     (2.5)
```

On the other hand

```text
d_2h_1(ae_x+be_y)=-gQ_f(b)e_x+fQ_f(b)e_y.                (2.6)
```

Their sum is `ae_x+be_y`.  Finally `Q_f(fc)=c`, which gives
`h_1d_2=1`.  The side conditions follow from uniqueness of monic
remainders. QED.

Note 998 is the special case `f=x^P,g=y^Q`.

## 3. The integer frequency grid

For Note 87 take

```text
f=P_B(u)=product_(m=0)^(B-1)(u-m),
g=P_B(v)=product_(m=0)^(B-1)(v-m),       B=2L+1.          (3.1)
```

Both are monic in `Z[u]` and `Z[v]`, so Theorem 2.1 gives an integral
strong deformation retract of the complete grid Koszul complex.  In the
division-adapted bases

```text
{u^i:i<B} union {P_B(u)u^j:j>=0}                         (3.2)
```

and its `v` analogue, every contraction coefficient is `0,+1,-1`.

The transition from (3.2) to monomials is triangular and its entries are
signed Stirling coefficients of `P_B`; through degree `<2B` their maximum
logarithmic size is `O(B log B)=O(L log L)`.  The inverse transition has
the same bound by the standard Stirling recurrence.  Therefore the grid
contraction has the required maximum-operator-height scale without a
factor equal to the number of grid rows.

### COROLLARY 3.1 -- FREQUENCY PART OF THE MODEL RETRACT

The two-variable frequency-grid factor in the model complex of Note 997
has an explicit integral contraction, and its transition height through
the second block is `O(L log L)`.

Together with Note 998, both rectangular Koszul factors--amplitude and
frequency--now have native strong deformation retracts.  The remaining
model problem is their non-external Appell coupling, the checkerboard
Sylvester quotient, and the terminal quota projection.

## 4. Verification

`tools/check_monic_grid_koszul_sdr.py` verifies (2.3) exactly for many
nontrivial monic pairs and polynomial inputs, and separately checks the
integer grid polynomials through the second-block degree range.

