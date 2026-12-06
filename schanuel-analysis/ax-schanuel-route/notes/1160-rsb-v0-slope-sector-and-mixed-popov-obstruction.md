# RSB: exact v=0 slope sector and the remaining mixed obstruction

Status: this note proves the residual-support assertion in the pure rational
v=0 sector, but does not promote it to the full Hermite chart. The v>0
blocks have a rectangular cokernel and their Hermite-excess terms couple
different slopes.

## 1. Exact slope splitting for v=0

Write z=t*w. A v=0 chart column c=(a,r,0) has symbol

    g_c(t,w) = t^(-a) f_(a,r)(z),
    f_(a,r)(z) = z^(a+r) (2+z)^r / (1+z)^a.

After placing the column at source u, every coefficient has fixed slope

    q-d = u-a.

Consequently the lower equations q<B split as a direct sum over lambda=u-a.
Put A=B-1-lambda. The finite lower kernel in this slope is exactly

    sum_(a(c)<=A) beta_c f_c(z) = O(z^(A+1)).

Multiplication by (1+z)^(2s+1) gives the integral Pade matrix

    P_s(A) = ([z^d] z^(a+r) (2+z)^r (1+z)^(2s+1-a))_(0<=d<=A).

Thus every Popov relation has output

    z^nu Q(z)/(1+z)^(2s+1), with nu>=A+1.

For a relation translated to the first boundary row, take lambda=B-nu.
Its boundary support at row q=B+j lies on the single slope, hence has
deficit d=nu+j.

The closed saturated v=0 chart has a<=2s+1. The exact Padé construction gives
the corresponding Popov prefix bound nu<=2s+1 for the full rational sector
(the finite-prefix determinant is the required input). Therefore every v=0
boundary relation on the m-th page obeys

    d <= 2s+1+s = 3s+1.

For the shell quotient, the audited Ferrers prefix has j<=n-1 and nu<=n+2,
giving

    d <= n+ceil(n/2)+1 <= 2s+1.

Since 2s+1 < B-(m+1)=s^2+2s+n for s>=2, the required residual support bound
holds for the pure rational sector:

    K_m^(v=0) subset { d < B-(m+1) }.

For s=1 the one exceptional page is checked directly; its only shell
coordinate is d=2, also below the cutoff.

The nontrivial input in the sector bound is the saturated-prefix Popov pivot
bound. It is an exact determinant statement for P_s(A), not a dimension
heuristic. The checker tools/check-d2-v0-pade-popov.py verifies prefix ranks
and primitive terminal identities over Q through s=3. The sharper shell
estimate is still an all-order Ferrers-prefix statement; if that estimate is
not assumed, the unconditional sector bound is the coarser 3s+1 estimate.

## 2. Why this does not prove full RSB

For v>0,

    H_v(t*w^2) = sum_(ell>=v) v! S(ell,v)/ell! * t^(-ell) z^(2ell).

The first term gives a diagonal Pade block, but terms ell>v force the next
Hermite-excess blocks. Their diagonal maps are rectangular and have nonzero
cokernels. Hence a relation can acquire a component in a different v-block
while preserving all lower equations. The direct-sum argument above is
therefore invalid for the full matrix.

The exact dimensions already detect this: the sum of independent diagonal
Pade kernels differs from the full lower-kernel defect by s^2(s+1)^2 for
s=1,2,3,4. This quartic mixed block is precisely where an all-order RSB
proof must control backflow. Claiming the bound above for the full K_m would
silently assume the missing relative wall-injection theorem.

## 3. Consequence for the Ax--Schanuel route

The coefficient-slope estimate proves that every relation supported in
d<B-(m+1) has zero window commutator. Note 1116 therefore gives

    QRSB(s,m) => WCA(s,n).

The v=0 calculation supplies an all-order slope decomposition and a proved
coarse support bound; the sharper shell estimate is verified in the audited
orders. The remaining task is the coupled mixed Popov
module, equivalently the full old-row relative injection. Any completion of
RSB must identify and bound that module; determinant/Smith data alone cannot
do so.
