# The small logarithmic border has Fitting length equal to the defect

## 1. A concrete presentation matrix

Introduce a deformation parameter `lambda` by

\[
 \log(1+\lambda U)
 =\sum_{j\ge1}{(-1)^{j+1}\lambda^jU^j\over j}.
\]

For the exact Newton matrix `A_L` on the non-top faces, let `K_L=ker A_L`
over `Q`, normalize a basis by the endpoint coordinates used in the modular
border analyzer, and let `S_X(lambda)` be the finite logarithmic shift in the
`X` direction.  The promised algebraic object is

\[
 \boxed{M_L^X(\lambda)=A_LS_X(\lambda)|_{K_L}}
 \quad\text{over }\mathbf Q[\lambda],
\]

and similarly for `Y`.  Its specialization at `lambda=1` is the border map
audited in Note 1345, while `lambda=0` is the central-wall degeneration.

For `L=1`, deleting zero rows gives the explicit `X` presentation

\[
 M_1^X(\lambda)=
 \begin{pmatrix}
 \lambda(\lambda-1)/2&0\\
 \lambda^2/2&-\lambda\\
 \lambda(\lambda-1)/2&0\\
 \lambda(6\lambda-7)/12&0
 \end{pmatrix}.
\]

The `Y` matrix is its reflected counterpart.

## 2. Fitting ideal and local length

Let `k=dim K_L`.  Since `M_L` has `k` columns, its `k x k` minors generate
the determinantal Fitting ideal `Fitt_(rank C_L-k)(coker M_L)`.  Over the PID
`Q[lambda]`, their gcd generates the same ideal after localizing at
`(lambda)`.  Its `lambda`-valuation is the length of the torsion part of the
localized cokernel; the whole cokernel also has a free part and does not have
finite length.

The exact results are

\[
\begin{array}{c|c|c|c|c}
L&\dim K_L&\text{active shape}&\text{Fitting generator}&
\operatorname{length}_{(\lambda)}(\text{torsion})\\ \hline
1&2&4\times2&\lambda^2&2\\
2&1&80\times1&\lambda&1.
\end{array}
\]

The same generators occur in the reflected `Y` chart.  Thus, for the two
small nonzero defects,

\[
 \boxed{\text{endpoint defect}=\text{local Fitting/torsion length}.}
\]

At `lambda=1`, both matrices have full column rank, recovering the border
births `2` and `1` in characteristic zero.

## 3. Scope

This is a characteristic-zero calculation: the Newton coefficients, kernel,
normalization, minors, and gcd are all computed over `Q[lambda]`.  The modular
charts of Note 1345 are used only to identify the intended coordinates and
to compare specializations; they are not used to infer the Fitting ideal.

For `L=5`, the audited modular specializations have kernel dimension three,
but this has not yet been lifted to an exact rational kernel.  Conditional
on that lift, the appropriate next computation is not enumeration of all
`3 x 3` minors, but Smith/Popov reduction over `Q[lambda]` after restricting
to the first two birth shells `(q=11,12)`.  The small models show exactly what
must be proved: the localized invariant factors should have total
`lambda`-valuation three, with no extra factor away from the central wall.

## 4. Verification

Run

```text
python tools/check-log-border-fitting-small-L.py
```

The checker constructs `A_L` directly over `Q`, computes its exact nullspace,
forms `M_L(lambda)`, enumerates all maximal minors for `L=1,2`, and computes
their gcd and local valuation symbolically.
