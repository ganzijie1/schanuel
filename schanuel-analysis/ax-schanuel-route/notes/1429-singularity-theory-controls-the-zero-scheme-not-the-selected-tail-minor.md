# Singularity theory controls the zero scheme, not the selected tail minor

## 1. Verdict

Singularity theory is useful in the Ax--Schanuel route, but it does not by
itself solve the new truncated-log tail problem.  Local algebras, standard
bases, polar multiplicities and simultaneous resolution can control the
finiteness and multiplicity of the auxiliary zero scheme.  The present
problem is finer: one **specified** mixed-radix Pluecker coordinate must
remain nonzero, with a quantitative lower bound, when the truncated
logarithm is replaced by the true logarithm.

Those are different invariants.

## 2. A constant singularity type can lose a selected minor

In `k[[x,y]]` consider, for a parameter `epsilon`, the three generators

\[
       x,\qquad (1-\epsilon)y,\qquad \epsilon y.          \tag{2.1}
\]

For every value of `epsilon` they generate the same ideal `(x,y)`.  Thus
the zero scheme, its local length, its Milnor-type data and every flatness
invariant are constant.  Nevertheless the coefficient minor selected by
the first two generators is `1-epsilon` and vanishes at `epsilon=1`.
Another chart takes over there.  Hence even an ideal-theoretically trivial
deformation need not preserve a frozen Ferrers minor.

This is exactly the distinction relevant here.  A Rees or Groebner
degeneration can preserve the Hilbert function while the point in the
Grassmannian crosses the boundary of the chosen Pluecker chart.

## 3. Exact tail experiment

Let `L=D+1`, let

\[
 G_{L,\epsilon}(t)=\sum_{r=1}^{L}{(-1)^{r+1}t^r\over r}
 +\epsilon\sum_{r=L+1}^{D L}{(-1)^{r+1}t^r\over r},       \tag{3.1}
\]

and use the triangular rows `d(i,j)=iL+j` of Note 1425 for
`i+j<=D`.  Write `P_D(epsilon)` for the resulting determinant.  Exact
rational computation gives

\[
 \deg P_2=2,\qquad
 {P'_2(0)\over P_2(0)}={117\over80},\qquad
 {P_2(1)\over P_2(0)}=-{11\over160},                     \tag{3.2}
\]

and

\[
 \deg P_3=6,\qquad
 {P'_3(0)\over P_3(0)}={216105418\over7577955},\qquad
 {P_3(1)\over P_3(0)}
 =-{169193\over3481123078125}.                            \tag{3.3}
\]

Already at `D=3` the one-tail contribution is about `28.5` times the
truncated determinant, whereas the final true/truncated ratio is about
`-4.86*10^(-8)`.  The desired value is produced by severe signed
cancellation.  Therefore a termwise small-tail estimate is false for this
minor, and topological constancy cannot replace a sign or zero-free
theorem.

## 4. The singularity-theoretic statement that would be sufficient

There are two legitimate positive targets.

1. Prove a simultaneous standard basis whose **same** Ferrers border
   pivots remain units for every `epsilon` on the segment from zero to one.
   This is much stronger than flatness or constancy of local length.
2. Allow the Pluecker chart to change, but prove a bounded-height finite
   atlas and an arithmetic lower bound for the largest surviving minor.
   This must then be compatible with the collision determinant.

Newton nondegeneracy could help with the first target only after every
face system of the epsilon-family is shown nondegenerate.  Thom--Whitney
isotopy, `mu`-constancy and resolution alone control topology or
multiplicity, not the value and sign of the frozen determinant.

Thus singularity theory remains central to the later isolation/Philippon
gate and may organize a chart-changing repair.  It does not currently
bridge Note 1425 from the truncated arithmetic determinant to the true
leaf determinant.

## 5. Verification

Run

```text
python tools/check-singularity-tail-deformation-boundary.py
```

The checker verifies both the constant-ideal moving-minor example and the
exact `D=1,2,3` tail determinants.
