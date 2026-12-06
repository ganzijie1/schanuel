# Attachment saturation removes one part of the peeling guard

Note 1251 reduced ambient Hermite peeling to the rational block, two
exceptional level-one spines, and the terminally shifted copy of the
smaller page.  The base-page Smith theorems now remove almost all of this
interface before any new determinant is considered.

## 1. The smaller wall is one packet before the interior terminal

Put

\[
 B_s=s^2+3s+1,
 \qquad K_s=s(s+1).
\]

Then the exact identities are

\[
                    \boxed{B_{s-1}=K_s-1},           \tag{1}
\]

\[
                    \boxed{B_s=K_s+2s+1}.            \tag{2}
\]

The page-`s` interior spine has `2s-2` cyclic chains, all of length `K_s`,
by Notes 1232--1236.  Its packets at sources `0,...,K_s-1` are independent
and the first relation occurs at source `K_s`.

The suspended smaller source interval has indices

\[
                         0,\ldots,B_{s-1}-1
                         =0,\ldots,K_s-2.             \tag{3}
\]

It therefore stops exactly one independent packet before the interior
terminal.  The missing packet at source `K_s-1` contributes precisely

\[
                         2s-2                         \tag{4}
\]

interior boundary states.  Every later interior packet is generated from
these by the monic terminal recurrence proved in Note 1235.

## 2. The attachment chains have already saturated

Let `nu_i` be the `2s` attachment lengths from Note 1249.  For odd `s`,

\[
                         2\nu_i=2s^2-s+3.
\]

For even `s`, the largest length satisfies

\[
                         2\nu_{\max}=2s^2-s+4.
\]

For every `s>=2`, respectively,

\[
 2s^2-s+3\le2s^2+2s-2,
 \qquad
 2s^2-s+4\le2s^2+2s-2.                              \tag{5}
\]

Hence

\[
                    \boxed{\nu_i\le K_s-1=B_{s-1}}. \tag{6}
\]

Thus every attachment chain is already saturated inside the suspended
smaller source interval.  It contributes no new terminal state to the
peeling quotient.  This is the first direct use of the complete balanced
Smith theorem in the ambient recursion.

## 3. What this does and does not imply

Equation (6) proves that the attachment quotient contributes no *new cyclic
length* beyond the smaller wall.  It does not identify the dimension of the
peeling guard state.  The latter is a low-trace image inside a common-image
relation and can contain coordinates of already saturated chains through
their boundary representatives.

In particular, the `4s-2` cross-depth obstruction shell of Note 1074 is a
different quotient.  It cannot be identified with the peeling state merely
because the same rational chart occurs in both constructions.  The actual
guard profiles already disprove that naive identification: for example,

\[
 R_{3,1}(0)-R_{2,1}(0)=42-23=19\ne10=4\cdot3-2.     \tag{7}
\]

Thus the earlier proposed `4s-2` peeling state count is withdrawn.

## 4. Correct remaining theorem

The proved information is now:

1. the suspended smaller chart is an exact Hermite factor of the larger
   chart, by Note 1251;
2. the smaller wall stops one packet before the interior terminal, by (1);
3. all attachment cyclic lengths are already saturated there, by (6).

The remaining theorem must be stated directly on the low-trace quotient:

> **Primitive guard-transition theorem.**  Form the page-`s` common-image
> relation through `2s+g` guard fibres, quotient its source by the terminally
> embedded page-`s-1` relation of Note 1251, and restrict its image to
> `Q<Q_(s,q)`.  In primitive Popov bases, this quotient map is zero and the
> induced trace map from the embedded smaller relation is an isomorphism
> onto the larger low trace.

Equivalently,

\[
                         R_{s,q}(2s+g)=R_{s-1,q}(g)  \tag{8}
\]

must be proved as an equality of quotient images, not inferred from an
unrelated shell dimension.  Equations (1) and (6) remove the attachment
length bookkeeping from this theorem, but rational/interior boundary
representatives still have to be eliminated in the actual common-image
matrix.

## 5. Formal verification

`lean_checks/PeelingStateCountCheck.lean` verifies (1)--(2), both parity
inequalities in (5)--(6), and the elementary identity
`2s+(2s-2)=4s-2`.  The last identity is retained only as arithmetic used
in the separate Note 1074 shell; it is not asserted to count peeling
states.
