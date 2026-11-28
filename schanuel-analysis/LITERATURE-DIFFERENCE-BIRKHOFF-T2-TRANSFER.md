# Literature transfer: singular difference systems for T2

Date: 2026-11-25

## 1. Active question

The actual T2 joint-bulk exterior system has a positive diagonal valuation
self-loop, so coordinate diagonal power gauges are impossible.  The remaining
possibilities are a non-diagonal formal reduction, an exponential/factorial
part, or a sectorial/piecewise frame.  The required output is stronger than
existence of asymptotic solutions: it must give a polynomial balanced inverse
and an all-`B` endpoint pairing on the real integer chain.

## 2. Transferable hierarchy from the literature

### 2.1 Simple-form reduction comes first

Barkatou--Cluzeau--El Bacha give algorithms that transform first-order linear
difference systems with factorial-series coefficients to a simple form and
then compute regular solutions.  Their gauge formula explicitly transforms
the coefficient matrix and distinguishes regular from irregular singularities.

Transfer to T2:

```text
exact rational step
  -> descriptor/simple-form reduction
  -> determine regular versus irregular blocks
  -> only then choose factorial or exponential ansatz.
```

This supports computing the minimum closed block around the positive self-loop
rather than attempting another global diagonal shear.

Sources:

- Barkatou--Cluzeau--El Bacha, *A New Approach for Computing Regular
  Solutions of Linear Difference Systems*.
- Barkatou--Cluzeau--El Bacha, *On the computation of simple forms and
  regular solutions of linear difference systems*.

### 2.2 Factorial series are an analytic theorem, not a formal synonym

For regular/simple systems, formal factorial-series solutions can converge in
a half-plane under the relevant hypotheses.  They are adapted to the finite
difference operator because that operator acts diagonally on factorial
monomials.

Transfer: if the T2 residual block is proved regular singular after extracting
its exponential part, factorial coordinates may supply a convergent moving
frame with quantitative tails.

Non-transfer: the already proved all-order formal Laurent solution of the T2
Sylvester equations does not imply convergence.  A regular-singular/simple
certificate or a direct majorant is required.

Sources:

- Fitzpatrick--Grimm, *Convergent Factorial Series Solutions of Linear
  Difference Equations*, DOI `10.1016/0022-0396(78)90045-1`.
- Gerard--Lutz--Schafke, factorial-series majorant treatment of regular
  singular difference systems.

### 2.3 Irregular blocks carry Gevrey and Stokes data

Barkatou--Duval prove Gevrey-order results for formal power and factorial
solutions of polynomial-coefficient finite-difference equations, with the
order read from Newton polygons.  Classical Birkhoff--Trjitzinsky theory and
later work replace irregular formal series by sectorial analytic solutions,
possibly with exponential parts and Stokes jumps.

Transfer: a positive Newton slope should be represented explicitly by an
exponential/factorial factor before estimating the residual frame.

Non-transfer: sectorial existence does not by itself give a single real
integer frame across top, defect/recovery and bottom regions.  Stokes/connection
matrices may be exactly the endpoint amplitude that must be shown nonzero and
polynomially conditioned.

Source: Barkatou--Duval, *Sur les series formelles solutions d'equations aux
differences polynomiales*, DOI `10.5802/aif.1407`.

## 3. T2 acceptance contract

A literature theorem is usable only after the following concrete data are
emitted for the actual 45-dimensional chain:

```text
1. exact invariant block or filtration containing the positive self-loop;
2. its Newton slopes and exponential/factorial parts;
3. a formal non-diagonal gauge with stated resonance conditions;
4. convergence or a real-axis majorant with polynomial condition number;
5. connection matrices between joint bulk and both caps;
6. compatibility with the dimension-changing defect/recovery maps;
7. nonzero all-B endpoint pairing and reciprocal-height bound.
```

Items 1--3 are classification.  Items 4--7 are the proof-specific metric and
transversality theorem.  No classification result may be entered as Gate E
closure without the latter group.

## 4. Immediate computation

The next exact calculation is to isolate the smallest actual invariant block
containing vector coordinate `3` and exterior coordinate `(3,9)`, compute the
leading matrix rather than entrywise orders alone, and decide whether the
order-one term is semisimple or nilpotent.  A nilpotent term suggests a
non-diagonal polynomial gauge; a semisimple positive eigenvalue requires an
explicit exponential/factorial part.  Either conclusion is stronger and more
actionable than the current diagonal-shear obstruction.
