# The second endpoint fan has intrinsic memory eleven

This note advances the transpose calculation from the first clean endpoint
jump to the second one.  It does **not** yet claim the four new positive
endpoint rows are independent.  What is proved here is the exact local source
module on which that remaining boundary calculation must be done.

Put (t=xy, w=1/y), remove the common unit
(y^L(1+x)^L), and write

\[
 g_{a,r,v}=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
              (\exp(tw^2)-1)^v.
\]

At the second jump the positive endpoint depths are at most five.  The source
families are therefore exactly

\[
 0\le r\le a,\qquad a+r+2v\le5.
\]

There are twenty such triples.  For every (L\ge3), the actual staircase fan
is these twenty families times (u=0,\ldots,B-1), where (B=2L+1).  Degree
(L=2) is exceptional: the last three formal families are absent and must be
checked directly.

## Function rank and the two source relations

Set (z=tw, p=1+z, E=\exp(tw^2)-1).  Apart from the scalar (t^{-a}), a
generator is

\[
 (p-1)^{a+r}(p+1)^r p^{-a}E^v.
\]

For (v=0,1,2), the spans are respectively the Laurent intervals

\[
 p^{-5},\ldots,p^4;\qquad
 p^{-3}E,\ldots,p^2E;\qquad
 p^{-1}E^2,E^2.
\]

Their dimensions are (10+6+2=18).  Thus the twenty families have function
rank eighteen, not twenty.  The two exact relations can be taken as

\[
 g_{1,1,0}-2t g_{2,0,0}-2t g_{2,1,0}
 +t^2(g_{3,0,0}+g_{3,1,0})=0,
\]

\[
 g_{2,1,0}-2t(g_{3,0,0}+g_{3,1,0})
 +t^2(g_{4,0,0}+g_{4,1,0})=0.
\]

Both have a unit pivot over \(\mathbf Q[[t]]\).  Consequently deleting
(g_{1,1,0}) and (g_{2,1,0}) gives a **saturated** eighteen-generator chart.
This point matters: deleting an arbitrary pair gives only a
(\mathbf Q(t))-basis and changes the local Smith exponents.

## Intrinsic Smith profile

Take the first eighteen (w)-coefficients of all twenty generators.  Rather
than factor a large polynomial Smith form, reduce the induced map modulo
(t^k).  If its Smith valuations are (e_i), then

\[
 \dim_{\mathbf Q}\operatorname{coker}(G\bmod t^k)
       =\sum_i\min(e_i,k).
\]

For (k=1,\ldots,12), the exact cokernel dimensions are

\[
 12,24,34,43,51,57,62,65,68,69,70,70.
\]

Their successive differences give the intrinsic profile

\[
 (0,0,0,0,0,0,2,2,3,4,5,5,6,7,7,9,9,11).
\]

Thus the second fan has finite memory eleven.  In particular, for (L\ge5),
(B=2L+1\ge11), every long old-kernel calculation reduces to an eleven-jet
boundary state.  The exact checker retains all twenty source columns when
deriving this profile, and separately exhibits the saturated chart, so source
syzygies cannot be mistaken for endpoint independence.

## Remaining boundary statement

The next required computation is on the eleven-jet state.  It must impose the
complete old endpoint chain (including the first-jump positive depths
(2,3)), multiply back the unit ((1+tw)^L), and prove that the four new
positive depths (2,3,4,5) add rank four.  A minor must be nonzero for every
integer (L\ge5); degrees (L=2,3,4) then require direct exact checks.

This boundary rank is not proved inside the present note.  It is completed in
Note 1055, using all sixteen old intermediate rows and a constant nonzero
twenty-by-twenty minor.

Run:

```text
python tools/check-second-endpoint-transpose-smith.py
```

The checker proves the two identities, the canonical (10+6+2) ranks, the
full rectangular Smith profile, and the actual staircase family audit.
