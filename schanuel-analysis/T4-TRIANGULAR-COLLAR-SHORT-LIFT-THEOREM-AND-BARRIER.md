# Triangular collar short-lift theorem and barrier

Date: 2026-11-28

## 1. Verdict

The triangular Hasse-prefix structure of a fixed global resolution is enough
to organize the combined attachment system recursively.  It is not enough
to produce uniformly short integral solutions.

Write the combined system at cutoff `n` as

```text
K_n w_n=r_n,                                         (1.1)
```

where `w_n` contains grammar parameters and the relative-DROC correction
`t_n`.  Literal prefix compatibility puts the next system in block form

```text
K_(n+1)=[K_n  0],       r_(n+1)=[r_n],
        [B_n  C_n]                 [d_n].            (1.2)
```

If an old solution is retained literally, the new collar equation is

```text
C_n y_n=d_n-B_n w_n.                                 (1.3)
```

Thus a short prefix-compatible solution follows from a short integral
section of `C_n` on the actual residual lattice, together with a bound on
the cumulative gains in (1.3).  Neither lower triangularity, stable Smith
factors, nor solvability modulo three supplies that metric section.

There is a sharp bounded-entry counterexample.  The lower bidiagonal systems

```text
x_0=1,
x_j-2x_(j-1)=1                                      (1.4)
```

have literal prefixes, coefficients at most two, determinant one and only
unit Smith factors, but their unique solutions are

```text
x_j=2^(j+1)-1.                                      (1.5)
```

The same recurrence embeds in an owner-three relative-DROC endpoint with
`D_n=3I`, `D_n z=3E`, bounded endpoint coefficients and automatic mod-three
divisibility.  Its forced correction still has height `2^n-1`.  Therefore
fixed global resolution data alone cannot close the short-attachment gate.

For the existing repaired folded direct-B3 attachment there is also an exact
all-window height witness, not merely a finite trend:

```text
max |t_q| >= 36*3^q.                                 (1.6)
```

This rules out a cutoff-independent bound for that attachment.  Its
logarithmic cost is only `q log 3+O(1)`, so (1.6) is not automatically fatal
to a subcritical Roy budget; that depends on the active growth schedule.
The packet remains analytically rank deficient for the separate reason
already audited.

```text
TRIANGULAR PREFIX IMPLIES UNIFORM SHORT LIFT           FALSE
UNIT SMITH COLLAR IMPLIES UNIFORM SHORT LIFT          FALSE
SHORT COLLAR SECTION PLUS CUMULATIVE BUDGET           SUFFICIENT
MOD-3 HENSEL SOLVABILITY CONTROLS INTEGER HEIGHT      FALSE
DIRECT B3 CORRECTION LOWER BOUND                      36*3^q
FIXED GLOBAL RESOLUTION CLOSES SHORT ATTACHMENT       FALSE
ARBITRARY-WINDOW ACTUAL SHORT ATTACHMENT              OPEN
SCHANUEL PROVED                                       FALSE
```

## 2. Exact recursive criterion

Let

```text
rho_n=d_n-B_n w_n.                                   (2.1)
```

For literal retention of the old coefficients, extension exists if and only
if

```text
rho_n in Col_Z(C_n).                                 (2.2)
```

Define the residual-specific lifting cost

```text
mu_n(rho)=min{||y||_infinity:C_n y=rho, y integral}. (2.3)
```

Then the exact least height among prefix-retaining extensions of `w_n` is

```text
max(||w_n||_infinity,mu_n(rho_n)).                   (2.4)
```

If old coefficients may change inside the old solution lattice, put
`L_n=ker_Z(K_n)`.  The exact collar map is

```text
Psi_n:L_n direct_sum Z^(new variables) -> Z^(new equations),
Psi_n(v,y)=B_n v+C_n y.                              (2.5)
```

An extension exists if and only if `rho_n` belongs to `im(Psi_n)`, and its
least change is the shortest preimage of `rho_n`.  This is the recursive
form of the combined Smith/Hermite criterion.  It also shows why recomputing
an arbitrary HNF solution independently at every cutoff can destroy prefix
compatibility.

### Short-section sufficient theorem

Suppose for each collar there is an explicit integral section `R_n` on a
lattice containing every actual residual, with

```text
C_n R_n rho=rho,
||R_n rho||_infinity<=kappa_n ||rho||_infinity.      (2.6)
```

Let

```text
beta_n=||B_n||_(infinity -> infinity),
delta_n=||d_n||_infinity,
H_n=||w_n||_infinity.                               (2.7)
```

Choosing `y_n=R_n rho_n` gives the rigorous recurrence

```text
H_(n+1)<=max(H_n,kappa_n(delta_n+beta_n H_n)).       (2.8)
```

Consequently

```text
log(1+H_N)
 <=log(1+H_0)
   +sum_(n<N) log(1+kappa_n(1+beta_n+delta_n)).      (2.9)
```

The deliberately coarse bound (2.9) is sufficient for budgeting.  A
subcritical attachment follows if its right side is `o(N^u)`.  A uniformly
bounded attachment follows under the stronger condition that the recurrence
(2.8) stays bounded.  This theorem isolates exactly the extra supplier that
the fixed global resolution does not provide: short integral sections in
the actual production-collar coordinates.

