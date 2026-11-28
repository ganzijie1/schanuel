# Full-inverse factorial-torsion barrier

## 1. The normalization error to avoid

For `B=1`, take the `A+1` ordinary invariant jets at two orbit nodes.  The
resulting square coefficient matrix has determinant `D_{m,n}(U)`.  These
determinants are coordinates of one integral Plucker packet.  Consequently
only their **common global integer content** may be divided out.

Dividing each `D_{m,n}` by its own content changes the integral lattice.  That
operation made the packet look saturated in an earlier diagnostic, but it is
not a valid primitive Plucker normalization.

## 2. Exact Smith data

After removing only the packet-wide content, adjoining all monomial shifts of
all node-pair determinants gives the following constant-coordinate indices:

```text
A   nodes       global content       constant index
1   0..2        9                    1
1   0..3        9                    1
2   0..2        54                   55778
2   0..3        54                   2
3   0..2        324                  13861705602912853708476
3   0..3        324                  36
```

The computation is reproduced by
`computations/orbit_minor_saturation.py`.  A third independent node destroys
the enormous two-difference resultant obstruction, but leaves indices
`1,2,36`.  These equal `(A!)^(A-1)` for `A=1,2,3`; this pattern is evidence,
not yet a theorem.  Allowing one additional derivative and all choices of
`A+1` rows at each node leaves the same three indices in these degrees.

## 3. Consequence for the proof architecture

A full Hermite reconstruction of all coefficient directions retains a
confluent factorial torsion.  If the displayed pattern persists, its
logarithm has size

```text
(A-1) log(A!) = Theta(A^2 log A).
```

That is too large for the required determinant-line anomaly.  Thus a proof
which bounds the inverse of the full interpolation matrix cannot establish
`(DLA)` at the Roy parameters, even after the large resultant obstruction is
removed by growing the orbit.

This does not contradict the certificate computations.  The certificate is
the adjacent rank-one quotient

```text
Q = Lambda/K,
```

not the full coefficient inverse.  The K-theoretic cancellation between
`Lambda` and `K` must remove all bulk factorial factors.  The plausible
remaining finite anomaly is one boundary factorial,

```text
log(A!) = O(A log A),
```

which is exactly the scale predicted by the elementary-modification and
analytic-torsion formulation.

## 4. Sharpened target

The next finite-place lemma should be stated directly for adjacent
determinantal divisors.  For the basepoint-free curve Macaulay map, prove a
bound of the form

```text
log(delta_full / delta_nonconstant)
 <= h_entry + O_G(A log A),
```

or, locally at every prime, prove that the length of the rank-one elementary
modification is bounded by the valuation of a single divided-power boundary
factor plus fixed bad-fiber terms.  No estimate for the full inverse is
needed or desirable.

The unresolved point is now precise: construct the divided-power integral
model in which the common confluent factorial torsion cancels between the two
adjacent determinant lines, and bound the one residual boundary factor.
