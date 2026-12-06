# The missing quadratic character does not survive a complete theta border

## Status

`EXACT FINITE CHECK` at `Q=5`, `p=41`, `K=48`, and vertical sheets `02`.
The artificial quadratic-character border retains the residual factor, but
the complete single-frequency Tate divided column restores a unit minor.
Packet-involution parity columns retain the factor only because they lie in
the old theta column span.

## 1. The artificial missing-character column

Round21 found that the `h=0` part of the left kernel has zero Fourier
coefficient at character `j=10`, namely `c -> (-1)^c`.  Define

\[
 F_{\rm alt}=(((-1)^c)_{0\leq c<20},0,0,0,0)^T.                 \tag{1.1}
\]

Then exactly

\[
 l^TF_{\rm alt}=0\pmod {41}.                                    \tag{1.2}
\]

For the `24 by 25` matrix `[B|F_alt]`, the valuations of all maximal minors,
indexed by the deleted column, are

```text
(1,1,1,1,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1).
```

Thus its maximal-minor Fitting ideal has valuation exactly one: the
artificial column preserves the residual.

## 2. The complete Tate frequency does not preserve it

The smallest frequency giving the missing character is `m=9`, because

\[
 9^6=-1\pmod {41}.
\]

Its `h=0` row dependence is `(-1)^c`.  But the Katz--Mahler first divided
moment of Note 487 is not zero:

\[
 q_{41}(9)=\frac{9^{120}-1}{41}=3\pmod {41}.                     \tag{2.1}
\]

The complete single-frequency model column is therefore

\[
 F_9=(((-1)^c)_{c<20},3,-3,3,-3)^T.                            \tag{2.2}
\]

Direct computation gives

\[
 l^TF_9=36\pmod {41}.                                           \tag{2.3}
\]

Its maximal-minor valuations are

```text
(0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1).
```

Hence the Fitting ideal is a unit.  The apparent quadratic protection in
the `h=0` truncation disappears as soon as the genuine first divided moment
is restored.

This is the natural column in the Tate/Katz moment normalization.  Comparing
it with the fixed-curve derivative Bockstein matrix uses an integral
Gauss--Manin/Hasse gauge; the checker does not construct that global gauge.
Thus (2.3) is a decisive failure of the simplest leading-frequency model,
not yet a theorem excluding every geometrically corrected Tate column.

## 3. The packet involution and parity columns

Translation by the horizontal two-torsion point exchanges the two vertical
packets.  In the short coordinate its involution is

\[
 \tau(X)=\frac{30X+29}{36X-30}.                                  \tag{3.1}
\]

The checker verifies exactly that

\[
 (36X-30)^{12}F_2(\tau(X))=0\pmod {F_0(X)},                      \tag{3.2}
\]

so this is the actual packet exchange, not a guessed sign operation.

Let `s_(j,k)` be the power sum of the roots of packet `j`.  The natural
antisymmetric functional has coefficient vector

\[
 v_k=s_{0,k}-s_{2,k},qquad 0\leq k<24,                           \tag{3.3}
\]

and its theta column is `F_-=Bv`.  Both the antisymmetric and symmetric
packet columns satisfy

\[
 l^TF_-=l^TF_+=0\pmod {41}.                                     \tag{3.4}
\]

For the antisymmetric column the exact maximal-minor valuations are

```text
(infinity,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1).
```

The zero minor corresponds to `v_0=0`; all other `v_k` are 41-adic units.
The Fitting valuation remains one.

This does not produce a useful extension.  Since `F_-=Bv`, it is already an
old-column combination.  The same argument applies to paired point
evaluations, trace differences, and columns obtained solely by applying the
existing derivative recurrence in the same division algebra.  Their
cross-symbol vanishes tautologically because they never leave the old theta
image.

## 4. Consequence

The three cases separate cleanly:

| column | `l^T F mod 41` | Fitting valuation | interpretation |
|---|---:|---:|---|
| artificial `F_alt` | 0 | 1 | truncated character, no geometric high page |
| packet anti-trace `Bv` | 0 | 1 | geometrically natural but internal/split |
| complete Tate frequency `F_9` | 36 | 0 | natural high page restores the pivot |

Therefore the missing quadratic character alone does not supply the desired
nonsplit coupling.  A viable geometric column must be external to the old
division-algebra image while also satisfying the non-generic congruence
`l^TF=0`; neither packet parity nor the simplest Tate frequency does both.

## 5. Reproduction

Run:

```powershell
python ax-schanuel-route\check-q5-p41-alternating-theta-border.py
```

The checker constructs all division packets and Bockstein rows exactly,
verifies the Mobius packet involution, derives trace columns from Newton
sums, and computes every bordered maximal minor by truncated-DVR Smith
elimination.
