# 721. Additive-modulus regulators stop at the logarithmic level

The matched-character branch of Notes 594--596 has an algebraic function

```text
s = m dot A in Qbar(B)
```

and a selected point satisfying

```text
s(b_0) = c,   exp(c)=q in Qbar^*.
```

Because additive higher Chow groups and motives with modulus encode absolute
Kähler differentials, they are a natural candidate for the additive part of
the missing arithmetic realization.  They do not, by themselves, turn the
level `s=log q` into an arithmetic zero locus.

## 1. What the theory genuinely supplies

Bloch--Esnault and Rülling identify the Milnor-range additive higher Chow
groups of a field with absolute Kähler forms (and, at higher modulus, with
the generalized de Rham--Witt complex).  Krishna--Levine construct a graded
module action of ordinary higher Chow groups on additive higher Chow groups.
Binda--Saito construct relative de Rham and relative Deligne regulators for
cycles with modulus, together with relative intermediate Jacobians in the
proper complex case.

Consequently an algebraic differential such as `ds` has a legitimate
additive motivic/regulator home.  This is stronger typing than inserting
`ds` by hand into an ordinary Kummer connection.

It is not yet a branch-selected value.  The additive regulator naturally
lands in a relative/infinitesimal de Rham or Deligne group; its basic output
is a differential class.  None of the cited results says that the analytic
level equation `s=log q` is a closed subscheme over `Qbar`.

## 2. Universal arithmetic-zero no-go

### THEOREM 2.1

There is no construction which, for every number-field curve `B`, every
nonconstant `s in Qbar(B)`, and every `q in Qbar^*`, produces a
`Qbar`-defined closed zero locus whose complex points near a chosen branch
are exactly

```text
s(b)=log q.
```

### Proof

Take

```text
B=A^1,  s=t,  q=2.
```

On the real branch the zero locus is the singleton `{t=log 2}`.  A closed
point of `A^1_C` is defined over `Qbar` exactly when its coordinate is
algebraic.  Hermite--Lindemann gives `log 2` transcendental.  Therefore this
singleton is not defined over `Qbar`.  QED.

The same example rules out obtaining such a zero locus from an algebraically
`Qbar`-motivated ordinary normal function, since its arithmetic zero-locus
theorem would force the singleton to descend.

## 3. Why the higher-cycle theorem does not reverse the implication

Bouali's comparison theorem applies to a relative higher Chow cycle and
proves

```text
etale Abel--Jacobi zero  =>  complex Abel--Jacobi zero.
```

It also gives arithmetic definition of the complex zero locus when the
etale zero locus is nonempty.  The selected logarithmic branch supplies only
a complex equality.  It gives no etale Abel--Jacobi zero, so the theorem
cannot be applied in reverse.

This direction issue is essential: reversing it in the test of Section 2
would make `log 2` algebraic.

## 4. Surviving use in the Schanuel route

Additive-modulus classes may still supply the *additive coefficient channel*
inside a larger circuit class.  A viable class must couple `ds` to the
complementary equality-surface coordinates

```text
(u_1,u_2,exp(u_1),exp(u_2))
```

before taking a value or a zero locus.  Its vanishing must encode the full
relative algebraicity of `c` over that equality field, not merely the
tautological level `s=log q`.

Thus the corrected target is:

### TARGET AMC (additive--multiplicative circuit class)

Construct a relative cycle with modulus, or an equivalent exponential
motivic extension, over the full minimal circuit such that:

1. its infinitesimal regulator contains the additive class `ds`;
2. its remaining graded pieces contain the two-coordinate Kummer/equality
   surface rather than an external tensor factor;
3. its complex value vanishes at the selected circuit point;
4. an etale or crystalline realization vanishes at the same point, so an
   arithmetic zero-locus theorem applies; and
5. generic vanishing forces a rational character degeneration, contradicting
   strict rotundity or minimality.

Clause 4 is the arithmetic content.  It cannot be inferred from clause 3.
The universal example in Section 2 is a regression test: any proposed AMC
which already works after deleting the equality-surface coordinates is too
strong and therefore false.

## Status

- `THEOREM`: a universal arithmetic zero locus for `s=log q` is impossible.
- `THEOREM`: existing additive/modulus regulators provide differential
  classes, not the missing branch-selected arithmetic value.
- `REDUCTION`: any successful modulus construction must be intrinsically
  coupled to the full minimal circuit.
- `TARGET`: construct AMC and prove its etale/crystalline zero comparison.

## Primary references

- Bloch--Esnault, *An additive version of higher Chow groups*:
  <https://arxiv.org/abs/math/0112101>.
- Rülling, *Additive Chow groups with higher modulus and the generalized
  de Rham--Witt complex*: <https://arxiv.org/abs/math/0503214>.
- Krishna--Levine, *Additive Chow groups of schemes*:
  <https://arxiv.org/abs/math/0702138>.
- Binda--Saito, *Relative cycles with moduli and regulator maps*:
  <https://arxiv.org/abs/1412.0385>.
- Bouali, *Complex vs etale Abel Jacobi map for higher Chow groups and
  algebraicity of the zero locus of etale normal functions*:
  <https://arxiv.org/abs/2211.15317>.
