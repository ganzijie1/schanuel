# RH II4 relative trace/frame 深层预算方法论审计

日期：2026-11-25

## 0. 审计问题与结论

本审计不把 II4 压缩成“near-orthogonality 已得”这一结论，而是追踪主项、loop、off-diagonal、diagonal、Euler product、rank-one Bessel torus 和 real-object energy 各自怎样产生、在哪里合并、哪些成本可以复用。

**结论：不存在一个贯穿上述全部分支的单一 summable majorant，也不存在一笔可以无条件在全部分支间共享的全局误差预算。** 源码支持的共享只发生在局部预算域中：

1. `OOLintSumC` 是一个真实的“一次主控、多路投影”域：同一个 columnwise pointwise majorant 与 slab point count 同时供给 orbital-operator integrability 和 kernel absolute convergence。
2. `linkS_concl` 是“一次接口打包”，不是“一个标量 majorant”：off-diagonal、diagonal 和 total mass 分别来自 `Conclusion1`/`adm7` 的不同字段。
3. equal-word main term、loop、rank-one Bessel、real-object energy、Siegel--Weil Euler product 属于不同 provider。它们在 Theorem-S/`LinkS` 装配层相遇，但不能提前合并账本。

因此 II4 的正确预算范式不是“一条估计控制一切”，而是：

> 局部共享主控量 -> 各分支只投影一次 -> 用精确恒等式消去归一化 -> 最后在 frame 接口按正交角色合并。

以下所有判断均标记为：

- **[源码事实]**：直接由 Lean 定义、定理体或明确调用点支持；
- **[方法论推断]**：由调用图和量纲推出的迁移规则，不声称源码已经把它表述为独立定理；
- **[未闭合叶]**：本次没有继续展开到最底层，不能记为完成。

## 1. 证明角色与输入输出

### 1.1 最终 frame 接口：四项同步契约，不是单一误差

**[源码事实]** `Formalism/SharpRestriction/GlobalTheoremInputs.lean` 中 `LinkS_at` 有四项：

1. scale normalization：`duS(u) * Gam^2 / Dstar` 在 `C0^{-1}` 与 `C0` 之间；
2. off-diagonal overlap：不同 word 的 `hsSq(u,u')` 被 `(1+eta0) duS(u)duS(u')/Dstar` 控制；
3. diagonal defect：`hsDiagFull(u) <= e0 * duS(u)`；
4. total mass：`Dall <= (1+eta1)Dstar`。

`LinkS` 再要求 `eta0`、`eta1` 和 `sqrt(e0)` 都不超过 `exp(-x^(eps/8))`。

**输入**：尺度正规化、Theorem-S 的 `Conclusion1`、count/total-mass 的 `adm7` 以及族参数阈值。

**输出**：可供全局 `FrameF`/Gram 装配使用的相对 frame 契约。

**[源码事实]** `StandingHypothesesHoldFamily.lean` 的 `linkS_concl` 并不是从同一个不等式投影三项：off-diagonal 使用 `h76.1` 与 `h76.2.2.1`，diagonal 通过 `diag_unproj` 使用 `h76.2.1`、`h76.2.2.2` 和 word-weight scale，total mass 单独来自 `hc hH`（`adm7`）。`linkS_of_standing_hypotheses` 只是在阈值统一后把这些字段一次装进 `LinkS_at`。

### 1.2 off-diagonal：几何消失 + 一个可求和核预算

**[源码事实]** active route 先由 `KppOffC` 消去不同 word 的 identity/`Kpp` 几何项，再由 kernel expansion 和 absolute convergence 把解析核余项识别为 Hilbert--Schmidt norm；`packageTie` 加入 point-count 与 `b^{-6}` 缩放，得到 `LinkS_at` 的 off-diagonal 字段。

**输入**：

- relevant/non-relevant orbit 分裂与 Schur orthogonality；
- kernel unfolding/expansion；
- `OOLintSumC`；
- slab point count 和 wordwise dimensions。

**输出**：不同 word 间的归一化 HS overlap bound。

