# T2 TwoLift64 weighted Z_2 frontier

Date: 2026-11-27

## 1. Outcome

The proposed subsequence theorem at `B=64n+13` has not been proved or
refuted.  It has, however, been reduced from a saturated-lattice statement
to two explicit congruences for the top-normalized orbit graph modulo 32.

The local half of the argument is now proved for every `n>=0`: the saturated
defect covector lattice modulo two is constant and has basis

```text
c_1=e_0+e_2+e_9,
c_2=e_1+e_3+e_9.                                   (1.1)
```

The remaining global statement is named `GraphCarry64` below.  Finite exact
instances support it, but no 64-step induction is claimed.

## 2. Symbolic local constraint theorem

Write

```text
B=2j-1,  j=32n+7.
```

At an odd defect, let

```text
L_j=[A(j,2j-2),A(j,2j-1)],  R_j=A(j,2j).
```

The canonical constraint matrix consists of rows 18 and 19 of
`-L_j^(-1)R_j`.  Solving only the two transpose systems gives a symbolic
`2 x 10` rational matrix `K(j)`.  Every denominator is odd at `j=32n+7`,
and every entry is divisible by four in `Z_2`.  After division by four,
exact polynomial reduction modulo two gives

```text
(K(j)/4) mod 2 =
  [0 1 0 1 0 0 0 0 0 1]
  [1 1 1 1 0 0 0 0 0 0].                          (2.1)
```

The two rows in (2.1) are independent.  Hence they form a primitive
`Z_2` basis of the saturated rational row lattice.  Replacing the second row
by the sum of both rows gives exactly (1.1).  This is a symbolic congruence
for all integers `n`; it is not interpolation from samples.

## 3. GraphCarry64 reduction

Let `U_B` be the cap-generated predefect frame and assume its first four rows
are used as the legal rational chart.  Put

```text
Gamma_B=U_B (U_B[0:4,:])^(-1)=[I_4;G_B].
```

For `n>=2`, define the fixed top-coordinate vectors

```text
x_s=(2,14,1,0)^T,   x_t=e_3.
```

The exact remaining target is:

```text
GraphCarry64:
  for B=64n+13 and n>=2,
  H_B=16G_B is integral over Z_2 and
  H_B x_s = 0 mod 32,
  H_B x_t = 16 e_4 mod 32.                          (3.1)
```

Here `e_4` is the fifth coordinate of the six-row lower block, hence ambient
coordinate `e_8`.  If (3.1) holds, then

```text
s=Gamma_B x_s = e_2 mod 2,
t=Gamma_B x_t = e_3+e_8 mod 2                      (3.2)
```

inside the localized saturated orbit lattice.  Localization at two and
clearing an odd denominator preserves these residues in
`span_Q(U_B) intersect Z^10`.  Pairing (3.2) with (1.1) gives `I_2 mod 2`.
Therefore `GraphCarry64`, together with the two explicit base cases
`B=13,77`, proves central transversality on the entire subsequence.

Exact arithmetic verifies (3.1) at `B=141,205,269`.  The base cases use
different top lifts modulo 32:

```text
B=13: x_s=(2,14,5,0), x_t=(0,0,4,1),
B=77: x_s=(2, 6,1,0), x_t=(0,16,0,1).
```

These are finite certificates only.

## 4. Why a naked fixed-modulus state is insufficient

For the regular step there is an exact color gauge

```text
R(c,e)=D(c)^(-1)R(1,e)D(c),
D(c)=diag(c^0,c^1,c^2,c^3,c^-1,c^0,c^1,c^2,c^3,c^2).
```

The known determinant formula for `R(1,e)` contains the denominator factor

```text
q_-(e)=3e^2-9e+8.
```

Its derivative `6e-9` is odd.  Starting from the root `e=0 mod 8`, Hensel
lifting produces, for every `r`, an even integer `e_r=0 mod 8` with

```text
q_-(e_r)=0 mod 2^r.
```

On this branch `v_2(e_r)=3`, `v_2(e_r-2)=1`, and the other displayed
determinant factors have fixed valuation.  Consequently

```text
v_2(det R(1,e_r))=7-v_2(q_-(e_r)),                 (4.1)
```

which is unbounded below.  Thus a raw fixed-modulus transfer cannot be
closed without an unbounded valuation/carry counter.  This does not disprove
a finite control state augmented by that counter, nor does it disprove
`GraphCarry64` after projective normalization.

## 5. Required 64-step induction

The smallest remaining theorem is no longer a statement about arbitrary
HNF bases.  It is exactly (3.1).  A valid proof may take either form:

```text
1. a 64-step recurrence for H_B modulo 32 with explicit valuation carries;
2. a contraction lemma showing that the two combinations H_B x_s and
   H_B x_t enter the residue classes in (3.1) before the defect;
3. a weighted-kernel block factorization whose nilpotent shears telescope
   on these two vectors.
```

The third route is suggested by the existing constant kernel flag and
rank-two nilpotent leading shear.  None of the three has yet been completed.

## 6. Exact status

```text
CONSTRAINT64_SATURATED_MOD2_BASIS: PROVED
TWOLIFT64_TO_GRAPH_MOD32_REDUCTION: PROVED
LOCAL_RAW_TRANSFER_CARRY_UNBOUNDED: PROVED
GRAPHCARRY64: NOT_PROVED
TWOLIFT64: NOT_PROVED
SUBSEQUENCE_CENTRAL_TRANSVERSALITY: NOT_PROVED
ALLB_CENTRAL_TRANSVERSALITY: OPEN
SCHANUEL_PROVED: FALSE
```

Run

```text
python computations/check_t2_twolift64_weighted_z2_frontier.py
```

The checker performs the symbolic two-row reverse solve, proves the polynomial
modulo-two identities, verifies the abstract graph implication, and checks
the stated finite graph certificates.  Use `--deep` to include `B=205,269`.
