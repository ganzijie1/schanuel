# 766. The proved cusp chamber is too narrow for the global packet

Note 760 proves a uniform polynomial zero-free chamber.  That closes the
local sign/nonvanishing problem, but it does not yet make the global
interpolation packet feasible.  Combining its exponent with the Hilbert
ledger of Note 750 gives a sharp compatibility obstruction.

## 1. Population and one-jet inequalities

Let the complete Ferrers/auxiliary degree be `D`.  The number of columns is
`M=Theta(D^2)`.  Write the available cusp width as

```text
epsilon_D=D^(-A).                                             (1.1)
```

A packet of reduced rational times of height at most `H` requires

```text
epsilon_D H >> log H.                                        (1.2)
```

The ambient coefficient space has dimension `Theta(D^3)`, while Note 750
charges

```text
O(epsilon_D^2 H^4 D L)                                       (1.3)
```

conditions for trajectory multiplicity `L`.  Even `L>=1` therefore requires

```text
H << D^(1/2) epsilon_D^(-1/2).                                (1.4)
```

Combining (1.2)--(1.4), and ignoring only logarithmic margins, gives the
necessary condition

```text
epsilon_D >> D^(-1).                                         (1.5)
```

Equivalently, if `H=D^B`, one needs

```text
A<B<(A+1)/2,                                                  (1.6)
```

which has a solution only when `A<1`.

There is also a simpler single-node obstruction.  Every positive reduced
fraction `m/n<epsilon_D` has `m>=1`, hence

```text
mn>=n>epsilon_D^(-1).                                        (1.7)
```

One order of vanishing on that one degree-`mn` curve already costs
`Omega(D/epsilon_D)` conditions.  Comparing with `Theta(D^3)` coefficients
requires

```text
epsilon_D >> D^(-2)                                          (1.8)
```

up to constants.  Thus `D^(-8)` is too narrow even before asking for an
asymptotic packet; the packet strengthens the necessary exponent from two to
one.

## 2. Consequence for Note 760

Note 760 proves

```text
epsilon_D >= c M^(-4)=Theta(D^(-8)).                          (2.1)
```

Thus its guaranteed chamber has `A=8`, which is incompatible with (1.6).
Even the sharper conjectural `D^(-4)` scale suggested by the first cusp
correction remains incompatible.  In terms of `M`, feasibility needs a
radius at least of order

```text
M^(-1/2+delta)                                                (2.2)
```

for some fixed `delta>0`, up to logarithms.  The proved `M^(-4)` bound is a
local ECT theorem, not yet a usable global packet theorem.

This conclusion assumes, as in the current construction, that the Ferrers
degree and the auxiliary degree are comparable.  Decoupling them would need
a new terminal map retaining `Theta(D^3)` Hilbert rank with a much smaller
Ferrers degree; no such map is presently available.

## 3. Radius feasibility still does not cross the square wall

Suppose hypothetically that (1.5) were achieved.  The total selected
multiplicity in Note 750 is

```text
Z=N_epsilon(H)L << D^2/(epsilon_D H^2).                       (3.1)
```

Population (1.2) implies `H` is at least
`epsilon_D^(-1) log H`, so

```text
Z << D^2 epsilon_D/(log H)^2=o(D^2).                          (3.2)
```

Even crediting a Taylor gain `log(1/epsilon_D)` per selected zero gives only

```text
Z log(1/epsilon_D)=o(D^2).                                    (3.3)
```

Therefore ECT plus the Hilbert count does not by itself produce the strict
exponent needed at the Philippon wall.

## 4. The missing relative determinant inequality

Let `Delta_D^+` be the selected positive-branch Hermite determinant after
the individual Kummer projector, discriminant, denominator, and ordinary
Vandermonde factors have been accounted for.  An archimedean-only completion
would need an inequality of the form

```text
-log|Delta_D^+|
 >= sum_(sigma != +) log^+|sigma Delta_D|
    +log den(Delta_D)+eta D^2,                                (4.1)
```

with one fixed `eta>0`.

Note 760 proves only `Q_Lambda(s)=1+O(M^4s)`.  On a fixed subdisk of its
certified chamber, `Q_Lambda` is bounded above and below by absolute
constants.  Hence the normalized deformation contributes `O(1)` to the log
determinant, not the `-eta D^2` surplus in (4.1).  The explicit cusp-leading
confluent Vandermonde is already part of the ordinary height/denominator
ledger and cannot be counted again as branch-selective smallness.

## Status

- `THEOREM`: the population and one-jet constraints force (1.5).
- `BARRIER`: the proved `D^(-8)` chamber cannot support the current complete
  triangle construction with `L>=1`: it fails even the single-node condition
  (1.8), while a packet requires the stronger (1.5).
- `BARRIER`: improving the radius to feasibility is necessary but not
  sufficient; ECT/Hilbert counting supplies only `o(D^2)` analytic gain.
- `TARGET`: either build a sparse terminal retaining cubic Hilbert rank with a
  much wider positive-real chamber, or prove the branch-selective relative
  determinant estimate (4.1), or return to a finite-place primitive-content
  mechanism.  A complex zero-free disk is stronger than necessary: the next
  analytic target should be a one-sided sign bound for real positive `s`,
  which need not be limited by the `D^(-2)`-scale complex roots observed in
  Note 753.