**[源码事实]** `DoubleCosetSingleUnfolding.lean` 把 `OOLintSumC` 定义为一个同时包含 orbital-operator integral 与绝对和的结论。`ooIntAllC_holds_of` 和 `absConvC_holds_of` 分别只取同一对象的两个投影。`SlabFinal.lean` 的 `ooLintSumC_holds_slab` 从 `MajPtC`、`CountC`、slab cover 和 invariance/neatness 一次构造该对象。

这才是 II4 中可以严格称为“同一 summable majorant 只付一次”的地方。

### 1.3 equal-word main term 与 diagonal：先算主项，再控制正半定缺陷

**[源码事实]** equal-word main term 经 `stepAnalyticCGP_of_steps -> stepAnalyticGP_of -> genCutP_of_steps -> rowMainEqP_of_cut` 建立，依赖 pinned Theorem B、generic/non-generic row 数据、局部高度和归一化计数。它不是 off-diagonal majorant 的 equal-word 特例。

**[源码事实]** `RowsPos.lean` 的 `kernel_diagonal_positive` 使用 pair-degree counting、positive-semidefinite Gram sums、pair splitting/subfamilies、corank positivity、norm-exponent degree 和 `TermsGGBound`。`diagonal_positive_final` 再把 `RowNGP`、`RowMainEqP`、identity term、norm-exponent saturation 和 `DiagNumC` 合并。

**输入**：主项恒等式、非泛型误差、正半定 Gram pair 控制、数值吸收。

**输出**：equal-word diagonal positivity/defect，随后进入 `diag_unproj` 和 `LinkS_at` 的第三字段。

### 1.4 loop：large-gap Bessel 局部模型 + row recursion

**[源码事实]** `LoopRowsOfLargeGapDiscreteSeries.lean` 的 `loop_rows_closed_gap` 从以下独立输入构造 `LoopRowS`：gap hypothesis、`BesselOfW`、large-gap Bessel/Whittaker 数据、`WuDecayOfGap`、row finite-dimensionality、local `J` factor、normalized unipotent covolume、stabilizer-covolume bound，以及 `loopRowBounds_along_family_largeGaps`。

**[源码事实]** `LoopRowOfFiniteDim.lean` 的 `loopRows_of_rowsFinDim` 再把这个闭合结果接到 active family route。它没有调用 `OOLintSumC` 或 `linkS_concl` 作为 loop 数值估计的 provider。

**输入**：离散级数 large-gap 衰减、Bessel multiplicity one、局部因子/测度/余体积、row recursion。

**输出**：`LoopRowS`，即 row-level loop term 的阈值化控制。

### 1.5 Siegel--Weil / Euler product：主项的测度归一化账本

**[源码事实]** `SiegelDensitiesOfHermitianForm.lean` 的 `siegelDensities` 依次构造：有限 covolume、标准局部 Haar 测度、self-dual adelic/Hermitian measures、Gram-fibre measures 与连续密度、rank-small-or-zero Siegel--Weil measure identity、pure-tensor Euler product 和 mean-value integrability。最后用 `unit_product_closure_properties` 与 `rescale_tprod` 消去局部缩放。

**输入**：finite-volume unitary quotient、local Gram-fibre density、Euler-product convergence、pure tensor、product-one rescaling。

**输出**：equal-word main-term 所需的全局/局部质量恒等式与可积性。

**关键区分**：这里的 Euler product 是有限位/adelic 密度乘积；它不是 `OOLintSumC` 的 orbital kernel summability，也不是 infinite-place `energy_prod`。

### 1.6 rank-one Bessel 与 real-object energy：Theorem-B 的限制估计

**[源码事实]** active Theorem-B wrapper 将 rotated weighted norm、Bessel-amplitude uniqueness、point control 与 uniform row data 四个独立输入送入 `stepThmB*ofN`。rank-one Bessel torus 由 `one_bessel_torus_bound -> rankOne_core` 提供；它依赖低 `K`-type、smooth matrix-coefficient decay、large/small orbital-cell factorization 和 diagonal-scaling covariance。

**[源码事实]** real-object energy 走另一条链：

`realObj_inInfinityX_jsz -> EnergyFin -> energy_prod -> norm_eq -> uniform_restriction_of_energy -> uniform_restriction_bound -> rowDataUnifN_of_6`。

