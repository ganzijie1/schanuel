# Phase-anchored tools for the integer-height inequality

Date: 2026-11-28

## 0. Revised target

The two-confluent-minor theorem proves that the phase-blind IJCS, Euclidean
rank-one gap, hereditary all-rank slope, and global covering-radius targets
are false at the required `o(s^2)` scale.  Their conditional implications
remain valid, but their premises cannot be used to prove the endpoint height.

The surviving integral problem is the single inhomogeneous coset

```text
dist(delta_s,Lambda_s),
delta_s=P_s c_0,
Lambda_s=ker_Z A_s.
```

Equivalently it is the grade-one coefficient of the augmented Jacobi theta
series, or the phase-weighted dual sum

```text
sum_(xi in Lambda_s^*)
 exp(-pi ||xi||^2/t) exp(2 pi i <xi,delta_s>).
```

Any useful theorem must retain the endpoint character.  Taking absolute
values returns to the disproved global route.

## 1. First-priority branches

### 1.1 Jacobi forms with lattice index and theta series with characteristics

This is the closest exact language because endpoint multiplier `d` is already
the Jacobi grading, and grade one is precisely the required affine fiber.
Taylor expansion can turn a lattice-index Jacobi form into finitely many
modular-form components while retaining the characteristic.

Useful starting point:

- X.-J. Zhu, *Taylor expansions of Jacobi forms and linear relations among
  theta series*, https://arxiv.org/abs/2204.08262.

Missing theorem to extract or invent:

```text
ANCHORED_JACOBI_COEFFICIENT_LOWER_BOUND:
the grade-one coefficient has Gaussian mass exceeding the explicit
packing tail at some t and R=exp(o(s^2)).
```

Ordinary modularity alone is insufficient: it relates scales but does not
prevent cancellation in one prescribed characteristic.

### 1.2 Finite quadratic modules and Weil representations

The endpoint character has exact finite order

```text
q_s=min {q>=1:q A_s^t(A_s A_s^t)^(-1)b_s integral}.
```

For `s=2,3,4,5`, the exact orders are `5`, `1023`,
`138842996452314994`, and
`74188849629404855532105452864567274534240`.  The phase layers therefore
cannot be treated as a bounded-index perturbation.  The natural finite object
is the discriminant/character module carrying all `q_s` phase components at
once; Poisson summation becomes a finite Fourier or Weil transformation.

Useful starting point:

- F. Stromberg, *Weil representations associated to finite quadratic
  modules*, https://arxiv.org/abs/1108.0202.

Missing theorem:

```text
PHASE_LAYER_EQUILIBRATION_OR_BIAS:
control the short-vector Gaussian masses in the q_s character layers well
enough to lower-bound the one endpoint component after finite Fourier
transform.
```

The required assertion may be a bias theorem rather than equidistribution:
the endpoint phase can exploit systematic reinforcement caused by the
confluent matrix.

### 1.3 Shifted discrete Gaussians and exact CVP

The endpoint problem is a genuine shifted-lattice Gaussian/CVP problem, not
SVP.  Results for sampling `Lambda-delta` at low Gaussian parameter contain
the right clustering and coset geometry, even though their algorithmic
complexity bounds do not by themselves prove a subcritical height.

Useful starting points:

- D. Aggarwal, D. Dadush and N. Stephens-Davidowitz, *Solving the Closest
  Vector Problem in `2^n` Time: The Discrete Gaussian Strikes Again!*,
  https://arxiv.org/abs/1504.01995.
- K.-M. Chung, D. Dadush, F.-H. Liu and C. Peikert, *On the Lattice
  Smoothing Parameter Problem*, https://arxiv.org/abs/1412.7979.

Missing theorem:

```text
STRUCTURED_SHIFTED_GAUSSIAN_CLUSTERING:
for the confluent jet kernel and the specific delta_s, the relevant cluster
containing delta_s has radius exp(o(s^2)), even though the worst coset does
not.
```

The smoothing parameter is only diagnostic here.  A proof based on
`rho(Lambda^*\{0})<epsilon` after absolute values is ruled out by the
minor-ratio no-go.

### 1.4 Theta invariants, Bost slopes, and thermodynamic formalism

