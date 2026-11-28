# T2 actual central fixed minor: sign counteraudit and unoriented replacement

Date: 2026-11-26

## 1. Outcome

The proposed all-order certificate

```text
m_B=det((K_B U_B)[:,{0,1}])<0 for every B>=5
```

is false.  Exact rational computation gives

```text
m_56<0,  m_57>0,
m_56<0,  m_58>0 on the two parity continuations,
```

more explicitly: the odd branch changes sign between `B=55` and `B=57`, and
the even branch changes sign between `B=56` and `B=58`.  This is a
counterexample to the global sign target,
not interpolation or numerical evidence.

The earlier positive-quadrant normalization also fails earlier.  At `B=37`
the normalized entries called `A_B,C_B` are negative, while `B_B,D_B` are
positive.  Thus positivity (2.3), and hence the proposed interval package
(3.4), cannot be an all-order invariant.

This does **not** refute actual central nonvanishing.  At every counterexample
above, `rank(K_B U_B)=2`; indeed all six `2 x 2` minors are nonzero.  What
fails is the oriented fixed-sign certificate.

## 2. Exact construction used at high order

Let `V_B` be the exact pre-defect frame obtained from the fixed top-cap
template followed by the certified regular local solves.  Its first four
rows are invertible on every checked parameter.  Therefore

```text
U_B=V_B (V_B[0:4,:])^(-1)
```

is exactly the canonical graph frame `[I_4;X_B]`.  This construction is
algebraically identical to the original step-by-step RREF construction:
right multiplication by an invertible matrix does not change the propagated
plane, and the final graph normalization is unique.  The checker also
compares the two constructions exactly on `5<=B<=8` before using the faster
one at high order.

No floating-point arithmetic is used.  The reported signs are signs of exact
rational numbers.

## 3. Failure of the Riccati cone

Recall, for `B>=6`,

```text
A_B=s_B a_B, B_B=-s_B b_B,
C_B=s_B c_B, D_B=-s_B d_B,  s_B=(-1)^(B+1).
```

The exact sign packets include

```text
B=35,36: (+,+,+,+),
B=37:    (-,+,-,+),
B=38:    (+,+,+,+),
B=39,...,56: (-,+,-,+) on the checked range.
```

Consequently the positive quadrant used to define the candidate ratio order
is not invariant even on one parity.  At `B=37`, both positivity and the
claimed ratio ordering fail, while `m_37<0` remains true.  Enlarging only the
numeric margins in (3.4) cannot repair this: the chart has left the assumed
orthant.

## 4. Failure of the fixed-sign induction

Exact signs of the six Pluecker coordinates of the pulled-back row plane are

```text
B=55,56: (-,-,-,+,-,-),
B=57,58: (+,+,+,-,+,+).
```

In particular the first fixed minor changes sign without vanishing at either
integer endpoint.  The reversed packet persists at the held-out exact values
`B=59,60,61`.  At the further held-out value `B=62`, the minor `p_02`
changes sign while all six minors remain nonzero.  Thus even after forgetting
overall orientation, one fixed Pluecker orthant does not persist across the
checked range.

The residual identity

```text
Pi_B=(det J_B)^2 m_B m_(B+2)
```

therefore implies

```text
Pi_55<0, Pi_56<0.
```

Thus `Pi_B>0 for every B>=5` is false as well.  That residual was equivalent
to propagation of one fixed oriented sign, not to rank two itself.

## 5. Correct unoriented replacement

Put `P_B=K_B U_B` and let `p_ij(B)` be its six `2 x 2` minors.  Cauchy--Binet
gives the exact identity

```text
G_B := det(P_B P_B^T) = sum_(0<=i<j<4) p_ij(B)^2.       (5.1)
```

Hence

```text
rank(K_B U_B)=2  <=>  G_B>0.                            (5.2)
```

This is invariant under row orientation and graph-basis changes (up to an
explicit positive square factor).  It survives the sign reversal at
`B=57,58` and is the correct scalar consumer for central nonvanishing.

Equation (5.1) is not by itself a proof of positivity: an all-order argument
must still exclude simultaneous vanishing of all six minors.  It does,
however, remove the false requirements that one chosen minor be negative or
that a positive Riccati orthant be invariant.

## 6. Exact next target

The previous `FixedMinorRiccatiInterval` target must be retired.  The smallest
valid alternatives are:

```text
UnorientedCentralGram:
  prove G_B>0 for every integer B>=5;

or

ProjectiveMinorCover:
  give finitely many rational charts whose certified parameter domains cover
  every B>=5, and prove one displayed minor nonzero in each chart.
```

A parity transfer may still be useful, but its invariant cone must live in
unoriented Pluecker space (or in quadratic products), and must allow the
observed chart/orthant transitions at `B=37` and `B=57`.

## 7. Evidence boundary

```text
Proved exactly:
  the all-B negative fixed-minor claim is false;
  the positive-normalization/interval package is false;
  Pi_B>0 for all B is false;
  Cauchy--Binet identities (5.1)-(5.2).

Checked exactly but only finitely:
  rank two and six nonzero minors at B=35,...,40 and B=55,...,62;
  persistence of the post-change sign packet at held-out B=59,60,61 and a
  further nonvanishing chart transition at held-out B=62.

Open:
  rank(K_B U_B)=2 for every B>=5;
  G_B>0 for every B>=5;
  a finite projective chart cover or an unoriented parity cone.
```

Current status: `FIXED-SIGN CERTIFICATE: REFUTED; CENTRAL NONVANISHING: OPEN`.

## 8. Reproduction

Run

```text
python computations/check_t2_actual_central_fixed_minor_sign_counteraudit.py
```

The default checker uses only small exact matrices and bounded rational
samples.  It records held-out points separately and never promotes the finite
rank checks to an all-order theorem.