`HilbertSchmidtDiagonalInvariant.lean` 的 `energy_prod` 逐无限位选择 measurable diagonal section，把每一位积分改写为 local mass，然后取有限乘积得到 `Kpl^f`；`kpl_pow` 精确把它化为 root-discriminant 幂。`UniformRestrictionOfEnergy.lean` 的 `norm_eq` 把 amplitude product 乘 `intCe` 化为两个 normalized unipotent covolumes乘 real mass；`uniform_restriction_of_energy` 再用 positivity、`eN_le` 和 root-discriminant bound 给统一 restriction estimate。

**输入**：finite energy、局部 Bessel 唯一性、Hilbert--Schmidt diagonal invariant、精确 covolume/root-discriminant 公式。

**输出**：Theorem-B uniform row data 的 amplitude restriction bound。

## 2. 可复用机制

### 2.1 “共享域”而不是“全局共享量”

可迁移的抽象应记录为预算域：

| 预算域 | 可共享对象 | 允许的多路输出 | 不可跨域冒充的对象 |
|---|---|---|---|
| kernel summability | `MajPtC + CountC -> OOLintSumC` | expansion、integrability、absolute convergence、合法换序 | main term、loop、energy |
| Theorem-S record | `Conclusion1` | off-diagonal、projected diagonal、`Kpp` 条件 | 单一标量 majorant |
| row main/diagonal | `RowMainEqP + RowNGP + PSD pair machinery` | equal-word main term、diagonal positivity | different-word cancellation |
| loop | large-gap Bessel + local factors + row recursion | `LoopRowS` | trace-kernel summability |
| finite-place Euler | self-dual measures + Gram fibres + product-one | global density、local product、rescaling cancellation | infinite-place energy product |
| energy | `EnergyFin + energy_prod + kpl_pow` | amplitude restriction、root-discriminant bound | Siegel density Euler product |

### 2.2 “先恒等、后估计”消除归一化成本

三个地方采用同一高层机制，但不是同一个估计：

1. kernel：先精确 unfolding/HS identity，再对一个正主控量求和；
2. Euler product：先证明 global integral = local product，再用 product-one 消去局部 measure scalings；
3. energy：先用 `energy_prod`、`norm_eq`、`kpl_pow` 精确化简，再估 root discriminant exponent。

迁移价值在于：不要对尚未化简的每个局部因子逐项取绝对值，否则本应由乘积公式消失的归一化会变成人工维数或秩损失。

### 2.3 几何零项与解析小项分账

off-diagonal 中，identity/`Kpp` 的消失来自 orbit relevance、covariance 和 Schur orthogonality；剩余 kernel 才由 summability 控制。把“严格为零”降格成“小误差”会浪费指数预算，也会掩盖表示论输入的真实作用。

### 2.4 两级能量账本

II4 的 energy 不是一句 Bessel inequality：

1. local/infinite-place 层：Hilbert--Schmidt diagonalization 与 real-object convergence；
2. global arithmetic 层：`Kpl^f`、root discriminant 与 normalized covolumes 的精确消去。

只有第二层完成后，restriction estimate 才能无额外 place-count 损失地进入 Theorem B。

## 3. 新范式与工具

### 3.1 Provider-typed budget graph

建议把每个定量字段标记 provider 类型，而不只标 theorem 名：

- `ZERO`：几何/表示论严格消失；
- `SUM`：同一非负 majorant 的可求和投影；
- `PSD`：正半定 Gram/pair energy；
- `EXACT-PROD`：乘积公式或精确归一化恒等式；
- `THRESHOLD`：通过取最大值统一的 eventually bound；
- `NUMERIC`：最后指数吸收。

两个字段只有 provider 实例相同且索引集相同，才允许宣称“预算只付一次”。`linkS_concl` 的同一 record 归属不满足这个条件。

### 3.2 Rank-charge lint（秩计费静态检查）

II4 中建议加入以下人工/自动检查：

