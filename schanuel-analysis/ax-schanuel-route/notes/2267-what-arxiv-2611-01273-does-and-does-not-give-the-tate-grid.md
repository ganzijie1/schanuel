# What arXiv:2611.01273 does and does not give the Tate grid

The identifier `2611.01273` is Yuxin Lin, *Artinian reduction applied to the
Largest Intersection Problem* (2026), not a paper on the Grothendieck period
conjecture. Its input is a vector space of degree-`d` hypersurfaces in
projective space with zero-dimensional common intersection. It converts the
intersection to a graded Artinian algebra and bounds its Hilbert function and
degree.

There is a legitimate application to the present route. Specialize the
multiplicative coordinates of relation generators at `e^a`:
\[
 h_j(X)=f_j(X,e^a).
\]
After homogenizing to a common degree `d`, let `V` be their linear span. If
the intersection of `V` with the projective closure of the Tate fibre is
zero-dimensional, Lin's theorem bounds the number (with multiplicity) of
points it can contain. In the range
\[
 \binom{m+d}{d}-\binom{d+2}{2}<\dim V\le\binom{m+d}{d},
\]
the paper gives the conjectured exact maximum. Therefore, in that range, it
is enough for an arithmetic comparison theorem to produce one more distinct
Tate translate than this maximum; the full tensor grid of Note 350 is not
necessary.

More generally, if `V` contains a regular sequence of `m` degree-`d`
forms, Artinian reduction puts the specialized quotient under
complete-intersection Hilbert-function bounds. This can replace a crude
generator-degree box by a bound derived from the Artinian length or socle
degree.

The limitation is decisive: Artinian reduction counts conditions **after**
the points or jet vanishings have been supplied. It does not show that
`a+2 pi i k` is another zero, does not descend the period `2 pi i`, and does
not turn differential Ax--Schanuel into Tate invariance. Thus it can reduce
the number of AJR certificates required, but cannot construct even the first
new certificate.

For the main proof this yields a useful two-stage target:

1. Compute the actual dimension and degree profile of the specialized
   relation space `V` for a minimal counterexample and apply the strongest
   available Artinian bound to obtain a minimal required orbit length.
2. Construct an arithmetic comparison law producing that many distinct
   branch-labelled Tate zeros.

Only stage 1 is addressed by arXiv:2611.01273. Stage 2 remains the period
problem.
