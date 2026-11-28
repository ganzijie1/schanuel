# T2 kernel Sylvester formal and rational audit

Date: 2026-11-25

## 1. The three equations

In the constant `2+2+2+2` kernel flag, the remaining splitting problem is

```text
C_4(e)X_i(e)-X_i(e-2)C_i(e)=E_i(e),   i=1,2,3.      (1)
```

Here `C_4` is the fixed hyperbolic block, the three `C_i` are the
near-unipotent quotient blocks, and `E_i` are the exact extension blocks.
A rational solution of all three equations would produce a covariant
hyperbolic quotient.  Equation (1) is linear, but it is a rational
difference equation rather than a pointwise Sylvester equation.

Put `t=1/e`.  The shift is

```text
e -> e-2,       t -> t/(1-2t).                       (2)
```

This audit treats formal compatibility and rational summation separately.
It records the original finite computations.  The subsequent all-order
analysis in `T2-KERNEL-SYLVESTER-ALL-ORDER-THEOREM.md` proves full formal
existence and uniqueness and complete rational nonexistence, superseding the
open conclusions in Sections 4--6 below.

## 2. Truncated formal Laurent recurrence

Write

```text
X_i(t)=sum_n X_(i,n)t^n.                             (3)
```

The checker uses the Laurent window `-4<=n<=8`, expands the exact rational
blocks, and sets every coefficient of the residual from `t^-6` through
`t^4` equal to zero.  Each channel gives a consistent linear system of rank
`36` in `52` truncated unknowns.  After setting the remaining homogeneous
tail parameters to zero, one particular solution begins at `t^-1=e`.

For channel one, its coefficients through `t^4` are

```text
X_(1,-1)=[0 0; 1/12 0],
X_(1, 0)=[1/12 0; 0 1/6],
X_(1, 1)=[0 -1/6; 0 0],
X_(1, 2)=[1/18 0; 0 -1/6],
X_(1, 3)=[0 -1/18; 0 0],
X_(1, 4)=[-1/4 0; 0 0].                             (4)
```

For channel two,

```text
X_(2,-1)=[0 0; 1/2 0],
X_(2, 0)=[1/2 0; 0 -1],
X_(2, 1)=[0 1; 0 0],
X_(2, 2)=[1/3 0; 0 1/4],
X_(2, 3)=[0 -5/12; 0 0],
X_(2, 4)=[-2 0; 0 0].                               (5)
```

For channel three,

```text
X_(3,-1)=[0 0; 1/12 0],
X_(3, 0)=[1/12 0; 0 1/6],
X_(3, 1)=[0 -1/6; 0 0],
X_(3, 2)=[1/18 0; 0 -1/18],
X_(3, 3)=[0 1/18; 0 0],
X_(3, 4)=[-35/108 0; 0 0].                          (6)
```

Thus no compatibility obstruction occurs through the audited order, and the
natural formal splitting has polynomial leading size `O(e)`, rather than the
quadratic scalar shear attempted previously.

This is a **truncated formal particular solution**.  The sixteen free
truncated parameters include unconstrained tail and homogeneous data.  The
calculation does not prove recursion to every order, convergence, Gevrey
bounds, or rationality.

## 3. Finite rational-ansatz exclusion

Let `q_4` and `q_i` be the reduced common denominators of `C_4` and `C_i`.
An independent modular checker tests `X=P/q` for the seven denominators

```text
1,
q_4,
q_i,
q_4 q_i,
q_4(e+2),
q_i(e+2),
q_4(e)q_i(e)q_4(e+2)q_i(e+2).                       (7)
```

For every channel `i=1,2,3` and every numerator degree `0<=deg P<=6`, the
coefficient system has strictly smaller rank than its augmented system over
`F_1000003`.  The checker evaluates at the good integer points `6<=e<=41`
and performs exact incremental row reduction.

Therefore:

> No rational solution of (1) exists in any of the 147 audited classes
> `(channel, denominator in (7), numerator degree 0..6)`.

The count is `3*7*7=147`.  This is a rigorous finite ansatz exclusion: a
solution over `Q` in one of these fixed integral classes would reduce to a
consistent solution at the good prime.

It is not a universal rational nonexistence theorem.  A solution may use
higher numerator degree, higher shifted pole multiplicity, or poles outside
the seven candidates.  Conversely, truncated formal compatibility does not
imply that such a rational solution exists.

## 4. Superseded boundary

Sections 5--7 below record the earlier finite-stage status.  They are
superseded by `T2-KERNEL-SYLVESTER-ALL-ORDER-THEOREM.md`, which proves unique
all-order formal solvability, zero homogeneous formal Laurent space, and
complete nonexistence of rational solutions in all three channels.  The old
147-class search remains a regression test, not the current theorem.

## 5. Newton/Birkhoff interpretation

The constant flag already proves that each diagonal internal determinant
line has zero exponential slope.  The formal particular solutions (4)--(6)
show that the first extension correction has valuation `-1` in `t`, with a
rank-one `E_21` leading coefficient.  Thus the extension is polynomially
irregular in the current flag, but no exponential part has appeared through
the audited order.

The next formal step is to prove an all-order recurrence theorem and identify
the homogeneous resonant modes.  The next rational step must use a universal
denominator theorem for matrix rational difference equations, including the
full shift-dispersion closure of the poles.  Only then can a finite pole
search claim completeness.

## 6. Consequences and limits at the earlier audit stage

The present result sharpens Gate E as follows:

1. the eight-dimensional problem is reduced to three `2 x 2` equations;
2. a low-order formal obstruction is absent;
3. all simplest true-pole and one-shift rational splittings of degree at most
   six are impossible;
4. the exact hyperbolic invariant subspace and its polynomial Plucker product
   remain valid independently of whether (1) splits.

It does not prove a rational moving quotient.  It also does not prove that
the actual cap-generated plane projects nontrivially for every `B`; the
existing projection checks cover only `5<=B<=12`.

The minimal next lemma is one of the following:

- prove all-order formal solvability and an Abramov-style universal
  denominator bound, then reconstruct and verify a rational solution; or
- derive an explicit pole-orbit/residue obstruction applying to every
  rational solution of one of the three equations.

After a rational splitting, an independent all-`B` cap-projection theorem is
still required.

## 7. Checkers

`computations/t2_kernel_sylvester_formal.py` verifies the truncated Laurent
systems and coefficients (4)--(6).  Its output explicitly sets
`formal_solution_to_all_orders=False`,
`rational_solution_constructed=False`, and `all_B_projection_claim=False`.

`computations/t2_kernel_sylvester_ansatz.py --max-degree 6` supplies the
independent modular exclusion for (7).  Modular consistency would only be a
filter; in this run every audited class is inconsistent, so no reconstruction
claim is involved.
