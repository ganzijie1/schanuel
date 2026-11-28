# Reflection odd block for the polarized endpoint family

Date: 2026-11-28

```text
REFLECTION_INVARIANT_GRAM:                            EXACT
POLARIZED_FAMILY_LIVES_IN_ODD_BLOCK:                 EXACT
OPTIMAL_INTEGER_REFLECTION_BASIS_2_COST:             0_IF_S_ODD__FLOOR_M2_IF_S_EVEN
ODD_BLOCK_SCHUR_CRAMER_FORMULAS:                     EXACT
UNIT_CORNER_TWO_BLOCK_DECOMPOSITION:                 EXACT
POSITIVE_LDL_SCHUR_RECURRENCE:                       EXACT
SCALAR_POSITIVE_CONTINUED_FRACTION:                  NOT_OBTAINED
ODD_BLOCK_ASYMPTOTICS_OR_MODULAR_LOWER_BOUND:        OPEN
```

This note concerns the jet matrix

```text
A_s(h;(j,r))=(h)_r j^(h-r),
0<=h<m=floor(s^2/2),  0<=j,r<s,
G_s=A_s A_s^t.                                      (0.1)
```

It gives formulas valid for every `s`.  Small exact computations only check
the implementation; no LLL or fitted recurrence is used.

## 1. Reflection and an integer parity basis

Let

```text
(Rf)(x)=f(s-1-x).
```

The discrete Sobolev form represented by `G_s` is

```text
<f,g>_s=sum_(j=0)^(s-1) sum_(r=0)^(s-1) f^(r)(j)g^(r)(j).
                                                               (1.1)
```

Changing `j` to `s-1-j` proves `<Rf,Rg>_s=<f,g>_s`.  Hence the
reflection-even and reflection-odd polynomial spaces are orthogonal.

The naive centered basis `(2x-(s-1))^ell` is integral but has determinant
`2^(m(m-1)/2)`.  The following degree-ordered basis has the exact smaller
cost.

### Odd `s`

The center `a=(s-1)/2` is integral.  Use

```text
phi_ell(x)=(x-a)^ell.                               (1.2)
```

Its coefficient matrix `Q_s` is unitriangular, so `|det Q_s|=1`.

### Even `s`

Put

```text
a=(s-2)/2,
U(x)=(x-a)(a+1-x),       V(x)=2x-(s-1).
```

Then `R(U)=U`, `R(V)=-V`.  Use

```text
phi_(2k)=U^k,              phi_(2k+1)=V U^k.         (1.3)
```

The leading coefficients in degrees `2k,2k+1` are respectively `+/-1`
and `+/-2`.  Consequently

```text
|det Q_s|=2^d_o,     d_o=floor(m/2).                 (1.4)
```

This exponent is optimal for an integral eigenbasis: modulo two, an odd
eigenpolynomial for `y -> 1-y` is divisible by `2y-1` in its top odd-degree
coefficient, so each of the `d_o` odd directions contributes a factor two.

Writing the basis even columns first and odd columns second gives

```text
Q_s^t G_s Q_s = diag(B_s^+,B_s^-),                  (1.5)

det(B_s^+)det(B_s^-)
  = 2^(2 d_o epsilon_s) det(G_s),                   (1.6)
```

where `epsilon_s=0` for odd `s` and `1` for even `s`.  Thus the entire
integral gluing cost is a known two-primary factor.  Away from `2`, (1.5)
is an integral unimodular decomposition.

## 2. A closed dense odd block

For the simple centered basis `q_l=(2x-(s-1))^l`, put

```text
M_d(s)=sum_(j=0)^(s-1)(2j-(s-1))^d.
```

Then

```text
<q_a,q_b>_s
 =sum_(r=0)^min(a,b,s-1)
    4^r (a)_r (b)_r M_(a+b-2r)(s).                 (2.1)
```

The moment generating function and recurrence are

```text
sum_(d>=0) M_d(s)t^d/d! = sinh(st)/sinh(t),          (2.2)

M_(2l)(s)=1/(2l+1) [s^(2l+1)
 -sum_(a=1)^l binom(2l+1,2a+1)M_(2l-2a)(s)],        (2.3)
M_(2l+1)(s)=0.
```

Equations (2.1)-(2.3) are an all-`s` entry recurrence for both parity
blocks.  They also show why reflection block diagonalization does not by
itself produce a classical continuant: every odd-block entry is positive,
so the natural odd block is dense rather than tridiagonal.

## 3. Polarized family uses only the odd block

Let `r=s-1`, and define

