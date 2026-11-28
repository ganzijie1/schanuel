# Formalization status

`ParameterGap.lean` states and proves the normalized Ghidelli--Roy parameter-gap inequality using Mathlib tactics.

Current verification status on 2026-11-22: **not compiled locally**. The mirrored RH project requires Lean `v4.33.1`, no Elan toolchain is installed, and two installation attempts failed with an SSL connection reset. The underlying identity and positivity argument were independently checked with exact SymPy simplification plus 100,000 random samples in the domain.

Required compile command once the toolchain is available:

```powershell
cd E:\schanuel\anthropic-rh-grh\lean-source
lake env lean E:\schanuel\schanuel-analysis\formal\ParameterGap.lean
```