If `C_n` is a signed coordinate projection, one may take `kappa_n=1`.  If
the residual is eventually zero, no new correction is needed.  The checked
literal six-total-row candidate has this latter behavior after window one,
although its target rows are still not typed as Roy rows.

## 3. Smith stability does not control height

Unit Smith factors prove that every integral residual has an integral lift.
They do not bound a lift in the displayed metric.  System (1.4) has a
unimodular coefficient matrix at every cutoff, yet the inverse contains
powers of two.  Thus even the strongest possible Smith stability is weaker
than (2.6).

More generally, a Smith reduction

```text
U_n C_n V_n=diag(s_1,...,s_r)                       (3.1)
```

separates divisibility from metric cost.  The invariant factors decide
whether `rho_n` is liftable, while the norms of `U_n`, `V_n` and division by
the `s_i` control the displayed integral solution.  Stable `s_i` with
uncontrolled transformation matrices do not imply a stable `kappa_n`.

The once-paid Smith theorems elsewhere in the project succeed precisely
when they also emit fixed-height Toeplitz elimination operators.  The
invariant factors alone would not suffice for the present attachment.

## 4. Why mod-three Hensel lifting is insufficient

The relative-DROC collar equation first asks for

```text
(h-lambda)A_n=0 mod 3.                               (4.1)
```

If the collar Jacobian with respect to new grammar variables is surjective
over `F_3`, a residue correction with representatives in `{-1,0,1}` exists.
This proves the mod-three part of arithmetic feasibility.

There is no growing `3^k` precision tower here, so ordinary Hensel iteration
does not add a height theorem.  One must still lift the residue correction
through the exact integer grammar equations and then form

```text
t=(h-lambda)D^+/3.                                  (4.2)
```

The owner-three model obtained by taking `D^+=3I` and imposing (1.4) on the
row coefficients has automatic congruence in every collar.  Nevertheless
its unique exact row and correction have height `2^n-1`.  Small residue
representatives therefore do not control either the exact grammar lift or
the quotient in (4.2).

A useful Hensel-style theorem would need an additional short section of the
reduction map

```text
ker_Z(G_n) -> ker_F3(G_n mod 3),                     (4.3)
```

compatible with the owner equation and the old prefix.  That is again a
metric lattice statement of the form (2.6), not a consequence of mod-three
rank.

## 5. Exact direct-B3 lower bound

Consider the source label

```text
(s,m,k)=(q,1,0)                                     (5.1)
```

and the returned conormal role of coefficient `9`.  At node `U=3`, colour
zero, the six folded B3 rows are exactly

```text
3^q*(1,3,6,9,18,36).                                (5.2)
```

For the normalized repaired row

```text
q_*=(0,2,-3,0,-2,1),                                (5.3)
```

its pairing with (5.2) is `-12*3^q`.  Tensoring with the role coefficient
`9` and dividing by the owner `3` gives the correction coordinate

```text
-36*3^q.                                            (5.4)
```

This proves (1.6) for every window containing the label (5.1).  No sampling
argument is used.  The earlier finite equality
`max|t_q|=36*3^q` for `q=0,...,4` is consistent with this universal lower
bound, but equality for every `q` is not needed here.

At an active schedule `q=q(N)`, the unavoidable logarithmic cost of this
particular attachment is at least

```text
q(N) log 3+O(1).                                    (5.5)
```

It is subcritical only when this quantity is `o(N^u)`.  This is a precise
budget condition, not a proof that the direct-B3 attachment succeeds: its
analytic rank defect remains.

## 6. Consequence for fixed global resolution

Hasse prolongation supplies:

```text
literal lower-triangular prefixes;
square-zero at every order;
fixed relation support padding;
subcritical heights for the displayed relation matrices;
a primitive lowest-jet relation owner.
```

It does not supply a short right inverse for the mixed grammar/production
collar map `Psi_n`.  The off-diagonal Hasse blocks and the production
Spencer collar enter `B_n`; the mod-three and new-variable equations enter
`C_n`.  Their Smith divisibility and metric inverse norms must be audited on
the same actual attachment.

Therefore the strongest justified route is conditional but fully
quantitative:

```text
1. emit the actual block matrices B_n,C_n from the typed comparison;
2. prove residual membership in Col_Z(C_n) or im(Psi_n);
3. construct explicit integral sections R_n;
4. insert their norms into (2.8)--(2.9);
5. separately prove the Roy packet rank and smallness.
```

Without steps 1--4, triangularity cannot be promoted to a uniform short
solution theorem.  No arbitrary-window actual attachment or Schanuel proof
is claimed.

## 7. Exact checker

Run

```powershell
python computations/check_t4_triangular_collar_short_lift_theorem_and_barrier.py
```

The checker verifies the bounded-entry unit-Smith recurrence, embeds it in
a bounded owner-three endpoint with automatic mod-three divisibility, and
checks the direct-B3 all-window coordinate formula through symbolic label
evaluation.  It uses only matrices of order at most twelve.
