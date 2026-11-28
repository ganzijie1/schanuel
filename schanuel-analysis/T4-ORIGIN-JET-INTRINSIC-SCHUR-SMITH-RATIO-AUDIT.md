# Origin-jet intrinsic Schur--Smith ratio audit

Date: 2026-11-28

## 0. Verdict

For the literal ordinary-coefficient origin-jet matrix

```text
J_s[k,(i,j)]=(k)_i j^(k-i),
0<=i<=A, 0<=j<=B, 0<=k<s,
n=(A+1)(B+1),
```

put

```text
Delta_s=gcd of the s by s minors of J_s,
G_s=J_s J_s^t,
H_s=det(G_s)/Delta_s^2.                              (0.1)
```

Then `H_s` is a positive integer: it is the squared Euclidean norm of the
primitive Pluecker vector of the saturated row lattice of `J_s`.  The
intrinsic adjacent determinant ratio is exactly

```text
R_(T,q)^2
 =[Delta_(T+q)/Delta_T]^2 det(G_T)/det(G_(T+q))
 =H_T/H_(T+q).                                      (0.2)
```

This gives a sharper target than separate Smith and Gram estimates.  In
particular, the following low-rate monotonicity statement would close this
determinant-line gate with no height loss:

```text
LowRateHermitePlueckerMonotonicity:
  H_(s+1)>=H_s for T<=s<T+q.                        (0.3)
```

Indeed, (0.2) would then give `R_(T,q)<=1`.  More generally the energy
envelope

```text
log H_T-log H_(T+q)
 <=O((T^2/n) polylog n)                             (0.4)
```

is sufficient, since in the active rectangle

```text
A=N^(6/5+o(1)),  B,q=N^(3/5+o(1)),
T=N^(27/20+o(1)), n=N^(9/5+o(1)),
T^2/n=N^(9/10+o(1)).                                (0.5)
```

Neither (0.3) nor (0.4) is proved here.  Exact computations support (0.3)
well inside the low-rate range and show that it eventually fails near the
square end of a finite packet.  Thus monotonicity cannot be asserted for all
`s<n`; an active proof must use `T/n=N^(-9/20+o(1))` quantitatively.

Even a proof of (0.3) would concern only the complete quotient determinant
`det(F_T/F_(T+q))` with its orthogonal quotient metric.  It would not bound
the marked discriminant classes `delta_s`, produce individually short
plateau-end seeds, or identify the quotient determinant with a Roy-small
marked subspace.  Those vector-level consumers still require the separate
extension/ownership bridge.

The standard balanced confluent-Vandermonde residue inverse does not prove
the needed estimate.  If `b=B+1`, `m b=s+1`, and one retains exactly the
Hermite data of orders `<m` at the nodes `0,...,B`, its coefficient-extraction
kernel has highest-derivative coordinates in the fixed ratios

```text
|w_(j,m-1)/w_(0,m-1)|=binom(B,j)^m.                 (0.6)
```

Consequently every nonzero integral normalization of that square residue
kernel has

```text
log ||w|| >=m log binom(B,floor(B/2))
            =s log 2-O((s/B)log B+B).               (0.7)
```

At the active scales this has power `27/20`, not at most `1`.  This is a
rigorous obstruction to the square residue/Hermite-inverse implementation,
not to the full redundant ratio: the actual box has `A+1` derivative
coordinates at every node while `m~T/B=N^(3/4+o(1))` and
`A/m=N^(9/20+o(1))`.  The unused derivative redundancy is exactly what a
proof of (0.3) or (0.4) must exploit.

```text
INTRINSIC_RATIO_EQUALS_PRIMITIVE_PLUECKER_ENERGY_DROP: PROVED
SCHUR_SMITH_DIRECTION_IN_FORMULA_0_2:                 VERIFIED
LOW_RATE_MONOTONICITY_WOULD_GIVE_R_AT_MOST_ONE:        PROVED
ACTIVE_T_SQUARED_OVER_N_EXPONENT:                      9/10
BALANCED_SQUARE_RESIDUE_LOG_NORM_EXPONENT:             27/20
SQUARE_RESIDUE_KERNEL_CLOSES_ACTIVE_RATIO:             FALSE
LOW_RATE_HERMITE_PLUECKER_MONOTONICITY:                 OPEN
ACTIVE_INTRINSIC_SCHUR_SMITH_BOUND:                     OPEN
IMPLIES_SHORT_MARKED_PLATEAU_SEEDS:                     FALSE
SCHANUEL_PROVED:                                        FALSE
```

## 1. Primitive Pluecker energy and the direction of the ratio

By Cauchy--Binet,

```text
det(G_s)=sum_(|I|=s) det(J_s[:,I])^2.                (1.1)
```

Division of all maximal minors by their gcd `Delta_s` gives the primitive
Pluecker coordinates of the saturated row lattice

```text
L_s=Q-row(J_s) intersect Z^n.
```

Therefore

```text
H_s=sum_(|I|=s)(det(J_s[:,I])/Delta_s)^2            (1.2)
```

is a positive integer and `covol(L_s)=sqrt(H_s)`.  The orthogonal-complement
identity gives the same covolume for `F_s=ker_Z J_s`.  Hence

```text
covol(F_T/F_(T+q))
 =covol(F_T)/covol(F_(T+q))
 =sqrt(H_T/H_(T+q)),                                (1.3)
```

which proves (0.2).  Notice the direction: growth of primitive row Pluecker
energy makes the kernel quotient smaller.  Reversing this quotient would
turn a potentially helpful redundancy gain into a false loss.

