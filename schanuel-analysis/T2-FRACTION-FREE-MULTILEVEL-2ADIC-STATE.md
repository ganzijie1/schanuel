# T2 fraction-free multilevel 2-adic state

Date: 2026-11-27

## 1. Outcome

The central transversality problem has an exact fraction-free propagation,
but the propagated object must retain the ambient `10 x 4` frame (or an
equivalent full observation state).  The six central minors do not form a
closed recurrence under either `B -> B+2` or `B -> B+4`.

At `B=5` the consecutive pulled-covector ranks are

```text
2,4,6,8,10,10.
```

Thus five `2 x 4` packets are the first complete linear observation state at
that step.  This is a minimality theorem at the first step, not a proof that
the five-packet Casoratian is invertible for every `B`.

The resulting exact next target is a multilevel 2-adic observability lemma.
It has not been proved here.  Central transversality and Schanuel remain open.

## 2. Primitive integral split

For a nonzero rational matrix `Q`, let

```text
D(Q) = lcm of its entry denominators,
G(Q) = gcd of the entries of D(Q) Q,
Q#   = D(Q) Q / G(Q),
s(Q) = G(Q) / D(Q).
```

Then `Q=s(Q)Q#`, where `Q#` is a primitive integral matrix.  Apply this to

```text
V_B = v_B X_B,       K_B = k_B Y_B,
A_B = a_B N_B,
```

where `V_B` is the cap-generated predefect frame, `K_B` is the defect
constraint matrix, and `A_B` is the established ambient connection.  Since
`V_(B+2)=A_B V_B`, put

```text
g_B = gcd(entries(N_B X_B)).
```

The exact fraction-free update is

```text
X_(B+2) = N_B X_B / g_B,
v_(B+2) = v_B a_B g_B.                              (2.1)
```

Every division in (2.1) is an asserted exact integer division.  It extracts
all common powers of two before the next step and does not assume that any
central minor is nonzero.

Let

```text
H_(B,ij) = det((Y_B X_B)[:,{i,j}]).
```

Then the raw homogeneous minor satisfies the identity

```text
h_(B,ij) = (k_B v_B)^2 H_(B,ij),
nu_2(h_(B,ij)) = 2 nu_2(k_B v_B) + nu_2(H_(B,ij)).  (2.2)
```

Without renormalizing the next state,

```text
h_(B+2,ij) = (k_(B+2) a_B v_B)^2
  det((Y_(B+2) N_B X_B)[:,{i,j}]).                  (2.3)
```

Equations (2.1)--(2.3) are the required numerator/denominator recursion.  They
also show why the old six numbers are insufficient: the next covectors act
on the hidden part of `X_B`.

## 3. Strict scalar-packet no-go

At `B=5`, write

```text
K=K_5,   L=K_7 A_5.
```

Exact arithmetic gives

```text
rank(K)=2,  rank(L)=2,  rank([K;L])=4.
```

There is an explicit integer vector

```text
z=(4797,-2056,155,0,0,0,0,0,0,0)^T
```

with `Kz=0` and `Lz != 0`.  If `W=V_5+z e_1^T`, then

```text
K W = K V_5,
L W != L V_5.
```

Therefore the complete old `2 x 4` packet, and hence all six of its minors,
can stay fixed while the next packet changes.  No universal `B -> B+2`
recurrence can use only those data.  Replacing `L` by
`K_9 A_7 A_5` gives the same rank-four obstruction for `B -> B+4`.

## 4. Five-packet linear closure frontier

Put `P_0=I` and

```text
P_t=A_(B+2t-2)...A_B,
R_t=K_(B+2t) P_t.
```

At `B=5`, the vertical stacks of `R_0,...,R_m` have ranks

```text
2,4,6,8,10,10  for m=0,...,5.
```

Hence

```text
O_5=[R_0;R_1;R_2;R_3;R_4]
```

is invertible, and the five-packet state `Z_5=O_5V_5` has an exact companion
update to `B=7`.  Each shorter consecutive-packet state has a hidden fibre
that changes the next packet.  Five packets are therefore necessary and
sufficient among consecutive linear pulled-covector states at this step.

Uniform use of this companion state still requires
`det(O_B) != 0` for every `B`.  That Casoratian theorem remains open.  The
ambient update (2.1), by contrast, is legal without this extra assumption.

## 5. Multilevel theta interpretation

Let `S_B=span_Q(V_B) intersect Z^10` and let
`C_B=rowspan_Q(K_B) intersect Z^10` be saturated lattices.  Choose integral
bases and form the integral pairing packet

```text
P_B = C_B^T S_B in Mat_(2 x 4)(Z).
```

The rank of `P_B mod 2` is basis-independent.  Rank two is an immediate
2-adic unit certificate.  If it drops, define

