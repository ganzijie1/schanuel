# CommonRoy q=2 descended lowering: multilevel-gain no-go

Date: 2026-11-27

## 1. Result

The descended lowering `S` in the assembled finite CommonRoy record has an
exact one-step two-adic content, but it cannot be iterated as a theta-style
multiplicity amplifier.

```text
rank(S)                                             2
Smith nonzero factors                              (2,4)
one-step v_2 content on saturated image             3
S^2                                                  0
nonzero lowering-chain length                       1
rank(T), rank(T^2), T^3                         4,1,0
Smith(T), Smith(T^2)                    (1,2,2,4),(4)
CURRENT S SUPPLIES MULTILEVEL L4                     FALSE
CURRENT FINITE RECORD SUPPLIES UNBOUNDED L4           FALSE
GATE I / SCHANUEL                                    OPEN
```

This separates two notions that had remained adjacent in the finite record.
The factors `2` and `4` are genuine integral divisibility in one rank-two
image.  They are not a gain of three on a full-rank determinant and do not
produce a sequence whose gain grows with the number of levels.

The failure is not created only by passage to the quotient.  On the source
lattice, the actual lowering `T` satisfies

```text
rank(T)=4,       Smith(T)=(1,2,2,4),
rank(T^2)=1,     Smith(T^2)=(4),
T^3=0.
```

Thus the source has two nonzero lowering stages rather than one, but still no
chain whose length grows with the proof scale.  The unit Smith factor of `T`
also shows that the first source step is not uniformly divisible by two.

## 2. Exact matrix

In the deterministic HNF coefficient basis used by
`FiniteCommonRoyHypsAltLite`, the only nonzero columns are

```text
S e_7 = -2 e_3 - 2 e_9,
S e_8 = -4 e_4.
```

Every vector on the right is killed by `S`.  Therefore

```text
im(S) subset ker(S),
rank im(S)=2,
rank ker(S)=8,
S^2=0.
```

The gcd of all entries is `2`, and the nonzero Smith factors are `(2,4)`.
Thus `S(L)` has index `8` in its saturation inside the two-dimensional image
space.  This is the precise meaning of the one-step valuation `v_2(8)=3`.

## 3. Why this does not close L4

A multilevel multiplicity provider needs nonzero stages

```text
w_0 -> w_1 -> ... -> w_m
```

with `m` unbounded in the proof scale and with gain accumulated on the same
returned object.  Repeating the present lowering gives

```text
w -> S w -> S^2 w=0.
```

It therefore violates stagewise nonvanishing at level two.  Restricting to
`im(S)` does not help, because `S` is already zero there.  Passing to the
rank-two saturated image records the one-time index `8`, but leaves no next
map and no growing gain.

Working before quotienting only changes the bounded nilpotence length from
two to three: `w,Tw,T^2w` may be nonzero, but `T^3w=0`.  Hence neither the
source nor the descended operator supplies the unbounded level parameter
required by a multilevel amplifier.

Nor can a polynomial in the same operator manufacture such a chain.  Since
`S^2=0`, every polynomial reduces to

```text
f(S)=a I+b S.
```

If `a=0`, the operator is square-zero and rank at most two.  If `a!=0`, then
`det(a I+b S)=a^10`; any apparent full-rank divisibility is the externally
inserted scalar `a`, not a gain supplied by the lowering.  For `a=1` the
operator is unimodular over `Q` with determinant one and contributes no
determinant valuation.

## 4. Consequence for the next construction

The finite exchange identity `S R=R T` remains valid and useful, but its role
is compatibility, not amplification.  A genuine `L4` supplier must introduce
at least one of the following additional structures:

1. a sequence of distinct labelled lattices and maps whose composite remains
   nonzero for unbounded length;
2. a graded operator whose successive images move to new grades instead of
   returning to `ker(S)`;
3. an exact Hecke/intertwining polynomial which returns each level to the same
   endpoint while paying its scalar and denominator once.

In particular, a Spencer-style repair must use multiplier/grade windows whose
length grows with the proof scale; repeating the present fixed three-grade
packet cannot suffice.

Every option must preserve the Kummer/logarithm labels and the CommonRoy
consumer.  The present `S`, its Smith factors, and the finite Walsh completion
alone do not supply positive multiplicity after all costs.

## 5. Reproduction

```powershell
python computations/check_commonroy_q2_descended_lowering_multilevel_nogo.py
```

The checker reconstructs the literal finite record, verifies the displayed
matrix, Smith data, saturation index, nilpotence and polynomial determinant
identity.  It does not test or rule out a new multi-object chain.