1. **wordwise HS 账**：off-diagonal 已含 `duS(u)duS(u')/Dstar`；diagonal 已含 `e0*duS(u)`。从 wordwise 界过渡到全局 Gram 界时，只能用一次 `sum duS = Dall`/total-mass 控制，不能再乘 frame cardinality 或 ambient rank。
2. **pair machinery 账**：`kppDiag_of_pairs` 的 pair-degree/Gram sum 已经产生 `duC` 权重；外层 `diagLP_of_rows` 不应再按 pair 数或 representation dimension 粗乘一次。
3. **energy place 账**：`energy_prod` 已把所有无限位合成 `Kpl^f`，`kpl_pow` 已把 `f` 计入 root-discriminant exponent；之后不得再乘 infinite-place count。
4. **Euler scaling 账**：`rescale_tprod` 已用 product-one 消去 `ci/ei` 与 `c(v)/e(v)`；不得把每个 local scaling 的高度绝对值再累加。
5. **loop threshold 账**：family thresholds 通过 `max`、`sC'`、`sCl` 合并；不能把阈值个数当作 rank 或 row 数相乘。`RowsND/RowsDeg/RowsOne` 已是 recursion 的输出，不再额外按 row dimension 计费。

其中 1--5 是 **[方法论推断]**：它们由源码中权重出现位置和精确恒等式推出，是防重复计费规则，不是源码现有 theorem 名。

### 3.3 Exact-cancellation certificate

对 Euler/energy 模块，建议把下列数据视为可复用证书：

- 局部因子非负/非零；
- 全局量与局部乘积的精确等式；
- normalization scalars 的 product-one；
- 已包含 place/rank multiplicity 的闭式指数。

具备这四项时，后续估计只能作用于化简后的全局量。这一证书比“局部常数一致有界”更强，也更适合迁移到超越数论中的 determinant/height product。

## 4. 失败边界

### 4.1 不能把 `linkS_concl` 误称为单一 majorant

**[源码事实]** 三个误差字段来自不同 proof-field。它们共享参数和阈值，但没有共享一个显式非负和式。可称“同步接口”，不可称“同一求和只付一次”。

### 4.2 不能把 `FrameNumberBoundFamily` 或 `Compl3` 并入 trace frame

**[源码事实]** `FrameNumberBoundFamily` 走 finite-place low/high weight、slope/fullness 与 rank-weighted average；`Compl3` 走显式高度项消去。二者不经过 `LinkS_at` 的 trace/HS provider。它们只能在更高层总账并列，不能共享 II4 analytic budget。

### 4.3 equal-word 不能由 off-diagonal 连续延拓得到

different-word 的严格消失依赖 Schur orthogonality；equal-word 需要 identity/main term、PSD Gram pair 和 non-generic error。把两者统一成一个核估计会丢掉主项，并可能把 diagonal rank 付两次。

### 4.4 finite-place Euler product 与 infinite-place energy product 不可合并

二者都写成 product，但索引集、测度、收敛输入和输出完全不同。前者服务 Siegel--Weil main term，后者服务 Theorem-B amplitude restriction。只有到 row/main theorem 的装配层才发生依赖汇合。

### 4.5 当前最深未审计叶

以下只确认到直接 provider，不能标为 corpus-level closure：

1. **[直接层已闭合，传递叶开放]** `SlabMajPtPf.pointwise_majorant_by_columns` 由有限 column decomposition 和正交基展开构造 `MajPtC`，并精确取常数 `c=1`；`SlabCountPf.countC_of_leviFin` 把 `CountC` 的 `M` 取为有限 Levi 代表集基数之和，`SlabCountPfFinal.countC_holds` 再由 `levi_finite_index` 供给有限性。二者在 `termsLEC_of` 中只组成有限常数 `c*M`，最终输出是 `OOLintSum < top`，不把该常数送入 family-level 指数误差。因此这里需要的是逐对象有限性和传递 supplier 闭包，而不是此前误设的跨 family 定量常数独立性；Levi finite-index 的更深来源仍待 compiled reconciliation；
2. **[未闭合叶]** loop 的 large-gap Bessel 数值界、discrete-series coefficient bound、stabilizer-covolume 和 local `J` factor 的最底层常数；
3. **[未闭合叶]** real-object energy 的 `quadA_of`/`quadB_of`、`psiM_frob_dec`、三维 discrete-series decay 与 comap integral identity 的底层解析声明；
4. **[核心源码链已大幅闭合，active binding 仍开放]** Siegel--Weil 的 rank recursion、Gram-fibre block density、linear-change Euler、一般 `O(absNorm(v)^-2)`、rank-one 上下界与实点 finite-covolume 子链已有 source-exact 证据；仍须核 active family/tower 参数绑定、外围 imports 与 compiled closure，详见 `RH-II4-QUANT-RATE-PROVIDER-RECONCILIATION.md`；
5. **[未闭合叶]** 真正进入 `LinkS`、loop、energy 和 main-term 数值输出的常数对 active family/tower 参数的 declaration-level uniformity 与完整编译闭包。纯粹服务换序的 `MajPtC/CountC` 有限常数不应被错误列入这一数值统一性要求。

