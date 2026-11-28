# Certificate-conditioned adelic degree: logical prefix and type audit

Date: 2026-11-29

## 0. Verdict

The common Hardy/`A_fin` orbit line is a valid local object, but a uniform
upper bound

```text
deg_hat(det O_orb)=o(nU)                              (0.1)
```

on that line is not merely missing.  With no relation-defect input it is a
false target.  Waldschmidt--Roy supplies the small auxiliary polynomial for
every genuine exponential tuple, and the same-line audit gives

```text
deg_hat(det O_orb)
 >= nU+(2rT-r^2)log p-o(nU).                         (0.2)
```

Thus (0.1) cannot be a theorem about `P`, its derivative orbit, the Hardy
metric and `A_fin` alone.  Any valid opposite upper bound must use the
contradiction hypothesis

```text
trdeg_Q Q(y,exp y)<ldim_Q(y)                         (0.3)
```

through explicit algebraic-locus data, and it must apply to a new returned
certificate/excess-intersection endpoint, not to the bare orbit line.

There is a second type constraint.  A Khovanskii certificate is transverse
to the **analytic exponential graph**, not to the algebraic relation variety
by ordinary algebraic intersection.  If

```text
x=(y,exp y),
q_x=I_Q(x),       V_x=Z(q_x),
F_i(y,exp y)=0,
```

then every polynomial `F_i` belongs to `q_x` and hence vanishes identically
on `V_x`.  Its nonzero exponential Jacobian

```text
det((partial_Xj+Y_j partial_Yj)F_i)(x) !=0           (0.4)
```

does not turn the `F_i` into proper Cartier divisors on `V_x`.  Ordinary
Chow forms, arithmetic Bezout or Arakelov intersection on `V_x` therefore
cannot consume (0.4) without first constructing an object for the analytic
graph direction.

```text
COMMON HARDY/A_fin ORBIT ADELIC LINE:                    CONSTRUCTED
UNCONDITIONAL CANONICAL ORBIT DEGREE UPPER o(nU):        FALSE TARGET
SCHANUEL-FAILURE RELATION VARIETY:                       REQUIRED INPUT
KHOVANSKII EXPONENTIAL TRANSVERSALITY:                   AVAILABLE
ORDINARY ALGEBRAIC TRANSVERSALITY ON V_x:                FALSE
RELATION-CONDITIONED EXPONENTIAL EXCESS ENDPOINT:        OPEN
EXPONENTIAL/IRREGULAR MOTIVE WITH LITERAL HARDY/A_fin:   OPEN
SCHANUEL PROVED:                                         FALSE
```

## 1. Why the bare orbit upper bound is impossible

Roy's arithmetic criterion uses a Waldschmidt auxiliary theorem which, for
every fixed tuple `y` and every admissible parameter tuple, emits nonzero
integer `P_N` with the full Roy smallness estimate.  This existence is not a
consequence of Schanuel failure.  It is the antecedent from which Roy's
criterion seeks to infer the transcendence-degree conclusion.

For the redesigned derivative packet, the exact order of
`f_N(z)=P_N(z,e^z)` constructs the nonzero Hardy exterior.  The literal
two-channel finite map constructs `A_fin`, and the selected prime gives
`v_p(det A_fin)=2rT-r^2`.  These constructions also do not contain the
predicate (0.3).  Consequently (0.2) is compatible with every exponential
tuple.

Suppose a proposed geometric theorem took only

```text
(P_N, O_orb, Hardy metric, A_fin, p)                 (1.1)
```

and concluded (0.1).  Applying it to the unconditional Waldschmidt packet
would contradict (0.2), without using a transcendence-degree assumption and
without producing a conclusion in which transcendence degree occurs.  The
theorem would therefore refute its own existing input rather than prove
Schanuel.  Renaming the line as a determinant of cohomology, an exponential
motive or a BKF modification does not repair this quantifier error.

The earlier name `CanonicalRoyOrbitDegreeBound` is admissible only after its
domain is changed.  It cannot remain a bound on the bare orbit line.

## 2. Correct contradiction prefix

If Schanuel fails, Kirby's essential-counterexample reduction supplies a
`Q`-linearly independent tuple `y` with

```text
ell=ldim_Q(y),
d=trdeg_Q Q(y,exp y)<ell,                            (2.1)
```

together with a finite nonsingular Khovanskii certificate `K`.  Let `q_x`
be the prime ideal of all rational polynomial relations of
`x=(y,exp y)` and let `V_x=Z(q_x)`.  Then

```text
dim V_x=d<ell.                                       (2.2)
```

This algebraic dimension defect is the input absent from (1.1).  The correct
order of construction is

```text
(y,K,q_x,V_x with dim V_x<ell)
  -> Waldschmidt--Roy P_N
  -> relation/conormal/exponential-graph complex C_N(P_N,K,q_x)
  -> nonzero returned determinant Delta_N
  -> one common adelic line L_N=Q*Delta_N.           (2.3)
```

The large local degree lower bound and a geometric upper bound must refer to
`L_N`.  It is not enough for the analytic factor of `L_N` to be abstractly
isomorphic to `det O_orb`; the finite `A_fin` owner, relation-prime complex,
Khovanskii framing and return functional must commute in declared bases.

## 3. Khovanskii transversality is not an algebraic cut on V_x

Every certificate equation has rational coefficients and vanishes at `x`.
By definition of the relation prime,

```text
F_i in I_Q(x)=q_x.                                   (3.1)
```

It follows that `F_i|V_x=0`.  Hence the Koszul complex of the `F_i` on
`V_x` has zero differential in degree zero; it is not the complex of a
proper intersection cutting `V_x` to the chosen point.

