# PCL/OSSL must use the corrected triangular jet

The relative ITL result does not by itself specify the correct adjoined
triangle.  The finite source-jet audit shows that the naive choice
“all (v=0) pivots” is wrong from distance four onward.

At distance (n=4), the true triangular packet contains the cross-(v)
coordinate

\[
 (u,a,r,v)=(1,1,0,1),
\]

and at distance (n=5) it contains the corresponding (v=2) confluent jet
directions.  These directions are required to absorb boundary tails; they
are not extra half variables.

Therefore the correct relative space for the PCL/OSSL test is

\[
 Q_{s,n}=M/(O+T^{\rm jet}_{s,n}),
\]

where (T^{\rm jet}_{s,n}) is the span of the first (n) actual triangular
Hermite-jet pivots, not a label-defined (v=0) subspace.  Only after this
replacement should one test successor closure, bounded radial saturation,
and pure-(Y) flag strictness.  The expected remaining half dimension is
then (\lceil n/2\rceil), matching the Ferrers half staircase.

This correction is essential for the Ax--Schanuel route: using the naive
triangle would manufacture a false Schur cokernel and could incorrectly
obstruct the arithmetic determinant.

The (s=5,n=5) triangular-jet audit at (p=101) gives the eight source
pivots

```text
(1,4,0,0), (1,3,0,0), (1,2,0,0), (1,1,0,0),
(1,1,0,1), (1,0,0,1), (1,1,0,2), (1,0,0,2).
```

The first five are the corrected triangle and the final three are the half
packet.  The old formal union misses the boundary pivot `(42,5)`, which is
already carried by the first triangular jet.  This confirms at a higher
distance that the corrected quotient has half dimension (3=\lceil5/2\rceil).
