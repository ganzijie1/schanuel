# The global-section gap splits into three checkable lemmas

## Status

- **REDUCTION:** the remaining construction after Note 888 is equivalent to
  three separate assertions: descent of the local bordered complex, a
  primitive determinant-line section, and an adelic norm comparison.
- **THEOREM:** each assertion is independently sufficient in the stated
  order; none may be replaced by an ideal-length calculation alone.
- **TARGET:** prove all three assertions for the actual Dwork/Katz carrier.

## 1. The three lemmas

Let `U_L` be the bounded cofactor-etale grid, `A_L` its arithmetic coordinate
ring, `I_L` the cross-Fitting Plücker ideal, and `C_T` the marked companion
return.  The local construction of Notes 845 and 884 gives a bordered
complex only after restricting to one disk.  The global target can be split
as follows.

### (G1) Grid descent

The local cofactor rows and the marked Airy return glue on overlaps by
filtered-unimodular transition matrices.  Their denominators are supported
only on the already charged Padé discriminant, and the total transition
height on `U_L` is `O(L log L)`, uniformly in `T`.

This is a finite calculation with the bounded horizontal gauge: one must
check the cocycle identity for the selected `B`-flag and for the endpoint
line, not merely for the full companion determinant.

### (G2) Primitive determinant section

After (G1), the glued filtered complex has a determinant line `M_(L,T)` and a
canonical boundary section `s_(L,T)` satisfying

`s_(L,T) != 0` in the generic fibre,

`ord_p(s_(L,T) mod high quotient) >= 2T/3 + O(L log L)`,

and the unit Yoneda entry at the marked endpoint.  The section is obtained
from the bordered cofactor row before principalizing either Fitting ideal.

This is the decisive non-formal step.  A generator chosen from `I_L` or from
the Smith form of `C_T` does not prove (G2), because each choice loses one of
the two required bounds.

### (G3) Adelic norm comparison

For every complex embedding, the glued section has a representative in the
Padé frame with

`log ||s_(L,T)||_infty <= T/2 log q + O(L log L) + o(T)`,

while all other places contribute `O(L log L)`.  The transition determinant
is a unit at the selected finite place and has no hidden `T log q` source-
kernel term.

Given (G1)--(G3), the product formula yields

`(2/3-1/2) T log q - O(L log L) - o(T) <= 0`,

which fails for separated `T >> L log L`.

## 2. What has already been proved

The following inputs are available in the preceding notes:

1. the local bordered complex and cofactor row (Note 845);
2. the ideal-valued primitive pushout and its DVR normal form (Notes 883--884);
3. the cross-Fitting identification of the selected period row (Note 885);
4. the unit endpoint transition (Note 886); and
5. the quotient metric estimate on a bounded grid (Note 887).

Consequently, (G2) is known on one residue disk, and (G3) is known for a
fixed glued frame.  The remaining work is the global overlap calculation in
(G1), followed by checking that its transition matrices preserve the same
determinant section rather than only its ideal class.

## 3. Distance estimate

This is no longer an undifferentiated “proof of Schanuel” gap.  It is one
global gluing theorem plus its determinant-line nonvanishing check.  In the
present route, the local arithmetic and metric work is complete; a complete
proof still requires (G1) and the global form of (G2).  If either fails, the
current route remains conditional and cannot be called a proof.

