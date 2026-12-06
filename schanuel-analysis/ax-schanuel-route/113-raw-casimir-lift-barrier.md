# The raw Casimir lift is not filtered

## 1. The direct conjugation test

Let `M_L` be the square terminal matrix in the Hahn--Newton basis, and let

```text
Lambda_x(e,r,k,l)=k(k+1),
Lambda_y(e,r,k,l)=l(l+1).                        (1.1)
```

The most direct candidate row operators are

```text
R_x=M_L Lambda_x M_L^(-1),
R_y=M_L Lambda_y M_L^(-1).                       (1.2)
```

They commute and have the desired joint spectrum, but the needed lift would
also have to preserve the radial row filtration.

### BARRIER RAW-CASIMIR-FILTRATION

The exact finite-field computation in
`analyze-terminal-casimir-conjugation.py` shows that (1.2) is not radially
filtered.  Modulo `1000003`, the numbers of nonzero entries that express an
order-`q` target row using a strictly later source row are

| `L` | size | `R_x` violations | `R_y` violations |
|---:|---:|---:|---:|
| 1 | 36 | 25 | 25 |
| 2 | 225 | 7125 | 6403 |

For `L=1`, for example, the row `(q,n)=(1,0)` already uses rows `(3,2)` and
`(5,4)` under `R_x`.  Hence the ordinary terminal inverse hides extensive
future-order cancellation.

This does not contradict the Hahn differential equation.  That equation
acts on the frequency exponential alone, while a full source column also
contains the amplitude factor

```text
z^e t^r(1+t)^|e|(2+t)^r.                        (1.3)
```

Conjugating through (1.3) depends on `(e,r)`.  A single scalar row operator
therefore acquires commutator terms that the raw inverse resolves
nonlocally.

## 2. Corrected lift

The cone/Koszul comparison of notes 88--94 already separates amplitude
boundary depth before taking scalar rows.  The Casimir must be lifted to
that complex, not conjugated after all amplitudes have been summed.

### TARGET AMPLITUDE-COMPENSATED-CASIMIR-LIFT

Construct chain endomorphisms `C_x,C_y` of the Newton amplitude--frequency
complex with the following properties:

1. on the frequency associated graded they act by `k(k+1)` and `l(l+1)`;
2. their commutators with the amplitude units (1.3) strictly increase the
   boundary-depth filtration;
3. they commute with the lower/upper cone differentials up to filtered chain
   homotopy;
4. after the central-row quotient, their collision-class associated graded
   supplies the Ferrers monomials required in Reduction 3.1 of note 112.

The diagonal collision determinant is already closed by Ferrers--Newton
unisolvence.  This target is precisely the remaining compatibility between
the Hahn bispectrum and the amplitude resolution.

