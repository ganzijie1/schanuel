# Terminal staircase as a flag of projective-line sections

## 1. Exact character intervals

Put

```text
B=2L+1,
c_q=floor(q/B),
d_q=floor((3c_q+1)/2),
s_q=L+q-d_q.                                    (1.1)
```

The selected central rows at radial order `q` are exactly

```text
(q,n),       -s_q<=n<=s_q.                     (1.2)
```

This is immediate from `tools/terminal-parity-formula.py` and
`tools/analyze-newton-staircase.py`.

Let the torus act on `P^1` with character coordinate `z`.  Choose the
standard linearization in which

```text
H^0(P^1,O(2s))=span{z^n:-s<=n<=s}.             (1.3)
```

### THEOREM 1.1 -- STAIRCASE-LINE-BUNDLE DICTIONARY

For every preterminal radial order `q`, the complete selected angular row
space is canonically the torus-character basis of

```text
H^0(P^1,O(2s_q)).                               (1.4)
```

In particular its dimension is `2s_q+1`, exactly the row increment used
in the terminal rank formula.

Since `s_q>=0` throughout the selected range,

```text
H^1(P^1,O(2s_q))=0.                             (1.5)
```

Thus there is no hidden cohomology inside any individual radial slice.

## 2. Meaning of the block deficit

Without cone relations the radial coefficient of order `q` would have
weights

```text
-L-q<=n<=L+q.                                   (2.1)
```

The relation block `c_q` removes `d_q` characters from each end, leaving
(1.2).  Geometrically this is the twist

```text
O(2(L+q)) -> O(2(L+q)-2d_q).                   (2.2)
```

The alternating increments of `d_q` are the two-periodic cone resolution
written in equivariant degrees.  This recovers the same boundary data as
the matrix factorizations of notes 63--64 and 143--145, now directly from
the selected-row formula.

## 3. The double-cover parity

With `X=tz`, `Y=t/z`, every coefficient monomial has the unique form

```text
t^q z^n = t^epsilon X^A Y^B,
epsilon in {0,1},                               (3.1)
```

whenever `A,B` are allowed Laurent exponents, where

```text
epsilon = q-n mod 2,
A=(q-epsilon+n)/2,
B=(q-epsilon-n)/2.                              (3.2)
```

The two values of `epsilon` are the two summands of the double-cover ring

```text
K[X,Y,t]/(t^2-XY)=K[X,Y] direct_sum t K[X,Y].   (3.3)
```

On a fixed angular slice, the involution `z -> -z` acts by the parity of
`n`.  Hence the even and odd terminal quotas are dimensions of the two
character eigenspaces, corrected by the trace of the already selected
central image.  This is exactly the calculation in
`terminal-parity-formula.py`.

## 4. The terminal comb

Let `Q` be the first radial order for which the complete slice would make
the cumulative row count reach the source dimension.  The gap

```text
g=(L+1)^2(2L+1)^2
  -sum_(q<Q)(2s_q+1)                            (4.1)
```

is filled at order `Q` by the prescribed even and odd quotas.  The trace
identity determines those quotas uniquely:

```text
g_even=(g+trace_kernel)/2,
g_odd =(g-trace_kernel)/2.                      (4.2)
```

The implementation chooses the lowest available weights of each parity.
Thus the terminal comb is an initial character segment in each involution
eigenspace, not an arbitrary sparse subset.

## 5. Refined geometric target

Notes 151--153 identify the source with normalized confluent exponential
jets on the blowup.  The present theorem identifies the target filtration
with an explicit flag of globally generated line bundles on the exceptional
`P^1`.

### REDUCTION 5.1 -- EQUIVARIANT-BLOWUP COMPARISON

The all-degree terminal determinant follows if the filtered jet-evaluation
map has associated graded

```text
direct_sum_(q<Q) H^0(P^1,O(2s_q))
    direct_sum terminal parity quotas,          (5.1)
```

and its kernel complex is the exact rectangle/A3 Koszul complex already
identified locally.

Slice-wise `H^1` vanishing is now automatic by (1.5).  The remaining point
is compatibility of the transition maps between successive `q`, especially
at the block jumps and at the final parity truncation.  Equality of Hilbert
functions alone is insufficient; those transitions must be shown to be
the actual maps induced by the exponential jet system.
