# The centered Hahn--Jacobi spectral operator

## 1. Why unreduced monomials are insufficient

The frequency evaluation algebra is

```text
A_L=Q[X]/(Pi_L(X)),
Pi_L(X)=product_(s=-L)^L (X-s).                  (1.1)
```

Terminal radial orders are much larger than `2L`, so powers `X^m` with
`m>2L` cannot be treated as new monomials.  They must be reduced by
`Pi_L(X)=0`.  This finite spectral recurrence is essential.

The script `analyze-newton-staircase.py` deliberately omits this reduction
and tests only the unreduced Newton-leading graph.  Its maximum matching
sizes are

| `L` | square size | unreduced matching |
|---:|---:|---:|
| 1 | 36 | 28 |
| 2 | 225 | 100 |
| 3 | 784 | 218 |
| 4 | 2025 | 382 |
| 5 | 4356 | 592 |

Thus no proof based only on distinct leading monomials can work, even for
`L=1`.  The missing edges are precisely the Cayley--Hamilton aliases of
higher powers in (1.1).

## 2. The exact Jacobi matrix

Give `A_L` the positive inner product

```text
<f,g>=sum_(s=-L)^L f(s)g(s).                    (2.1)
```

Let `p_n` be the monic orthogonal polynomials for this measure, with
`p_0=1` and `p_1=X`.

### THEOREM 2.1 -- CENTERED-HAHN-RECURRENCE

Put `N=2L`.  For `1<=n<=N`,

```text
X p_n(X)=p_(n+1)(X)+beta_n p_(n-1)(X),          (2.2)
beta_n=n^2((N+1)^2-n^2)/(4(4n^2-1)).            (2.3)
```

Every `beta_n` is positive, and

```text
p_(N+1)(X)=Pi_L(X).                              (2.4)
```

### Proof

Translate the Hahn polynomials `Q_n(x;0,0,N)` from the nodes
`0,...,N` to the centered nodes `-L,...,L`, and make them monic.  The Hahn
three-term recurrence gives (2.2)--(2.3).  Symmetry of the centered measure
removes the diagonal coefficient.  The degree-`N+1` monic polynomial that
vanishes at every support point is (2.4).  The exact checker
`check-centered-hahn-jacobi.py` independently verifies orthogonality,
the recurrence, and (2.4).

In the orthonormal basis, multiplication by `X` is therefore the symmetric
irreducible Jacobi matrix with off-diagonal entries `sqrt(beta_n)`.  Its
spectrum is the simple set `{-L,...,L}`.

## 3. Tensor spectral model and parity

The two-frequency algebra is

```text
A_L tensor A_L.                                  (3.1)
```

Multiplication by the two coordinates is represented by the commuting
operators

```text
J_X=J tensor I,       J_Y=I tensor J.            (3.2)
```

Since `p_n(-X)=(-1)^n p_n(X)`, simultaneous grid reflection is diagonal in
the tensor basis `p_u tensor p_v`, with sign `(-1)^(u+v)`.  This is the same
even/odd decomposition obtained from the Krawtchouk involution in notes
99--105.

Powers of `J_X` and `J_Y` are weighted path matrices on a finite path graph;
all edge weights are positive.  The boundary reflection at degree `2L` is
automatically encoded by `p_(2L+1)=0` in the quotient.  Hence the exact
terminal coefficients after the amplitude Newton transform are finite
positive-weight path sums, including the high-order fold-back that the
unreduced monomial model missed.

## 4. Refined saturation target

### REFINED TARGET JACOBI-PATH-STAIRCASE-REGULARITY

Express the two centered parity blocks in the tensor Hahn basis and filter
the amplitude columns by Newton depth `r`.  Prove that the selected central
rows and terminal quota comb admit a nonintersecting path-family expansion
with at least one family and no sign cancellation.

The Jacobi weights are strictly positive, the parity boundary is diagonal,
and all finite-box recurrences are now internal to the path graph.  What
remains is the compatibility of the shared radial staircase with the
source amplitude shifts.  This formulation contains the complete finite
spectral recurrence and supersedes the unreduced lower-set shelling proposed
at the end of note 105.

Note 107 proves the exact positive entry formula and reduces this target
further to `COUPLED-HAHN-LGV-ORDERING`.

Universal positive-weight LGV regularity is false by note 109.  For the
actual Hahn weights, notes 110--116 replace it by the special even-jet
sign-regularity and amplitude--Ferrers unitriangularity targets.
