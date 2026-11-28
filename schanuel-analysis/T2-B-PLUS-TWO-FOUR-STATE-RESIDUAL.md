# T2 `B -> B+2`: four-state companion closure and the exact residual polynomial

## 0. Outcome

Retaining both consecutive defect outputs gives the four-dimensional state

```text
x |-> (M_B x, N_B x),
N_B=M_(B+2)J_B,
mathcal A_B V_B=V_(B+2)J_B.
```

This state has an exact companion-form `B -> B+2` transfer whenever its
`4 x 4` matrix is invertible.  However, the lower half of that transfer is
obtained from the `B+4` defect output, so the formula is a closure identity,
not yet a predictive low-complexity recurrence.  Moreover, the canonical
two-dimensional section defining the fixed minor moves by `J_B^(-1)`.

The useful exact result is a denominator-free, single scalar residual.  If
`E` is the first-two-coordinate section, define

```text
Pi_B = det(M_B E) det(N_B adj(J_B) E).                 (0.1)
```

Then identically

```text
Pi_B=(det J_B)^2 m_B m_(B+2).                          (0.2)
```

Hence, from the exact base values `m_5<0` and `m_6<0`, the all-`B` target is
equivalent to

```text
Pi_B>0 for every integer B>=5.                         (0.3)
```

Equation (0.1) is the exact minimal remaining scalar polynomial in the
four-state data and the known coordinate connection.  No all-`B` proof of
(0.3) is obtained here.  Finite exact checks are listed separately and are
not used as a theorem.

## 1. Canonical data

Let

```text
V_B=[I_4;X_B] in Mat_(10 x 4)(Q)
```

be the canonical pre-defect graph frame and let `K_B` be the two canonical
missing-coordinate constraints.  Put

```text
M_B=K_B V_B in Mat_(2 x 4)(Q).                         (1.1)
```

Let `E` denote the fixed section

```text
E=[1 0]
  [0 1]
  [0 0]
  [0 0].                                               (1.2)
```

Then

```text
C_B=M_B E=M_B[:,0:2],
m_B=det C_B.                                           (1.3)
```

The exact ambient connection of the preceding audit satisfies

```text
mathcal A_B V_B=V_(B+2)J_B,                            (1.4)
J_B=(mathcal A_B V_B)[0:4,:].                          (1.5)
```

Because both frames have top block `I_4`, (1.5) follows directly from
(1.4).  Define the next defect output in the old four-coordinate source by

```text
N_B=K_(B+2)mathcal A_B V_B
   =M_(B+2)J_B.                                        (1.6)
```

All equations in this section are exact for every legal `B`.  They do not
assert that the fixed minor is nonzero.

## 2. The four-dimensional coupled state

Put

```text
W_B=[M_B]
    [N_B] in Mat_(4 x 4)(Q).                           (2.1)
```

For a source coordinate `x in Q^4`, the state is

```text
s_B(x)=W_B x=(M_B x,N_B x).                            (2.2)
```

The previous exact counterexample proved `det W_5 != 0`.  More generally,
if `det W_B != 0`, the state loses no information about `x`.  Define

```text
P_B=M_(B+4)J_(B+2)J_B.                                (2.3)
```

The pulled-back next state is

```text
s_(B+2)(J_B x)=(N_B x,P_B x).                          (2.4)
```

Consequently the unique four-state transfer is

```text
F_B=[N_B] W_B^(-1)
    [P_B]

   =[0   I_2]
    [L_B R_B].                                         (2.5)
```

Thus

```text
(u_(B+2),v_(B+2))=(v_B,L_B u_B+R_B v_B).              (2.6)
```

Equations (2.5)-(2.6) are a genuine closed linear action on the retained
four-state once its coefficient blocks are known.

### Logical limitation

The definition of the lower blocks uses `P_B`, which contains
`M_(B+4)`.  Therefore (2.5) is a companion closure identity reconstructed
from three consecutive outputs.  It is not yet a recurrence that predicts
`M_(B+4)` from data available at `B` and a separately proved rational
coefficient formula.

An effective recurrence would have to derive `L_B,R_B` from `B` and the
local connection without first constructing the `B+4` endpoint.  No such
derivation is presently available.