Bost's theta invariants are still useful after the pivot, but only in a
relative or characteristic-refined form.  They organize Gaussian mass,
successive minima, covering, and arithmetic slopes in one formalism.

Useful starting point:

- J.-B. Bost, *Euclidean lattices, theta invariants, and thermodynamic
  formalism*, https://arxiv.org/abs/1909.04992.

The needed refinement is not another upper bound on total `h_theta^0`.
It is a relative free-energy estimate between grade one and grade zero:

```text
log([zeta]J_s)-log([zeta^0]J_s)
 >= -exp(o(s^2)) in the radius-sensitive normalization.
```

This is the most plausible place for a new "anchored theta slope" invariant:
retain the quotient generator and its character through tensor, exterior,
and exact-sequence operations.

## 2. Second-priority branches

### 2.1 Gaussian tail transference and packing

Banaszczyk-style transference and generalized Gaussian tail bounds give the
correct shell estimates once a signed phase lower bound is available.

- D. Aggarwal and N. Stephens-Davidowitz, *An improved constant in
  Banaszczyk's transference theorem*, https://arxiv.org/abs/1907.09020.
- S. D. Miller and N. Stephens-Davidowitz, *Kissing numbers and transference
  theorems from generalized tail bounds*, https://arxiv.org/abs/1802.05708.

They are supporting tools, not the source of endpoint phase information.
Their phase-blind forms cannot repair the no-go.

### 2.2 Harmonic analysis on the phase quotient

The exact character map

```text
alpha_s:Lambda_s^* -> (1/q_s)Z/Z
```

turns the problem into a finite Fourier coefficient of a Gaussian-weighted
measure.  Large sieve, uncertainty principles, additive-energy bounds, and
Littlewood--Offord anti-concentration are relevant only if they exploit the
special confluent image of short dual vectors.  A generic bound loses at
least the square root of the enormous phase order and is unlikely to close
the budget.

The useful theorem must be structured:

```text
SHORT_PHASE_ENERGY_BOUND:
the Gaussian mass of short dual vectors cannot concentrate in a pattern
whose Fourier coefficient at delta_s nearly cancels the zero term.
```

### 2.3 Confluent potential theory and derivative Christoffel kernels

This remains the first-priority branch for the real CDR summand
`||c_*||`, but it does not solve the affine phase.  The correct division of
labor is:

```text
confluent Christoffel/Remez  -> minimum real solution c_*,
anchored theta/CVP          -> integral displacement delta_s+Lambda_s.
```

Confusing the two recreates either a purely real theorem without integrality
or a worst-coset lattice theorem that is false.

## 3. Separate mixed-analytic gate

For the later Roy consumer there is an exact bidisc model

```text
F(z,w)=P(x+z+w,y exp(z+3w)),
partial_z^a partial_w^b F(0,0)=D^a D_3^bP(x,y).
```

Roy controls only `w=0`.  Existing height continuation is too narrow, and
ordinary polynomial reselection supplies transverse depth exponent `<1/10`
against the required `3/5`.  Elementary budgets leave the precise possible
tube window

```text
rho_N=exp(-N^(gamma+o(1))),       3/20<=gamma<3/4.
```

Thus several-complex-variable propagation, quantitative unique continuation,
and anisotropic plurisubharmonic methods are worth searching only for a
same-polynomial theorem in this shrinking window.  Any theorem that changes
the polynomial, controls only finitely many tangential jets, or pays the full
coefficient height does not meet the consumer contract.

## 4. Current ranked program

1. Express the endpoint phase quotient as a finite quadratic module and
   compute its local `p`-primary decomposition.
2. Decompose the anchored theta coefficient into vector-valued theta
   components under the Weil representation.
3. Prove either a structured phase-bias estimate or a relative grade-one
   theta lower bound; do not take absolute values before the endpoint
   character is used.
4. Combine that lower bound with the existing packing-tail criterion to
   obtain `dist(delta_s,Lambda_s)=exp(o(s^2))`.
5. In parallel, search for a same-object shrinking-tube theorem in the exact
   exponent window `[3/20,3/4)`.

No paper cited here currently proves the needed endpoint estimate, and no
Schanuel proof follows at this stage.