For one step, Schur complementation gives

```text
H_(s+1)/H_s=kappa_s/g_s^2,
R_(s,1)=g_s/sqrt(kappa_s),                           (1.4)
```

where `g_s=Delta_(s+1)/Delta_s`.  Thus (0.3) is exactly the structured
Christoffel inequality `kappa_s>=g_s^2`; it is not a consequence of
integrality for arbitrary primitive flags.

## 2. Why the full-box problem is an orthogonal-polynomial problem

For a real polynomial `p(x)=sum_(k<=s)c_k x^k`, its row combination is

```text
(p^(i)(j))_(0<=i<=A,0<=j<=B).                       (2.1)
```

Therefore `kappa_s` is the squared minimum of the Hermite--Sobolev norm

```text
||p||_(A,B)^2=sum_(j=0)^B sum_(i=0)^A |p^(i)(j)|^2 (2.2)
```

among monic degree-`s` polynomials.  Smith saturation says that `1/g_s` is
the leading coefficient step of the corresponding integral Hermite-value
lattice.  Equation (1.4) is consequently the norm growth of the primitive
integer-valued orthogonal-polynomial flag.

This interpretation explains both parts of the evidence.  At low rate the
large number `n-s` of unused Hermite coordinates should force energy growth.
Near `s=n`, complementary-lattice duality forces the complete primitive
energy back to `H_n=1`, so global monotonicity is impossible.  The required
theorem is a low-rate statement, not a formal property of determinantal
divisors or orthogonal polynomials.

The existing arithmetic-factorial literature identifies characteristic
leading-coefficient ideals via `p`-orderings for ordinary value sets.  It
does not, without an additional argument, supply the Archimedean Sobolev
energy comparison (0.3) for repeated derivative data.  Likewise, standard
Sobolev orthogonal-polynomial existence and Arnoldi stability results do not
control the primitive Smith normalization `g_s`.

## 3. Exact square residue-kernel barrier

Take the balanced square subsystem with multiplicity `m` at each of the
`b=B+1` nodes and put

```text
Omega(x)=product_(j=0)^B (x-j)^m,  deg Omega=mb=s+1.
```

For `deg p<=s`, the coefficient of `x^s` is the sum of the finite residues
of `p/Omega`.  Writing `y=x-j` gives

```text
1/Omega(x)
 =y^(-m) product_(k!=j)(j-k+y)^(-m).                (3.1)
```

The coefficient multiplying `p^(m-1)(j)` in the residue is

```text
w_(j,m-1)
 =1/((m-1)! product_(k!=j)(j-k)^m).                 (3.2)
```

Since

```text
|product_(k!=j)(j-k)|=j!(B-j)!,                    (3.3)
```

division by the edge coordinate gives (0.6).  In any scalar normalization
whose coordinates are integral, the nonzero edge coordinate has absolute
value at least one.  The central highest-derivative coordinate therefore
has absolute value at least `binom(B,floor(B/2))^m`, proving the first
inequality in (0.7).  Stirling's formula proves the second.

This lower bound concerns the unique coefficient-extraction vector on the
square subsystem.  Adding the remaining derivative columns changes the
minimum-norm representer and can reduce its norm.  Therefore (0.7) forbids
only the boundary-box/residue proof that discards redundancy; it is not a
lower bound for the literal full-box `R_(T,q)`.

## 4. Exact finite evidence and its scope

The checker computes `H_s` over the integers, never through floating-point
singular values.  In the audited packets, every one-step ratio is
nonpositive in logarithmic scale through the displayed low-rate range:

```text
(A,B,n)=(2,3,12): H_(s+1)>=H_s for 0<=s<6,
(A,B,n)=(3,4,20): H_(s+1)>=H_s for 0<=s<10,
(A,B,n)=(4,4,25): H_(s+1)>=H_s for 0<=s<12.
```

The same exact computation finds the first decreases at `s=8,14,17`,
respectively, i.e. at rates approximately `.667,.700,.680`.  These numbers
are evidence only; they do not establish a universal threshold.  They do
rule out extrapolating (0.3) to the complete flag and they support targeting
a theorem uniform only when `s/n` tends to zero.

The most useful next theorem interface is therefore one of:

```text
HermitePlueckerLowRateGrowth:
  H_(s+1)>=H_s whenever s<=epsilon_(A,B)n,
  with epsilon_(A,B)>>N^(-9/20);

HermitePlueckerEnergyDrop:
  max(0,log H_T-log H_(T+q))
    <=O((T^2/n)polylog n).                           (4.1)
```

The second is weaker and already sufficient at the active powers.  A proof
must compare the finite characteristic ideal and the Archimedean
Christoffel determinant on the same repeated-node Hermite code.  Bounding
either `Delta` or `det G` separately loses the cancellation visible in
(0.2).

## 5. References and reproduction

Relevant arithmetic background is M. Bhargava, *P-orderings and polynomial
functions on arbitrary subsets of Dedekind rings*, J. Reine Angew. Math.
490 (1997), 101--127, and M. Bhargava, *Generalized factorials and fixed
divisors over subsets of a Dedekind domain*, J. Number Theory 72 (1998),
67--75.  These references motivate the characteristic-ideal side; they are
not cited as proofs of (0.3) or (0.4).

Run

```powershell
python computations/check_t4_origin_jet_intrinsic_schur_smith_ratio.py
```

The checker verifies (0.2), (1.4), the exact finite monotonicity/failure
data, the binomial residue-coordinate ratio, and all active exponents.
