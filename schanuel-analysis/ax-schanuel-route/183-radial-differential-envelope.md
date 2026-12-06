# Radial differential envelope and the two-dimension jump

## 1. Radial differential-power ideals

Let `I=I(W)` and let `R=sum_i x_iD_i`. Define

```text
I_R(T)={P: R^qP belongs to I for 0<=q<T}.       (1.1)
```

### PROPOSITION 1.1

`I_R(T)` is an ideal and

```text
I^T subset I_R(T) subset I,
rad I_R(T)=I.                                   (1.2)
```

### Proof

Leibniz gives

```text
R^q(QP)=sum_(j=0)^q binom(q,j)(R^jQ)(R^(q-j)P),
```

so (1.1) is closed under multiplication by arbitrary `Q`. If a product of
`T` elements of `I` is differentiated fewer than `T` times, at least one
factor remains undifferentiated; hence the result still lies in `I`. This
proves `I^T subset I_R(T)`. The other inclusion is the `q=0` condition, and
the radical identity follows. QED.

Thus the unfiltered anchor criterion of note 44 applies verbatim to radial
jets. The difficulty is entirely the degree bound.

## 2. Infinite differential core

Put

```text
I_R(infinity)=intersection_(T>=1) I_R(T),
E_R(W)=V(I_R(infinity)).                         (2.1)
```

This is the smallest closed algebraic set detected by all polynomial
equations that vanish on `W` together with all their radial Lie
derivatives. It contains `W` and is invariant under the analytic radial
flow wherever that flow is defined.

The flow is explicit:

```text
Phi_s(x,y)=
 (e^s x_i, y_i exp(x_i(e^s-1)))_(i=1)^m.       (2.2)
```

For the counterexample point `p=(c,exp(c))`,

```text
Phi_s(p)=(e^s c,exp(e^s c)).                    (2.3)
```

Every polynomial in `I_R(infinity)` vanishes on (2.3), because its Taylor
series in `s` has coefficients `(R^qP)(p)/q!`, all zero.

## 3. Ax--Schanuel dimension jump

> **Exact refinement (Note 770).** If `A_c` is the `K_0`-Zariski closure
> of the scalar direction line `C c`, then
> `E_R(W)=A_c x G_m^m`. Hence the dimension is exactly
> `m+1+trdeg_(K_0)K_0(c_i/c_j)`, not merely bounded below by `m+1`.

### THEOREM 3.1

If `c_1,...,c_m` are linearly independent over `Q`, then

```text
dim E_R(W)>=m+1.                                (3.1)
```

In particular, when `dim W=m-1`, passing from `W` to its radial
differential envelope raises dimension by at least two.

### Proof

Let `z_i(s)=c_i e^s`. The functions `z_i` are `Q`-linearly independent
modulo constants: a rational combination is constant only if its
coefficient of `e^s` is zero, and rational independence of the `c_i`
then makes every coefficient zero. Their derivative matrix has rank one.
Ax's differential Schanuel theorem therefore gives

```text
trdeg_C C(z_1,...,z_m,exp(z_1),...,exp(z_m))
 >=m+1.                                        (3.2)
```

Hence the complex Zariski closure of (2.3) has dimension at least `m+1`.
Section 2 shows that this closure lies in `E_R(W)`, proving (3.1). QED.

### PROPOSITION 3.2 -- THE IDENTITY IS IN THE ENVELOPE

```text
o=(0,1) belongs to E_R(W).                      (3.3)
```

### Proof

Write `u=e^s` in (2.3). The punctured radial orbit is

```text
u |-> (uc,exp(uc)),       u in C^*.
```

It has the ordinary complex limit `o` as `u->0`. Every Zariski-closed set
containing the punctured orbit contains this limit. Since `E_R(W)` contains
the orbit, it contains `o`. QED.

Thus infinite-order pointed separation is impossible. The usable problem
is intrinsically finite-order; one cannot obtain it merely by passing to
the differential core.

## 4. Consequence for a successful pointed obstruction theorem

There is no `R`-invariant algebraic variety of dimension at most `m`
containing the counterexample point. However, Proposition 3.2 shows that
the natural invariant envelope of dimension at least `m+1` also contains
the anchor. The correct finite statement must distinguish these outcomes.

### TARGET 4.1 -- POINTED FINITE DIFFERENTIAL ENVELOPE

For the parameter region

```text
T=L N^beta,   L=N^ell,
0<beta<1,     ell>1+beta/m,                     (4.1)
```

prove the trichotomy:

1. the radial multicenter kernel contains `P` with `P(o)=1`; or
2. failure of this affine condition produces an algebraic `R`-invariant
   variety `Y` containing `p` with `dim Y<=m`; or
3. the obstruction converges to the natural envelope of dimension at
   least `m+1`, but its first finite boundary class supplies an algebraic
   anchor coefficient with height `o(NT log(T/L))`.

The second outcome is impossible by Theorem 3.1. Together with the height
ledger of note 182, either outcome 1 or the arithmetic coefficient in
outcome 3 would give the required product-formula contradiction. Outcome 3
is the finite-envelope form of `RADIAL-COEFFICIENT DESCENT`, not something
provided by Ax--Schanuel alone.

## 5. Why the target is not formal

Proposition 1.1 only gives an unrestricted-degree separator when the
identity is outside the supports. Effective separation of a curvilinear
thickening can require degree proportional to `T`, while (4.1) has `T>L`.
Therefore ordinary Castelnuovo--Mumford regularity of `I_R(T)` cannot simply
be cited.

The needed strengthening must use all of the following special structure:

1. the source has `L^(2m)` rectangular additive--Laurent coefficients;
2. the selected targets have only the defect-one mixed Hilbert growth of
   note 182;
3. the radial Wronskian divisor is explicitly saturated by note 176;
4. persistent pointed failure must either produce a forbidden support of
   dimension at most `m`, or retain arithmetic control of the first
   boundary class before the natural `m+1`-dimensional envelope reaches
   the identity.

This identifies the appropriate role of foliation/conormal geometry. A
spectral or modular realization is useful only if it proves this finite
pointed-to-invariant passage; it is not needed for the already strict
dimension and analytic estimates.
