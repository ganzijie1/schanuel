# Relative anchor interpolation and its subgroup boundary

## 1. Differential-power ideals

For an irreducible dilation image `W_k=[k]W`, define the exponential
differential-power ideal

```
I_(k,T)={P: D^alpha P belongs to I(W_k) for every |alpha|<T}.
```

Leibniz's rule shows that `I_(k,T)` is an ideal. Moreover,

```
I(W_k)^T subset I_(k,T) subset I(W_k),
```

so its radical is `I(W_k)`. The unrestricted multicenter ideal is

```
I_(N,T)=intersection_(1<=k<=N) I_(k,T),
```

and

```
rad I_(N,T)=intersection_(1<=k<=N) I(W_k).
```

Let `o=(0,1)` be the rational identity of the exponential leaf.

### PROPOSITION 1.1 (unfiltered anchor criterion)

There exists some algebraic-coefficient `P` in `I_(N,T)` with `P(o)!=0`
if and only if

```
o notin union_(1<=k<=N) W_k.
```

### Proof

The ideal `I_(N,T)` is contained in the maximal ideal of `o` exactly when
its radical is. The radical formula gives the equivalence. QED.

Thus anchor separation is automatic without a degree bound whenever the
identity is outside every selected dilation image. The real issue is an
effective separator inside the low-degree kernel of note 43.

## 2. Which dilation centers are bad

The condition `o in [k]W` is equivalent to the existence of a point

```
(0,zeta) in W,       zeta_i^k=1 for every i.
```

Put

```
Z=W intersect ({x=0} x G_m^m).
```

Laurent's torsion theorem says that the torsion closure of `Z` is a finite
union of torsion cosets. For a coset `zeta H`, the integers `k` for which it
contains a `k`-torsion point form either the multiples of the order of the
image of `zeta` in `G_m^m/H`, or all integers when that order is one.

Consequently the bad scalar centers form a finite union of divisibility
progressions, unless `o in W`, in which case every scalar center is bad.
One may select a positive-density set of good centers in the former case.
The latter case is a genuine separate stratum and is not excluded by the
minimal-counterexample reduction presently proved.

## 3. Why standard point interpolation does not finish the job

Fischler's interpolation theorem on a commutative algebraic group prescribes
arbitrary jets at finitely generated group points under explicit subgroup
inequalities. Applied directly to the transcendental points `[k]p`, it
produces a polynomial with complex coefficients depending on `p`.

The Schanuel argument needs coefficients in the fixed number field `K_0`
defining `W`, so that the anchor value has an arithmetic height. Replacing
the point condition by

```
D^alpha P vanishes identically on [k]W
```

achieves this descent, but it is interpolation on positive-dimensional
subschemes, not the point theorem. Applying the theorem over `K_0(W)` only
produces rational-function coefficients and does not repair the descent.

### BARRIER POINT-INTERPOLATION-DESCENT

Pointwise Masser--Fischler interpolation at the generic point cannot be
cited as `ANCHOR-SEPARATION`. A relative interpolation or coherent-sheaf
vanishing theorem for the differential thickenings of the full `W_k` is
required.

## 4. The identity stratum

If `o in W`, every algebraic polynomial vanishing at the generic point of
`W_k` vanishes at `o`. Hence `P(o)=1` is impossible for the exact-vanishing
construction, at every degree.

The correct replacement is an anchored leading jet. Since membership in
`I_(k,T)` forces all exponential derivatives of order `<T` to vanish at
`o`, one needs a polynomial whose first nonzero anchor symbol occurs at
order `S=O(T)` and can be normalized over `K_0`.  Note 163 proves that a
controlled nonzero algebraic coordinate jet exists.  However, restriction
to a rational direction destroys the radial dilation zeros, while the
leading coefficient in the actual radial direction is generally a
polynomial in the transcendental coordinates of the counterexample.
Consequently algebraic coordinate-jet detection alone does not supply the
number entering the product formula; this is the `RADIAL-COEFFICIENT
DESCENT` target of note 164.

Existing general exponential-polynomial zero estimates only give a much
larger bound of order `B(D+1)`. Philippon--Wustholz multiplicity estimates
give a proper-subgroup alternative, but applying them to the relative
subvarieties `W_k` and retaining `K_0` coefficients remains to be done.

## 5. TARGET RELATIVE-ANCHOR-INTERPOLATION

For a positive-density center set and the parameters of note 43, prove one
of the following alternatives with effective degree control:

1. **Separated identity:** there is `P` in the filtered kernel with
   `P(o)=1`;
2. **Controlled identity jet:** `o` lies in the dilation support, but there
   is `P` in the kernel whose first nonzero exponential anchor symbol has
   order `S<=C_W T` and an algebraic normalization of height `O(S)`;
3. **Subgroup reduction:** an obstructing algebraic subgroup gives a proper
   rational linear relation among the original additive coordinates, which
   contradicts minimality.

The third conclusion must be rational, not merely a complex algebraic
subgroup containing the scalar cyclic orbit. Scalar multiples of a complex
point always lie in a proper complex additive line, so an unqualified group
zero estimate gives no contradiction.

## 6. Current boundary

The unfiltered support criterion and the finite-union description of bad
centers are established. The missing theorem is a filtered, arithmetic,
relative version of interpolation with multiplicities whose obstruction
subgroups descend strongly enough to meet the homogeneous rational
exception in `Qbar`-Ax--Schanuel.