## 3. The moving fixed section

There is a second obstruction to reading the fixed minor directly from
(2.6).  The target canonical section is `E` in the target coordinates.  In
the old coordinates it is

```text
J_B^(-1)E.                                             (3.1)
```

Therefore

```text
C_(B+2)=M_(B+2)E=N_B J_B^(-1)E.                       (3.2)
```

The four-state advances output values for the same `x`, whereas the target
minor evaluates the next output on the moving two-plane (3.1).  A cone only
on `(M_Bx,N_Bx)` does not control this moving section unless it also controls
the Pluecker coordinates of `J_B^(-1)E`.

This explains why the four-dimensional closure does not contradict the
two-dimensional no-go: it retains enough information to recover `x`, but
the scalar consumer is a moving exterior pairing.

## 4. Eliminate the inverse and all square denominators

Use

```text
J_B^(-1)=adj(J_B)/det J_B.                             (4.1)
```

Taking determinants in (3.2) gives

```text
m_(B+2)
 =det(N_B adj(J_B)E)/(det J_B)^2.                      (4.2)
```

The square occurs because the target is two-dimensional.  Multiply by
`m_B=det(M_BE)` and define

```text
Pi_B:=det(M_BE) det(N_B adj(J_B)E).                    (4.3)
```

Then

```text
Pi_B=(det J_B)^2 m_B m_(B+2).                          (4.4)
```

This is an all-parameter polynomial identity in the matrix entries.  It is
proved by the adjugate identity, not interpolation.

The word "polynomial" in (4.3) refers to the entries of `M_B,N_B,J_B`.
It does **not** say that `Pi_B` is the value of one fixed-degree polynomial
in the scalar parameter `B`: those matrices contain a variable-length chain
of regular transfers.

## 5. Relation with the `2 x 2` cross-gap inequality

Write

```text
C_B    =[a b],       C_(B+2)=[A Bc],
        [c d]                 [C D]
```

where `Bc` denotes the upper-right entry, not the parameter.  The fixed
section transfer is

```text
T_B=C_(B+2)C_B^(-1)
   =[alpha beta]
    [gamma delta].                                    (5.1)
```

Clearing the one factor `m_B` in each entry gives

```text
m_B beta  = Bc*a-A*b,
m_B(-gamma)=D*c-C*d,
m_B(-alpha)=Bc*c-A*d,
m_B delta =D*a-C*b.                                   (5.2)
```

Hence the denominator-free cross polynomial is

```text
(Bc*a-A*b)(D*c-C*d)
 -(Bc*c-A*d)(D*a-C*b)
 =(ad-bc)(AD-Bc*C)
 =m_B m_(B+2).                                        (5.3)
```

Combining (4.4) and (5.3),

```text
beta(-gamma)-(-alpha)delta
 =Pi_B/((det J_B)^2 m_B^2).                            (5.4)
```

The denominator on the right is strictly positive whenever the section
transfer is defined.  Thus the earlier minimum inequality

```text
beta_B(-gamma_B)>(-alpha_B)delta_B                     (5.5)
```

is exactly

```text
Pi_B>0.                                                (5.6)
```

No sign assumptions on the four individual entries are required for this
equivalence.

## 6. Why `Pi_B` is the correct single residual

The base cases `m_5<0` and `m_6<0` are exact computations.  By (4.4):

* if `m_B<0` and `Pi_B>0`, then `m_(B+2)<0`;
* if `m_B<0` and `m_(B+2)<0`, then `Pi_B>0`.

Therefore the two parity inductions reduce exactly to

```text
for every B>=5, Pi_B>0.                                (6.1)
```

It is a single exterior-pairing polynomial and avoids:

* choosing a basis of either defect quotient;
* dividing by `m_B`;
* assuming the entry sign pattern of `T_B`;
* assuming `W_B` is invertible;
* forming the inverse in the four-state companion transfer.

In this sense (6.1) is the minimal scalar residue exposed by the four-state
analysis.  This note does not claim an algebraic lower bound proving that no
other polynomial of smaller degree could encode the same semialgebraic set.

## 7. Cone and total-positivity attempt