```text
mu_B=min_(i<j) nu_2(det(P_B[:,{i,j}])).             (5.1)
```

Dividing all six determinants by `2^mu_B` and reducing modulo two is the
precise multilevel lift.  A finite `mu_B` is equivalent to rational central
rank two, so a proof must derive the first odd layer without assuming it.

Exact finite computation on `5<=B<=80` found `0<=mu_B<=6`; in particular,
fixed depth zero is false.  Every tested `B=5 mod 8` through `B=125` had
`mu_B=0`.  This is a candidate infinite subsequence, not a theorem.

There is also an exact local color gauge.  If `R(c,m)` is the regular ambient
step and

```text
D(c)=diag(c^0,c^1,c^2,c^3,c^-1,c^0,c^1,c^2,c^3,c^2),
```

then

```text
R(c,m)=D(c)^(-1) R(1,m) D(c).                       (5.2)
```

Indeed each selected block has the entrywise factorization

```text
A(c,m)=E(c) A(1,m) D(c),
E(c)_(d,q)=c^(d-q),
```

and (5.2) follows by cancellation in the two-block solve.  The adjacent
change of gauge involves the 2-adic size of the colors.  Since these sizes
are not bounded, a useful finite-state model must retain valuation, scaling,
or carry data in addition to a residue class.

This is not merely a warning.  Canonical saturated bases give the following
exact nonclosure certificates under `B -> B+4`:

```text
(S_13,C_13) mod 2 = (S_37,C_37) mod 2,
P_13 mod 2 = P_37 mod 2,
P_17 mod 2 != P_41 mod 2.
```

Thus even the pair of canonical orbit and constraint subspaces modulo two is
not a deterministic state.  At the next fixed modulus,

```text
P_17 mod 4 = P_129 mod 4,
P_21 mod 4 != P_133 mod 4.
```

So the pairing packet modulo four alone is not closed either.  Enlarging a
naked fixed-modulus table cannot repair the missing lattice-index data.

There is nevertheless a useful finite frontier.  On `B=5,9,...,201`, the
two Smith exponents of `P_B` were always `(0,0)` or `(0,1)`.  Hence modulo
four certifies rational rank two at every point in this finite window,
including the modulo-two failures at `B=73,89,97`.  This is finite evidence,
not a uniform bound on `mu_B`.

## 6. Smallest new lemmas

The full all-parameter target is:

```text
FivePacketTwoAdicObservability:
  along the distinguished primitive integral orbit (2.1), the first
  2 x 4 packet has a finite derived level mu_B and an odd normalized
  2 x 2 minor for every integer B>=5.
```

A strictly weaker useful target is:

```text
ResidueFiveUnit:
  for every n>=0, rank(P_(8n+5) mod 2)=2.
```

Either statement must be proved from the fraction-free state or an equivalent
closed 2-adic automaton.  The finite observations do not prove either one.

A narrower induction target suggested by the observed orbit states is:

```text
TwoLift64:
  for B=64n+13, S_B contains s,t with
  s=e_2 mod 2 and t=e_3+e_8 mod 2.
```

For this residue class the saturated constraint lattice has the observed
modulo-two basis

```text
e_0+e_2+e_9,  e_1+e_3+e_9.
```

The displayed vectors would therefore give the identity pairing modulo two
and prove an infinite subsequence.  `TwoLift64` was checked exactly only at
`B=13,77,141,205,269`; no 64-step induction has been proved.

## 7. Exact status

```text
AMBIENT_FRACTION_FREE_RECURSION: PROVED
SIX_MINOR_B_PLUS_2_CLOSURE: REFUTED
SIX_MINOR_B_PLUS_4_CLOSURE: REFUTED
B5_MINIMAL_CONSECUTIVE_PACKET_COUNT: 5
FIXED_LEVEL_ZERO_CERTIFICATE: REFUTED
NAIVE_S_C_MOD2_B_PLUS_4_STATE: REFUTED
PAIRING_PACKET_MOD4_B_PLUS_4_STATE: REFUTED
FINITE_DEPTH_WINDOW_B5_TO_B80: MAXIMUM 6
RESIDUE_5_MOD_8_WINDOW_B5_TO_B125: LEVEL ZERO
TWO_LIFT_64: NOT_PROVED
RESIDUE_FIVE_UNIT_ALLB: NOT_PROVED
TWO_ADIC_CENTRAL_UNIT_ALLB: NOT_PROVED
ALLB_CENTRAL_TRANSVERSALITY: OPEN
SCHANUEL_PROVED: FALSE
```

Reproduce the compact exact audit with

```text
python computations/check_t2_fraction_free_multilevel_2adic_state.py
```

Use `--deep` for the larger finite residue-class and depth scan.
