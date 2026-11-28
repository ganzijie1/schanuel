# T2 central five-packet observability state

Date: 2026-11-26

## 1. Result

At the exact first parameter step `B=5 -> 7`, the smallest consecutive
future-packet state that universally separates the hidden fibre has five
`2 x 4` packets.  Its scalar covector stack is a nonsingular `10 x 10`
observability matrix, so its state is a `10 x 4` matrix and has a closed
exact companion transfer.

This is a first-step theorem, not an all-parameter closure theorem.  It does
not prove central nonvanishing on the infinite distinguished orbit.

Current status: `FIRST-STEP CLOSED; ALL-B CENTRAL NONVANISHING: OPEN`.

## 2. Construction

Put `C_b=mathcal A_b` for the established ambient connection and

```text
P_(B,j)=K_(B+2j) C_(B+2j-2) ... C_B,   P_(B,0)=K_B.
```

For a legal ambient four-frame `U`, define the horizon-`h` observation

```text
O_B^(h) U = [P_(B,0)U; ...; P_(B,h-1)U].
```

Exact rational row reduction at `B=5` gives

```text
rank O_5^(h)=2h       for h=1,2,3,4,5,
rank O_5^(6)=10.
```

Thus `O_5=O_5^(5)` is invertible.  For every shorter prefix, restriction of
the next packet to its kernel has row rank two.  Columnwise, that is eight
independent hidden outputs.  Consequently five packets are minimal among
consecutive-packet linear states at this step.

## 3. Closed first-step transfer

Define

```text
X_B(U)=O_B^(5) U,
T_5=O_7^(5) C_5 O_5^(-1).
```

Then exactly

```text
X_7(C_5U)=T_5 X_5(U).
```

The first eight rows of `T_5` are `[0_(8x2) I_8]`: the first four packets
shift.  The final two rows are the unique coefficients expressing the sixth
pulled-back packet through the ten rows of `O_5`.  Since all three factors in
the definition of `T_5` are invertible, `T_5` has rank ten.

## 4. Actual orbit and consumer

For the distinguished cap-generated frame `U_5`, let `X_5=O_5U_5`.  Exact
arithmetic proves

```text
rank X_5=4,
rank X_5[2j:2j+2,:]=2  for j=0,...,4,
T_5 X_5=O_7 U_7.
```

Its first (central) packet is exactly

```text
[ -28053101940004306139784432173867/518809009421747630940354000
  -273228090345600720281413720187/518809009421747630940354000
  -52860350167641212387744114447/43234084118478969245029500
  -1335999935908257140578/96793685196082875 ]

[ -143815924132210732930634669245673/295432908142939623174368250
  -1402445487514353822556217846753/295432908142939623174368250
  -542664689411440887615728408176/49238818023823270529061375
  -54849267928558899685166/440949010337710875 ].
```

The original central nonvanishing consumer is still the first packet:

```text
G_5=det(X_5[0:2,:] X_5[0:2,:]^T)>0.
```

The other eight rows are fixed without ambiguity by `X_5=O_5U_5`; the
checker computes all forty rational entries and prints two modular checksums
of their primitive row representatives.  No floating approximation enters.

## 5. Evidence boundary

Proved exactly only at `B=5 -> 7`:

```text
prefix ranks 2,4,6,8,10;
minimality against every shorter consecutive-packet state;
the 10 x 4 actual initial state and its rank;
the closed 10 x 10 companion transfer;
positivity of the initial central Gram.
```

Not proved:

```text
det O_B^(5) != 0 for every B;
a uniform rational formula or sign/cone theorem for T_B;
preservation of nonzero central Gram by the enlarged transfer;
central nonvanishing for every B.
```

The next correct interface is therefore a uniform observability determinant
theorem plus an invariant region for the first two rows of the actual
five-packet orbit.  The prior two-packet proposal is insufficient.

## 6. Reproduction

Run

```text
python computations/check_t2_central_five_packet_observability.py
```