The companion matrix has the structural form

```text
[0 0 1 0]
[0 0 0 1]
[* * * *]
[* * * *].                                             (7.1)
```

It is therefore not strictly totally positive in these coordinates.  A
signed nonnegative cone would still have to accommodate the moving section
`J_B^(-1)E`, and positivity of state coordinates does not determine the sign
of the exterior pairing (4.3).

Exact finite samples of the lower `2 x 4` block have mixed signs and large
scales.  A parameter-dependent sign gauge can change this appearance, but
without simultaneous control of the section it does not imply (6.1).

The natural exterior cone is simply

```text
{(M,N,J): det(ME)det(N adj(J)E)>0}.                    (7.2)
```

Membership in (7.2) is exactly the target `Pi_B>0`; declaring it invariant
without an independent transfer inequality is circular.

## 8. Rational-function and Sturm audit

The eight entries of the lower block `[L_B R_B]` were computed exactly on
the parity-separated samples

```text
odd:  B=5,7,9,11,13,15,
even: B=6,8,10,12,14,16.                               (8.1)
```

For each entry and each parity, the homogeneous fitting matrix for

```text
y(B)=p(B)/q(B),        deg p<=2, deg q<=2              (8.2)
```

has rank six, equal to its six coefficient columns.  Hence no nonzero pair
`(p,q)` in this box agrees with all six exact samples.  This is an exact
finite falsification of the displayed ansatz, not a theorem that the lower
block is not rational of higher degree.

Sturm's theorem or positive-coefficient shifting cannot yet be applied to
`Pi_B` as a scalar polynomial in `B`, because no fixed scalar polynomial in
`B` has been derived.  Applying Sturm to an interpolant would prove a fact
about the interpolant, not about the variable-length transfer chain.

The required precursor for a Sturm proof is one of:

1. an exact rational formula for `Pi_B` with an a priori degree bound;
2. a polynomial-coefficient recurrence with controlled leading coefficient;
3. an effective asymptotic expansion whose remainder has a certified sign.

None is supplied by the companion identity alone.

## 9. Evidence boundary

### All-parameter identities

* the coupled state (2.1)-(2.4);
* the conditional companion closure (2.5)-(2.6) when `det W_B != 0`;
* movement of the fixed section (3.1)-(3.2);
* the residual identity (4.3)-(4.4);
* the cross-polynomial identity (5.2)-(5.4);
* equivalence of the parity sign induction and `Pi_B>0`.

### Exact finite statements only

The following items are **FINITE SCAN ONLY**:

* `W_B` is invertible on the checked range;
* `Pi_B>0` on the checked range;
* the observed lower-block sign patterns;
* the degree-two rational-function falsification on (8.1).

### Open

* `Pi_B>0` for every integer `B>=5`;
* all-`B` invertibility of `W_B`;
* a predictive formula for `L_B,R_B` not using `M_(B+4)`;
* a recurrence, fixed-degree formula, or effective remainder for `Pi_B`.

The all-`B` theorem `m_B<0` remains open.

## 10. Exact next target

The next proof attempt should transport the decomposable exterior covector

```text
omega_B=(row_1 M_B wedge row_2 M_B)
        tensor
        (row_1(N_B adj(J_B)) wedge row_2(N_B adj(J_B)))
```

only far enough to evaluate it on `E wedge E`.  A successful reduction must
produce either

```text
Pi_B = positive_scale_B * p_parity(B)
```

with a fixed polynomial `p_parity`, or a recurrence for `Pi_B` whose leading
coefficient and invariant sign cone are proved on the full integer range.
Until then, the exact minimum remaining polynomial is (4.3), and its
all-`B` positivity is the unresolved gate.

## 11. Reproduction

Run the core checker:

```powershell
python computations/check_t2_b_plus_two_four_state_residual.py
```

Run the slower exact degree-two screen:

```powershell
python computations/check_t2_b_plus_two_four_state_residual.py --full-screen
```

The checker verifies the companion form, moving-section identity, adjugate
residual, cross polynomial, and finite positivity.  The optional screen
reproduces the rank-six result in section 8.  Both modes explicitly report
that no all-`B` positivity theorem has been proved.