The Jacobian in the certificate uses the vector fields

```text
D_j=partial_Xj+Y_j partial_Yj,                       (3.2)
```

which are tangent to the analytic exponential graph.  Equation (0.4) says
that these analytic graph directions are transverse to the conormal data of
`V_x` at the chosen complex branch.  This is precisely the information lost
by replacing the exponential graph with the algebraic ambient space.

Therefore a derived algebraic intersection of `V_x` with the same `F_i`
does not solve the problem.  A useful derived object must retain the graph
direction (3.2), for example through an exponential connection, a framed
1-motive/path object, or a genuinely arithmetic exponential-motive
realization.  It must also retain the literal integral endpoint; a complex
irregular Hodge filtration alone has no selected-prime lattice.

## 4. Mandatory two-logarithm check

For

```text
y=(log 2,log 3),       exp y=(2,3),
F_1=Y_1-2,             F_2=Y_2-3,                    (4.1)
```

the ordinary Jacobian with respect to `(X_1,X_2)` is zero.  The exponential
Jacobian is

```text
((D_j F_i))=diag(Y_1,Y_2),
det((D_jF_i)(y,2,3))=6.                              (4.2)
```

Algebraically, `F_1=F_2=0` leaves the full affine `(X_1,X_2)`-plane.  The
chosen logarithmic branches become isolated only after intersecting with the
analytic equations `Y_i=e^(X_i)`.  This example rules out interpreting the
nonzero determinant in (4.2) as an ordinary algebraic zero-dimensional
intersection.

It also enforces the relation-defect quantifier.  The Khovanskii certificate
(4.1) exists unconditionally.  A degree upper bound using only this
certificate and (1.1) would again contradict the unconditional auxiliary
packet.  The additional input under a hypothetical counterexample is a
prime relation variety of dimension `<2`, not merely (4.1).

## 5. Correct new theorem

A sufficient replacement for the false bare-orbit target is:

```text
RelationConditionedExponentialExcessDegree:
  input:
    a fixed essential counterexample candidate (y,K,q_x,V_x),
    dim V_x=d<ell, and the Waldschmidt--Roy packet P_N;

  object:
    a based perfect complex C_N(P_N,K,q_x) fixed before evaluating its
    returned determinant, and a primitive nonzero Delta_N in det C_N;

  analytic realization:
    the Roy-small derivative exterior occurs as a declared factor/map of
    Delta_N at the chosen exponential branch, with all anomaly terms;

  finite realization:
    the literal A_fin/repeated-T2 selected-prime owner and the actual
    relation/conormal chain map occur on the same Delta_N, once;

  failure dependence:
    the construction or its upper estimate uses dim V_x<ell and becomes no
    assertion for a full-dimensional tuple;

  lower estimate:
    deg_hat(Q*Delta_N)>=nU+(2rT-r^2)log p-o(nU);

  upper estimate:
    deg_hat(Q*Delta_N)<=o(nU), proved from the fixed relation/exponential
    geometry rather than by metric normalization.                    (5.1)
```

The two estimates in (5.1) contradict (0.3), yielding the desired
transcendence-degree conclusion.  The new content is not the formal
determinant line.  It is the construction and nonvanishing of `Delta_N`, the
literal transport of both owners, and the relation-conditioned upper bound.

## 6. Routing existing theories

Irregular Hodge theory for exponentially twisted de Rham complexes provides
filtered complex realizations and strict projective pushforward.  Rapid-decay
homology and exponential Gauss--Manin theory provide period pairings, while
exponential motives provide a common motivic language for such pairs.  These
are the correct type of complex-side owners because they retain an
exponential potential.

None of these facts by itself supplies (5.1):

* the fixed-circle Hardy exterior is not yet identified with their canonical
  period metric in the literal orbit basis;
* their integral finite realization is not the selected `A_fin`/T4 lattice;
* a filtration or period pairing is not an arithmetic degree upper bound;
* an exponential-period conjecture cannot be assumed, since its required
  numerical injectivity contains transcendence statements of the same type.

Ordinary Arakelov intersection remains a final consumer after an
exponential-graph object is built.  Applied only to `V_x` and the equations
`F_i`, it sees (3.1), not the analytic transversality (0.4).

Primary frameworks relevant to the surviving construction include:

* Esnault--Sabbah--Yu, irregular Hodge filtration and `E_1` degeneration,
  <https://arxiv.org/abs/1302.4537>;
* Sabbah--Yu, exponentially twisted mixed Hodge modules,
  <https://arxiv.org/abs/1406.1339>;
* Hien--Roucairol, rapid-decay integral representations for exponential
  Gauss--Manin systems, <https://arxiv.org/abs/0704.1739>;
* Fresan--Jossen, exponential motives,
  <https://javier.fresan.perso.math.cnrs.fr/expmot.pdf>.

## 7. Consequence for the active frontier

The Hardy and `A_fin` work remains useful as a local lower-bound factor.  It
does not by itself define the global contradiction object.  The next
arithmetic-geometric construction must start from the relation-conditioned
complex in (2.3), and the sparse T4 lift must land in that same complex.

Accordingly:

```text
CanonicalRoyOrbitDegreeBound on det O_orb:          DELETE
RelationConditionedExponentialExcessDegree:          RETAIN AS OPEN
```

This correction prevents an unconditional auxiliary-polynomial theorem from
being mistaken for the contradiction hypothesis it is meant to test.

## 8. Reproduction

Run

```powershell
python computations/check_t4_certificate_conditioned_adelic_degree_prefix.py
```

The checker verifies the two-logarithm ordinary-versus-exponential Jacobian,
the surviving algebraic dimension after imposing the certificate equations,
the active degree lower-bound exponent, and the report status contract.
