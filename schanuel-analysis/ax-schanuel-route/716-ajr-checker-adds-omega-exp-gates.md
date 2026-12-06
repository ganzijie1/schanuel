# 716. AJR checker now exposes the Omega_exp arithmetic gates

> **Scope correction (Note 719).**  These flags are bookkeeping fields.  They
> do not validate Note 713 at a numerical fibre with algebraic exponentials.

> **Replacement (Note 720).**  The two obsolete `Omega_exp` fields have now
> been removed from the checker.  They are replaced by five generic-circuit
> gates: cofactor-line verification, primitive contracted source, selected
> lift collision, other-lift/conjugate height control, and contracted norm
> nonvanishing.

The former version required two certificate flags:

```text
exp_compatible_rank_verified
arithmetic_functional_return_verified
```

Those fields encoded the retracted numerical-fibre quotient and are retained
above only as history.  The current checker requires instead:

```text
generic_cofactor_line_verified
contracted_source_primitive_verified
selected_lift_collision_verified
other_lifts_height_bound_verified
contracted_norm_nonzero_verified
full_circuit_coupling_verified
etale_or_crystalline_zero_verified
power_orbit_functorial_verified
uniform_complexity_in_power_verified
```

The last two fields enforce Note 721's arithmetic-zero regression test: a
complex logarithmic level zero without full-circuit coupling and an etale or
crystalline zero is insufficient.  These remain bookkeeping gates: a Boolean
value does not prove the associated theorem.  The final two gates implement
Note 722's power-orbit uniformity requirement.  The incomplete built-in
example now reports seventeen independent deficiencies.
