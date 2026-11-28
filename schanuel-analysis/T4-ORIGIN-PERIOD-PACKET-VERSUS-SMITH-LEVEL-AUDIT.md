# T4 origin period packet versus Smith-level audit

Date: 2026-11-27

## 0. Verdict

The origin Taylor packet of radius exponent `rho<3/4` does not repair the
`3/100` deficit in the multilevel Smith-quotient count.  The two uses of
"level" are different:

```text
imaginary period cells: z=2 pi i n,   exp(z)=1,
real geometric levels:  z=n log 3,    exp(z)=3^n.       (0.1)
```

All imaginary period cells read the one return polynomial

```text
q(Z)=R_1(P)=P(Z,1)
```

at different complex arguments.  They do not create return lattices
`R_(3^n)(K)`, new Smith characters, or independent finite quotient indices.
Thus replacing `s1=33/50` by `rho<3/4` in the bound
`log q_joint<=N^(u+2s1+o(1))` is invalid.

```text
ORIGIN_PERIOD_PACKET_RADIUS_EXPONENT:                EVERY rho<3/4
ORIGIN_PERIOD_PACKET_DISTINCT_EXPONENTIAL_LEVELS:    1
ORIGIN_PERIOD_PACKET_SMITH_OWNER:                    R_1(K)
REAL_GRID_DISTINCT_SMITH_OWNERS:                     R_(3^n)(K)
REPLACE_s1_BY_3/4_IN_JOINT_SMITH_INDEX:              INVALID
MULTILEVEL_SMITH_PIGEONHOLE_DEFICIT_3/100_REMOVED:   FALSE
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact factorization through one return lattice

Write

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,
F(z)=P(z,exp z),
q(Z)=P(Z,1).
```

For every integer `n`,

```text
F(2 pi i n)=P(2 pi i n,1)=q(2 pi i n).               (1.1)
```

For a finite cell set `I`, the complete packet factors as

```text
K --R_1--> L_1 subset Z[Z]_(<=A)
  --E_I--> C^I,
E_I(q)=(q(2 pi i n))_(n in I).                        (1.2)
```

Increasing `I` changes only the Archimedean evaluation map `E_I`.  The
finite owner remains the single lattice `L_1=R_1(K)`, with the one index

```text
[Z[Z]_(<=A):L_1].                                    (1.3)
```

There is no direct sum of independently owned return images and hence no
product over `n` of (1.3).  In particular, `2 pi i n` is not a rational or
integral coefficient specialization that defines a new finite Smith
quotient.

At real Roy nodes, by contrast,

```text
F(n log 3)=P(n log 3,3^n),                            (1.4)
```

so the algebraic return parameter genuinely changes from `c=3` to
`c=3^n`.  These are the owners used in the multilevel Smith analysis.  Their
available range remains the real Roy grid cutoff `n<=N^(s1+o(1))`; the
Taylor estimate on the imaginary axis does not enlarge it.

## 2. Why extra evaluation rows are not useless

The `rho<3/4` packet is still a genuine scalar-smallness improvement.  It
may support an Archimedean observability or interpolation theorem for the
single polynomial `q`.  But `L=N^(rho+o(1))` cells remain fewer than the
`A+1=N^(6/5+o(1))` coefficients, and the exact period-return projection says
that origin vanishing forces only `q(0)=0` over characteristic zero.

Any gain from the imaginary packet must therefore be charged as a theorem
about evaluation of the actual short integral `q`, such as a restricted
large-sieve, a transcendence measure, or a nonzero minor on the Roy short
space.  It cannot be credited as finite quotient density in the Poisson
formula.

## 3. Correct combined interface

The two packets can interact only through an additional theorem linking the
same selected polynomial across (1.1) and (1.4).  A valid statement would
have to provide an owned comparison

```text
ImaginaryRealReturnCorrelation:
  use the scalar-small values q(2 pi i n) to control nontrivial Smith
  characters of R_(3^m)(P), with every interpolation, period and height
  cost o(N^u).                                         (3.1)
```

No such comparison is currently known.  Without it, the quotient-aware
Waldschmidt largest-cell obstruction remains exactly the previously audited
`3/100` deficit.

## 4. Reproduction

Run:

```powershell
python computations/check_t4_origin_period_packet_vs_smith_level.py
```

The checker verifies the exponential parameters, the factorization through
one return polynomial, the active exponent comparison, and the report
contracts.