```text
L_s f=f^(r)(s-1)+(-1)^s f^(r)(0).
```

Since `L_s(Rf)=-L_s(f)`, its coordinate vector `w=Q_s^t u_s` has zero even
part.  Let `w_s^-` be its odd part.  For endpoint evaluation at `x=s`, put

```text
beta_s^-=odd part of Q_s^t(1,s,...,s^(m-1))^t.
```

In the centered basis, the closed functional entries are

```text
L_s q_l = 0                                           (l even),
L_s q_l = 2^s (l)_(s-1)(s-1)^(l-s+1)                (l odd,l>=s-1).
                                                               (3.1)
```

Thus every norm and phase calculation for the polarized family has dimension
`d_o`, not `m`.

## 4. Odd-block Schur and Cramer determinants

Set

```text
B=B_s^-,       Delta_s=det B,

Theta_s=det [ B       w_s^- ],
            [ (w_s^-)^t   2 ],

Psi_s=det [ B          beta_s^- ],
          [ -(w_s^-)^t       0 ].                   (4.1)
```

Then, exactly,

```text
||P_s z_s^pm||_2^2
 =2-(w_s^-)^t B^-1 w_s^- =Theta_s/Delta_s,          (4.2)

phase_s=(w_s^-)^t B^-1 beta_s^- =Psi_s/Delta_s.     (4.3)
```

If

```text
p_s^-=min(Psi_s mod Delta_s,
          Delta_s-(Psi_s mod Delta_s)),              (4.4)
```

then the phase-to-norm ratio becomes the odd-block-only formula

```text
dist(phase_s,Z)/||P_s z_s^pm||_2
       =p_s^-/sqrt(Delta_s Theta_s).                 (4.5)
```

The even determinant and all basis-index powers of two cancel from (4.2)-
(4.5).  For local Smith conclusions they cannot simply be discarded:
equation (1.6) records the exact two-adic gluing cost.

## 5. Positive LDL recurrence, and its limitation

Let

```text
B=L diag(d_0,...,d_(d_o-1)) L^t
```

be unit-lower-triangular LDL decomposition.  Recursively,

```text
d_i=B_(i,i)-sum_(k<i)L_(i,k)^2 d_k >0,

L_(j,i)=[B_(j,i)-sum_(k<i)L_(j,k)L_(i,k)d_k]/d_i,

eta_i=w_i-sum_(k<i)L_(i,k)eta_k,

S_i=S_(i-1)-eta_i^2/d_i,
S_(-1)=2.                                           (5.1)
```

Every `S_i` is positive, and

```text
d_i=Delta_(i+1)/Delta_i,
S_(d_o-1)=Theta_s/Delta_s.                          (5.2)
```

This is an exact positive Schur/Cholesky recurrence and expresses the norm
ratio through consecutive leading determinants.  It is not yet a scalar
positive continued fraction: because `B` is dense, elimination carries the
whole previous row rather than a fixed-width three-term state.  Calling
(5.1) a Jacobi continued fraction would therefore be unjustified.

The phase numerator `Psi_s` is a signed mixed Cramer determinant, so
positivity of the norm recurrence alone does not control its least residue.

## 6. Unit corner decomposition

Let

```text
z^- = e_R+(-1)^s e_L,       z^+=e_R-(-1)^s e_L.
```

These are respectively reflection odd and even, and

```text
e_R=(z^++z^-)/2.                                    (6.1)
```

If `w^+`, `w^-` are their block functional vectors, then

```text
u_R^tG^-1 b
 =1/2[(w^+)^t(B^+)^-1 beta^+
      +(w^-)^t(B^-)^-1 beta^-],                     (6.2)

||P_s e_R||^2
 =1-1/4[(w^+)^t(B^+)^-1w^+
        +(w^-)^t(B^-)^-1w^-].                       (6.3)
```

Thus the unit corner does not live in the odd block alone; it is the
half-sum of the even and odd Schur problems.  The parity-polarized family is
the one for which the reduction to a single odd determinant is exact.

## 7. Reproduction and remaining target

Run

```powershell
python computations/check_t4_h3_reflection_odd_block.py
```

The checker verifies the integer basis determinant, exact block
orthogonality, determinant factorization, odd-only Schur/Cramer identities,
the unit-corner two-block decomposition, and positive LDL recurrence for
`3<=s<=7`, one `s` at a time.

What remains open is an all-`s` estimate for the least residue in (4.4), or
a fixed-width recurrence beyond the dense LDL system.  Reflection alone has
reduced the dimension and isolated the exact two-adic cost; it has not
proved modular non-cancellation or the anchored height inequality.
