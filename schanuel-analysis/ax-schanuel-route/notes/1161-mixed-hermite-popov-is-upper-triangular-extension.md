# Mixed Hermite--Popov module: an exact upper-triangular extension

This note isolates the remaining all-order matrix in RSB. It gives an exact
filtration and explains why the v=0 Padé proof cannot simply be summed over
v. It does not claim the missing wall-injection theorem.

## 1. Exact excess decomposition

Put z=t*w and let q=s-v, n=2q+1. For a chart kind (a,r,v), define

    F_(q,a,r)(z) = z^(a+r) (2+z)^r (1+z)^(n-a).

The coefficient of the Hermite factor is

    c_(v,ell) = v! * S(ell,v) / ell!,   ell>=v.

After multiplication by the common denominator, the ell-term of a source
column at source u is exactly

    c_(v,ell) * t^(-(a+ell)) * z^(2ell) * F_(q,a,r)(z),

and hence has slope

    q-degree minus w-degree = u-a-ell.

Write ell=v+j and define the primary slope

    lambda = u-a-v.

The j-th excess term then lies in slope lambda-j and is multiplication of
the diagonal polynomial by z^(2j), up to the scalar c_(v,v+j). In particular
the j=0 diagonal coefficient is c_(v,v)=1.

## 2. Block-triangular operator

Order source coefficients by primary slope lambda, and order coefficient
equations by slope. The finite lower-row map has the exact form

       M_(lambda,mu) = 0       if mu>lambda,
       M_(lambda,lambda) = P_(lambda),

where P_(lambda) is the direct sum of the shifted Padé matrices for the
blocks v=0,...,s. The block M_(lambda,lambda-j), j>0, is the same Padé
coefficient map followed by multiplication by z^(2j) and the scalar
v!*S(v+j,v)/(v+j)!.

Thus the full map is lower triangular in the slope filtration, but not a
direct sum. A kernel vector is solved recursively: choose a diagonal kernel
vector of P_(lambda), then cancel its excess forcing in the cokernels of
P_(lambda-1), P_(lambda-2), and so on. The only obstructions are the classes

    [ M_(lambda,lambda-j) x_lambda ] in coker P_(lambda-j).

This is an exact finite upper/lower-triangular extension, valid over Q and
over any characteristic zero field. It is the minimal mixed Popov matrix
that must be controlled for full RSB.

## 3. Why the diagonal argument fails

The diagonal P_(lambda) are rectangular. Their cokernels are nonzero, so the
excess blocks can be nontrivial in the quotient even when x_lambda is a
diagonal Padé relation. The obstruction dimensions are not lower-order: the
sum of independent diagonal Hermite kernels differs from the full defect by

    s^2 (s+1)^2

for s=1,2,3,4. This is the mixed extension module, not a numerical artifact.

The first obstruction is already visible at s=1: the independent diagonal
count is 8 while the full defect is 12. For s=2 the gap is 36. Therefore an
argument proving RSB separately in each v-block leaves a quartic-sized
uncancelled cokernel.

## 4. What this filtration gives for support

Every excess step j raises deficit by 2j while raising the t-degree by j.
On a boundary strip of width s, only j<=s can be visible in one source
column. Consequently, if one had a uniform bound nu<=N on the first boundary
deficit of the diagonal Popov generators and proved that all cokernel lifts
stay in the same width-s strip, the mixed support would satisfy

    d <= N + 2s.

The second clause is precisely the missing pointed old-row injection: a
cokernel correction may be represented by an earlier source column, and it is
not currently proved that this correction stays inside the same strip after
the finite source cap. Thus this filtration gives a conditional support
bound, not RSB itself.

## 5. Minimal exact checker

The coefficient formula in `tools/check-general-stable-boundary-symbol.py`
implements the same decomposition. The following finite checks are exact
over Q (and agree modulo two independent large primes):

* the j=0 diagonal has unit Hermite coefficient;
* every j>0 contribution has the predicted z^(2j) shift;
* the full rank exceeds the sum of diagonal ranks by
  4, 36, 144, 400 for s=1,2,3,4.

The check `tools/check-d2-v0-pade-popov.py` proves the diagonal Padé rank
profiles and terminal identities. What remains to finish RSB is an explicit
basis for the cokernel extension classes together with a source-cap support
estimate. This is exactly the coupled relative wall-injection problem, not a
Smith-form consequence.