因此本审计关闭的是“II4 深层预算结构与重复计费位置”的方法论问题，不是 II4 全部叶引理的最终完成声明。

### 4.6 新的证据类型：定性主控量与定量预算必须分型

`MajPtC/CountC` 的进一步展开揭示 provider-typed budget graph 还需增加一个正交标签：**用途类型**。

- `QUAL-FINITE`：只用于证明积分/级数有限、Fubini/Tonelli 或展开合法；常数允许依赖当前对象，只要不流入最终数值结论；
- `QUANT-RATE`：常数或指数真实进入 family/tower 的最终误差，必须逐量词审计统一性与计费次数。

`OOLintSumC` 属于前者；`LinkS` 的 `eta0/eta1/e0`、loop decay、root-discriminant exponent 与 diagonal defect 属于后者。把 `QUAL-FINITE` 的对象依赖误报成 uniformity 缺口会制造虚假障碍；把 `QUANT-RATE` 降格成逐对象有限性则会漏掉真正的塔长或秩损失。这一分型可迁移到任何同时使用解析换序和算术高度预算的证明。

## 5. 主方法论总账补丁建议

建议在 `RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md` 的 relative trace/frame 段落加入以下三点：

1. 把“后三种误差由同一个 `linkS_concl` 和同一个可和主控量投影出来”修正为：`linkS_concl` 同步打包不同 provider；只有 `OOLintSumC -> {OOIntAllC, AbsConvC}` 是源码确认的同一 summable majorant 多用。
2. 增加六域预算表：kernel summability、row main/diagonal、loop、finite-place Euler、rank-one Bessel、real-object energy；跨域只允许通过精确接口合并。
3. 增加 rank-charge lint：`duS/Dstar`、pair `duC`、`Kpl^f`、Euler product-one 和 loop threshold 各只能在其所属层计费一次。

建议在总账状态中将 II4 写为：

> 方法论上已区分同步接口与单一主控量，并定位全部主要重复秩风险；`OOLintSumC` 的一量多用已由源码确认。主项、loop、Bessel、Euler、energy 为独立 provider 后装配。底层 decay/local-density/covolume/point-majorant 与 family-uniform compiled closure 仍开放。

## 6. 本次直接核对的源码锚点

- `src/Formalism/SharpRestriction/GlobalTheoremInputs.lean`：`LinkS_at`、`LinkS`；
- `src/Formalism/SharpRestriction/CuspSpanNormBounds/StandingHypothesesHoldFamily.lean`：`diag_unproj`、`linkS_concl`、`linkS_of_standing_hypotheses`；
- `src/Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/DoubleCosetSingleUnfolding.lean`：`OOLintSumC`、`ooIntAllC_holds_of`、`absConvC_holds_of`；
- `src/Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/SlabFinal.lean`：`ooLintSumC_holds_slab`；
- `src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RowsPos.lean`：`kernel_diagonal_positive`、`diagLP_of_rows`、`diagonal_positive_final`；
- `src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/LoopRowsOfLargeGapDiscreteSeries.lean`：`loop_rows_closed_gap`；
- `src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/LoopRowOfFiniteDim.lean`：`loopRows_of_rowsFinDim`；
- `src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelDensitiesOfHermitianForm.lean`：`siegelDensities`；
- `src/CompanionTheory/AutomorphicTheory/UniformLocalFormulas/HilbertSchmidtDiagonalInvariant.lean`：`energy_prod`、`kpl_pow`；
- `src/CompanionTheory/AutomorphicTheory/UniformLocalFormulas/UniformRestrictionOfEnergy.lean`：`EnergyFin`、`norm_eq`、`uniform_restriction_of_energy`；
- `src/CompanionTheory/AutomorphicTheory/UniformLocalFormulas/Closed.lean`：`energyFin`、`uniform_restriction_bound`、Theorem-B wrappers。
