# The modular L=5 three-state defect is born on the first two global boundary shells

## 1. Canonically normalized kernel

At `L=5`, reduce the non-top Newton matrix modulo `1000003` and let `K` be
its specialized kernel.  Its dimension is three.  Normalize a basis by
requiring the coefficient matrix
on

\[
 (5,4,10,8),\qquad(5,4,10,9),\qquad(5,4,10,10)   \tag{1.1}
\]

to be the identity.  This removes the arbitrary nullspace basis while
retaining the fixed multilevel exchange of Note 1340.

The resulting coefficient polynomials remain dense: on each of the key
faces `(4,3),(4,5),(5,2),(5,3),(5,4)` they have between 118 and 121 nonzero
Newton coefficients.  None has a factor `1+U` or `1+V`.  Thus the endpoint
classes are not sparse source polynomials.

## 2. Border maps

The amplitude circuit of Note 1343 uses

\[
 X=\log(1+U),\qquad Y=\log(1+V).                  \tag{2.1}
\]

Apply the truncated multiplication matrices for `X` and `Y` to `K`, then
apply the original central observation matrix.  These are the precise
finite-box exit maps

\[
 \partial_X:K\longrightarrow H_{\rm central},\qquad
 \partial_Y:K\longrightarrow H_{\rm central}.   \tag{2.2}
\]

Both specialized maps have rank three.  Row-first elimination gives

\[
 \boxed{\operatorname {piv}(\partial_X K)
 =\{(11,7),(12,5),(12,7)\}},                     \tag{2.3}
\]

and, by reflection,

\[
 \boxed{\operatorname {piv}(\partial_Y K)
 =\{(11,-7),(12,-9),(12,-7)\}}.                 \tag{2.4}
\]

Here a pair is the original row label `(q,n)`.  Since `B=11`, all three
classes are born on the first two global boundary shells `q=B,B+1`.

More precisely, the cumulative ranks are

\[
 \operatorname {rank}(\partial_XK)_{q\le B}=1,
 \qquad
 \operatorname {rank}(\partial_XK)_{q\le B+1}=3, \tag{2.5}
\]

and never increase afterwards.  The same holds for the reflected map.

## 3. Propagation versus birth

The full `X`-border image is nonzero on 2913 selected rows, from `q=11`
through `q=63`; its support at every `q>=12` has size `2q-19`.  This large
support does not represent thousands of endpoint states.  Formula (2.5)
proves that it is Toeplitz propagation of the same three-dimensional birth
space.

For comparison, multiplication by the Newton variables `U,V` themselves
also gives rank three, but all three pivots occur immediately at `q=11`:

\[
 \operatorname {piv}(UK)=\{(11,6),(11,7),(11,8)\},
\quad
 \operatorname {piv}(VK)=\{(11,-8),(11,-7),(11,-6)\}.             \tag{3.1}
\]

The split `1+2` in (2.5), absent from (3.1), is exactly the extra filtration
carried by the logarithmic circuit coordinates.

## 4. Uniform target

The first-exchange problem is now reduced to a boundary-birth theorem rather
than a global nullspace theorem:

> **LOG-CIRCUIT BIRTH THEOREM.**  For general `L`, the kernel created before
> the top amplitude face maps injectively under one logarithmic border map.
> Its image is generated on a closed list of shells beginning at `q=B`, with
> explicit angular labels obtained from the two central Ferrers walls.  The
> number of birth labels is the first carry `d_L^(1)`.

Once the birth chart is known, Notes 1290--1292 give the nonvanishing of its
Ferrers log-power interpolation determinant.  What remains is to derive the
chart from the moving central inequalities and the sparse circuit
recurrences, uniformly in the four residue classes of `L`.

## 5. Verification

Run

```text
python tools/analyze-l5-newton-kernel-polynomials.py
```

The checker constructs the actual 4240 by 4235 Newton matrix modulo the
chosen prime, extracts and normalizes its three-dimensional right kernel,
constructs the four border maps `U,V,X,Y`, and reports their pivot rows and
cumulative rank jumps.  These birth labels are modular evidence until an
exact rational kernel or filtered-circuit proof is supplied.
