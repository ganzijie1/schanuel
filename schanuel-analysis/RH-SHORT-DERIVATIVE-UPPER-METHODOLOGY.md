# RH 短版证明：Derivatives / UpperBound 方法论与 Schanuel 迁移审计

## 0. 审计范围与结论

源树：`E:/schanuel/sources/grh-lean-short/grh-lean-main/grh/src/New`。

本报告逐文件覆盖：

- `Derivatives`：23 个模块；
- `UpperBound`：55 个模块；
- 合计：78 个模块。

最重要的结论不是“theta lift 增加了表示重数”。源码中严格得到的放大量是 **jet / divisibility multiplicity**：

```text
gain(p) = m * (sum_{a-place tau} localPrimeSum(p,a,tau)
                     + k * localPrimeSumTotal(p)).
```

这里 `m` 是 lift 链长度。单层 `divisibilityBound` 证明一份整除增益；链组合把它累加为 `m` 份，同时扣除 collision、exceptional-prime、level-prime 和方向变换损失。`seesaw_identity` 负责把 definite composite lift 与目标 lower chain 通过一个与 twist、source form 无关的非零常数连接。源码没有证明 automorphic representation 的出现重数随层数增长；Howe 型表示重数、first occurrence 也不是这里的计数对象。

因此，多级 theta 的可迁移核心是：

> 先把一个非零算术 witness 写成具有局部正规形的 jet；每一级 lift 运输 witness 并贡献可加的局部整除阶；用 seesaw 保持终端消费者与统一常数；用 Hecke 初等因子把少数坏素数造成的损失压入小余长度；最后以 Archimedean 范数上界和乘积公式消费净增益。

它不能从零生成非消失，也不能绕过 Schanuel 所需的“任意指数关系到 CM/theta jet 的函子化编码”。

## 1. 严格对象类型与所有者

| 层 | 输入对象 | 输出对象 | 增益 | 损失 | 所有者 |
|---|---|---|---|---|---|
| 局部正规形 | CM theta Taylor series、非分裂素数 `p`、partner rule | `HasNormalForm` | coupling 的可预测整除 | rescale 与指数项 | `Derivatives/FormalGroup`, `Derivatives/Divisibility/NormalForm` |
| jet 计数 | `HasNormalForm`、Weyl diagram、minor product | p-adic jet norm 上界 | `predictedDivisibility` | `f*N^3*(1+log_p boxes)` 与方向行列式 | `Derivatives/Divisibility/Count`, `NullFrames` |
| 真值/锋利性 | integral vacuum、指定多重阶 `l_tau` | 非零 Taylor 系数 witness | 达到 `localPrimeSumTotal` | 有界代数缩放 `t` | `Derivatives/Sharpness` |
| 单 lift | standard datum、Schur/minor jet bound | kernel gauge bound | jet 整除进入 Weil kernel | datum 尺度与局部 gauge | `UpperBound/Kernels` |
| 多级链 | chain datum、source form | `compositeLift` | `m` 层增益相加 | collision 与 level loss | `UpperBound/Objects`, `UpperBound/Divisibility` |
| seesaw | ramified source form、twist、Poincare functional | lower chain = unit × composite lift | 终端身份与统一性 | 仅 conductor 允许分母 | `UpperBound/Seesaw` |
| 坏素数修复 | edge Hecke operator、integral source lattice | 大子模上的 gauge bound | 恢复 predicted power | 余长度 `<= err(p)*dim` | `UpperBound/ElementaryDivisors`, `MarkOperator`, `HeckeEdges` |
| Archimedean 消费 | untwisted chain、source norm bound | composite target norm bound | 无 | 指数大小主项+误差 | `UpperBound/Size` |

### 四种“重数”必须区分

1. **jet multiplicity**：Taylor/Schur/minor 微分算子的阶或消失阶；本证明主要使用。
2. **divisibility multiplicity**：同一 jet 在各 `p` 的估值下界；通过 `gain(p)` 累加。
3. **zero multiplicity**：解析函数零点的重数；需要额外的函数—jet 对应，不能自动等同于 1 或 2。
4. **representation multiplicity**：不可约表示在 automorphic spectrum/theta correspondence 中的出现次数；本目录没有“每 lift 增一”的定理。

## 2. Derivatives：23 个模块逐文件覆盖

### 2.1 Divisibility

| 模块 | 主要对象/定理 | 严格输入 -> 输出 | 增益、损失与所有者 |
|---|---|---|---|
| `New/Derivatives/Divisibility/NullFrames` | `deductionTerm`, `CongruenceChoice`, `exists_newDirection_dvd` | partner pairing、marked places、`pi|p` -> 每个 place/height 的整方向变换，使非豁免 pairing 被 `pi` 整除 | 增益：coupling 可积；损失：各列变换行列式估值，总和由 `deductionTerm` 控制。方向损失所有者。 |
| `New/Derivatives/Divisibility/NormalForm` | `coupling`, `couplingSum`, `HasNormalForm` | integral series × coupling exponential -> rescale 后仍有正规形；coupling 足够整除时，给定次数以下系数整 | 正规形与 rescale 统一性所有者；不提供非消失。 |
| `New/Derivatives/Divisibility/Count` | `minorProd`, `predictedDivisibility`, `norm_jet_minorProd_le_of_hasNormalForm`, `exists_norm_schurJet_le_norm_jet_minorProd` | 非分裂 `p`、`HasNormalForm`、Weyl diagram `kappa`、积分方向 `y` -> `||jet(minorProd,F)|| <= p^{-(predicted-error)}`；Schur entry 可降到 minor product | 每 box 获得 `gamma_p` 型增益；扣 `card(Phi)*N^3*(1+log_p max(boxes,1))`，带 charges 时另扣 filling charge。核心 jet/divisibility multiplicity 所有者。 |

`Count` 的无标记终式是：

```text
norm_jet_minorProd_le_of_hasNormalForm:
  ||jet(minorProd(i'),F)||
    <= p^(-(predictedDivisibility
             - |Phi| N^3 (1 + log_p(max(boxes,1))))).
```

### 2.2 Field

| 模块 | 主要对象/定理 | 严格输入 -> 输出 | 所有权 |
|---|---|---|---|
| `New/Derivatives/Field/PrimeDecomposition` | `deltaE`, `differentIdeal_eq_span_deltaE`, `frobElem`, place action | `E=K(zeta)`, `p` prime to conductor/discriminant -> different generator、Frobenius orbit、prime norm 与 conjugation 关系 | partner/Frobenius 标签和素数分解统一性。 |
| `New/Derivatives/Field/WeilData` | `instWeilDataE`, `vacuumRoot`, `norm_gal_vacuumRoot` | 特殊分裂素数和 CM field -> Weil datum、vacuum root；所有复共轭绝对值的显式公式 | theta normalization 的代数性和全共轭尺度。 |
| `New/Derivatives/Field/ChosenPlaces` | `IsChosen`, `chiMLocal`, `chiZero`, `chiM`, `CriticalPair`, `rootDisc_mem_Icc` | admissible data、两个 level primes -> chosen places、指定权 automorphic characters、有限 critical pairs、different/root-discriminant 区间 | twist family 的存在/有限性和 field-height 所有者。 |

### 2.3 FormalGroup

| 模块 | 主要对象/定理 | 严格输入 -> 输出 | 增益、损失与所有者 |
|---|---|---|---|
| `New/Derivatives/FormalGroup/FrobeniusCongruence` | `exists_rescale_theta_eq_pow_mul_one_add_smul`, `exists_negLogTheta_frobenius_congruence` | CM elliptic theta、非分裂 `p` -> `theta(pi_p z)/theta(z)^q_p = 1 mod pi_p`，故 `q_p g(z)-g(pi_p z)` integral mod `pi_p` | Frobenius 可积性来源；inert 情形关键系数为 unit，提供 sharp seed。 |
| `New/Derivatives/FormalGroup/Exponent` | `exists_exponent_tsum` | Frobenius congruence + formal parameter -> `theta(varpi z)` 等于 integral factor 乘 coupling exponential | 把一曲线 theta 转为 `HasNormalForm` 原料；损失是 `varpi` 估值。 |
| `New/Derivatives/FormalGroup/Resolution` | `IsResolution`, `thetaProd`, `rescale_thetaProd`, `pderiv_mem_multiSeriesRing` | 一维 CM theta 与线性 resolution -> 多变量 theta product、微分闭包 | 从一曲线局部定理扩展到多方向 jet。 |
| `New/Derivatives/FormalGroup/ThetaProducts` | `exists_hasNormalForm` | product of theta、partner map、非分裂 `p` -> 完整多变量 `HasNormalForm` | 正规形存在所有者；不负责 count 或 endpoint nonvanishing。 |

### 2.4 Vacuum

| 模块 | 主要对象/定理 | 严格输入 -> 输出 | 所有权 |
|---|---|---|---|
| `New/Derivatives/Vacuum/TightFrames` | `cmCurve`, `periodFactor`, `jetScale`, `IsResolutionProduct`, `exists_isResolutionProduct_of_isTightFrame` | CM lattice、tight frame、standard space -> theta translate/product resolution 与 p-adic norm `<=1` | period normalization、line-jet identity、resolution product。 |
| `New/Derivatives/Vacuum/IntegralVacuum` | `intVacuum`, `exists_intVacuum_ne_zero`, `finitePart_le_span_translates`, `exists_isJetConjugate_translates` | standard theta space -> 非零 integral vacuum；finite part 由其 translates 张成；共轭 jets 可由 translates 表示 | **seed nonvanishing** 与 translate spanning 所有者。 |
| `New/Derivatives/Vacuum/JetIntegrality` | `jetRing`, `norm_jet_thetaProd_pow_mul_le_one`, `omega_mem_standardData` | integral theta products、integral group elements -> jets integral；standard data 在 Heisenberg/Weil action 下稳定 | datum integrality 及群作用稳定性。 |
| `New/Derivatives/Vacuum/Scale` | `jet_rescale`, `norm_jetScale_sq` | homogeneous jet、period factor -> rescaled jet identity和 `||jetScale||^2=bigOmega^{-1}` | p-adic/Archimedean 尺度桥。 |
| `New/Derivatives/Vacuum/ShortVectors` | `exists_short_isTightFrame_coprime`, `exists_isTightFrame` | ideal lattice、different bounds -> 短 tight frame，且可控制 denominator/coprimality | resolution 的高度与分母成本。 |
| `New/Derivatives/Vacuum/StandardDataProducts` | `IsVacuumExpansion`, `exists_isVacuumExpansion`, `exists_jetSeries_map_eq_thetaProd_pow_mul` | standard datum -> vacuum translates 展开；jet series 映到 theta product × unit/power | 把抽象 datum 接入局部正规形的接口。 |
| `New/Derivatives/Vacuum/Divisibility` | `norm_jet_jetSeries_le_pow`, `exists_hasNormalForm_jetSeries`, `norm_schurJet_jetSeries_le_of_charges` | standard datum jet + non-split `p` -> normal form，并得到 minor/Schur jet divisibility | `Count` 到实际 theta datum 的实例化所有者。 |

### 2.5 Sharpness

| 模块 | 主要对象/定理 | 严格输入 -> 输出 | 所有权 |
|---|---|---|---|
| `New/Derivatives/Sharpness/OneCurve` | `maxDerivNorm`, `katz_divisibility_limit` | integral expansions -> 各阶导数最小可能估值和近极值系数 | 一曲线下界不可改进的 seed。 |
| `New/Derivatives/Sharpness/LeastValuation` | `leastValLE`, `scaledThetaProd`, unit-coefficient lemmas | theta products/resolutions -> 至少一个系数达到给定估值上界 | “存在某个非零/不太整系数”，不是所有系数。 |
| `New/Derivatives/Sharpness/Couplings` | `IsCouplingFamily`, `leastValLE_partnerDegree`, `leastValLE_six` | coupling family、partner degrees -> 沿 coupling 的 sharp coefficient | pairing/coupling sharpness。 |
| `New/Derivatives/Sharpness/NearPairs` | `IsNearPair`, `partnerMinTerm`, `error_le_padicValNat_lossProduct` | b-places、partner orbit -> near-pair 造成的损失可压入显式 loss product | 局部碰撞损失所有者。 |
| `New/Derivatives/Sharpness/Cases` | `leastValLE_twelve` 及 split/inert/ramified cases | 任意 prime、multi-index `l` -> `v(l!)+val12(l)` 的统一上界 | 分情况统一性；把所有素数纳入一个 bound。 |
| `New/Derivatives/Sharpness/BoundAttained` | `exists_rpow_neg_localPrimeSumTotal_le_norm_coeff` | `l_tau` 位于 weight 与 `weight+x^42` 间 -> 存在 `t!=0`、所有共轭 `||sigma t||` 有界，且每个 `p` 有一个 Taylor coefficient 达到 `p^{-localPrimeSumTotal}` | **实际非消失与锋利性所有者**；witness 可依赖 `p`，公共缩放 `t` 不依赖 `p`。 |

## 3. UpperBound：55 个模块逐文件覆盖

### 3.1 Kernels

| 模块 | 主要对象/定理 | 输入 -> 输出 | 所有权 |
|---|---|---|---|
| `New/UpperBound/Kernels/JetConjugatesAndBounds` | jet conjugates、Archimedean jet bounds | CM jet + Galois automorphism -> 共轭 jet 公式与大小界 | 共轭统一性和单 kernel Archimedean 成本。 |
| `New/UpperBound/Kernels/ThetaLiftGauge` | `Kernel.raises`, `omega_mem_raises_of_schurJet_le`, `mem_raises_predictedDivisibility` | Schur/minor jet norm bound + standard datum -> kernel action 把 gauge 提升指定指数 | jet divisibility 到 theta-lift gauge 的桥；是“提升整除阶”，不是表示重数。 |
| `New/UpperBound/Kernels/DefiniteKernelSize` | rational equivariance、integrality、definite kernel size | definite pair kernel + datum -> equivariant integral kernel 与 Weyl norm 上界 | 单 lift 的 integral/size 双控制。 |

### 3.2 Objects

| 模块 | 主要对象/定理 | 输入 -> 输出 | 所有权 |
|---|---|---|---|
| `New/UpperBound/Objects/InsertBlock` | `CentreSystem`, `IsParam`, `hasGap`, block insertion rules | 分离 centres + HC parameter -> 插入 block 后参数、符号、gap 仍受控 | theta stable-range/参数合法性。 |
| `New/UpperBound/Objects/LiftLawsModuloN` | direct/mirror data、`upOperator`, `gluedLift` | 相邻 theta pair modulo level `N` -> direct/mirror/glued operator 同一性 | level prime 上每级 lift 的代数模型。 |
| `New/UpperBound/Objects/AuxiliaryPair` | descent pair/data | source/target HC parameters、characters、levels -> definite unitary theta pair | lift 边的存在与局部条件。 |
| `New/UpperBound/Objects/LabelsAndIndexTypes` | allowed polynomials、`BlockIndex`, row/index types、idempotent `e0` | 参数 data -> 有限 label family、各级 indices、central projection | 全链标签与有限性。 |
| `New/UpperBound/Objects/Weights` | lift diagrams、`columnCount`, `branchExponent` | weights/gap/stage -> 各 place Young diagram 与列计数 | jet shape 及 Archimedean row size。 |
| `New/UpperBound/Objects/LiftChains` | `TensorChain.chain`, `kernelProduct`, `IsJointlyInvariant.sum_chain_eq_sum_kernelProduct` | 每级 kernel + class representatives -> composite chain 与 kernel-product 展开 | 多级 theta 的组合律；没有 representation-multiplicity 结论。 |
| `New/UpperBound/Objects/Parameters` | grids、signs、`paramsCorrespond_grid` | global parameters + stage indices -> 每条边 HC parameters correspond | 全级参数兼容与 uniformity。 |
| `New/UpperBound/Objects/Columns` | source forms、levels、`IsChainDatum`, `restrictedChain`, `compositeLift` | translations coefficients + twist + source form -> definite chain of `m` lifts restricted to `Y_m` | 主 p-adic/size 对象及 chain-datum contract。 |
| `New/UpperBound/Objects/Rows` | spaces `Y_j/W_j`, target parameter, descent pairs | data + stage -> lower-chain spaces、forms、target parameter | 目标侧消费者及每级 descent edge。 |
| `New/UpperBound/Objects/RowChain` | `liftY`, `lowerChain`, `lowerChainAtLevel` | target-side form + twist -> `Y_0 -> ... -> Y_m` lower chain，保 level/character/equivariance | 目标链身份。 |
| `New/UpperBound/Objects/PoincareMap` | `besselPeriod`, `poincareAt`, inner-product identities | source functional `t`、real point `g`、source form -> `Y_0` Poincare form | source witness 进入 target lower chain 的入口。 |
| `New/UpperBound/Objects/CharactersAtLevel` | characters of lifts above `N` | twist/local level data -> 每级 level character | level-prime valuation中的 character bookkeeping。 |

### 3.3 Seesaw

| 模块 | 主要对象/定理 | 输入 -> 输出 | 非消失、分母、统一性所有者 |
|---|---|---|---|
| `New/UpperBound/Seesaw/IntegralAsCosetSum` | quotient integral -> finite coset sum | level subgroups、cutoff -> 有限和，stabilizer index divides conductor norm power | unfolding 分母只来自 conductor。 |
| `New/UpperBound/Seesaw/AdmissibleCombinations` | `IsAdmissibleCombination` | vacuum translates + denominator ideal -> coefficients away from modulus integral；空 modulus 时共轭绝对和有界 | admissibility contract。 |
| `New/UpperBound/Seesaw/StandardLines` | graded lattice line decomposition | standard graded lattice -> string-line generators、shift lattice identities | unfolding support 的精确 lattice 接口。 |
| `New/UpperBound/Seesaw/GluedLevel` | `inclXFin_mem_stdLevel/levelOf` | glued lattice isometry satisfying congruence -> 属于 standard/specified level | gluing 后 level 控制。 |
| `New/UpperBound/Seesaw/Sandwich` | lattice plus/minus bounds | 相邻 graded spaces + one-sided bound -> 下一层双边 bound，或发生 split exception | support induction 与唯一例外类型。 |
| `New/UpperBound/Seesaw/EdgePairEvaluation` | finite zero terms、double-lift evaluation | 两条相邻 edge data -> finite evaluation、middle/last double lift datum | 每两级 seesaw 的显式 finite evaluator。 |
| `New/UpperBound/Seesaw/Frequency` | nonzero constant-term shift | nonzero zero-term + lattice conditions -> shift 把 lattice 映入 lattice | 非零频率的 support/integrality。 |
| `New/UpperBound/Seesaw/LevelIdeles` | chosen idele valuations、`spansLattice_gradingY` | chosen level parameters -> grading lattice 的局部 valuation 与 level inclusion | chosen primes 的尺度。 |
| `New/UpperBound/Seesaw/NeighbourLattice` | neighbour lattice/quotient/coset reps | pair of edges + split level -> finite neighbour classes与唯一 decomposition | double-lift gluing 的有限组合。 |
| `New/UpperBound/Seesaw/NeighbourVacuum` | neighbour-vacuum identity | neighbour translations + vacuum -> glued arrow tensor 的 admissible sum | vacuum 在 edge pair 下的运输。 |
| `New/UpperBound/Seesaw/AdmissibleEvaluation` | `isAdmissibleEval_finEval` | finite evaluation of edge pair + translated vacuum -> admissible combination | 每双级 denominator/norm bound。 |
| `New/UpperBound/Seesaw/GoodDatum` | evaluated datum -> glued vacuum combination | all edge evaluations + translations -> 有控制 support/denominator 的 admissible datum | 局部 evaluator 汇总。 |
| `New/UpperBound/Seesaw/UnfoldingStages` | `unfoldStage`, support lemma | double theta integrals + Bessel periods -> 逐级 unfolding；非零则 lattice bounds | 解析 unfolding 和 support 非消失条件。 |
| `New/UpperBound/Seesaw/Cut` | `cutSum`, class weights | outer variables/finite classes -> weighted finite sums，保持 admissibility | outer class 数与分母控制。 |
| `New/UpperBound/Seesaw/SeesawIdentity` | `seesaw_identity` | functional `t`、real point `g` -> 存在 `c in C^*`，对每个 twist 存在 chain datum `Psi`，对所有 ramified `phi`：`lowerChain = c * compositeLift` | `c` 非零且独立于 twist/phi；**终端身份和统一非零常数所有者**。它不保证任意选定 `phi` 的两边非零。 |

严格终式：

```text
exists c : C^*, forall twist theta,
  exists Psi, IsChainDatum theta Psi and
  forall phi in ramifiedSourceForms,
    lowerChain theta (poincareAt g t phi)
      = c * compositeLift theta Psi phi.
```

### 3.4 Divisibility

| 模块 | 主要对象/定理 | 输入 -> 输出 | 增益/损失所有者 |
|---|---|---|---|
| `New/UpperBound/Divisibility/JetExponent` | `divisibilityBound`, `le_divisibilityBound` | stage `j<m`、small nonsplit `p`、removed place set `S` -> 单级 jet exponent 至少 `gain/m - collisions + marked surplus - O(f*a log^2 b/(mp))` | 单层 gain 与 collision 分解。 |
| `New/UpperBound/Divisibility/MarkedPrimes` | marks/full marks、scaled Hecke operator | exceptional `p` -> 每个 a-place 或其 conjugate 被标记的 full mark | exceptional-prime 修复标签。 |
| `New/UpperBound/Divisibility/ChainValuation` | chain gauge lemmas | weak chain datum + standard source datum -> restricted chain gauge 为各级 bound 之和；restriction 不破坏控制 | 单级到 `m` 级累加。 |
| `New/UpperBound/Divisibility/ValuationAtNonSplitPrimes` | non-split lift valuation | marked/unmarked place sets + one lift -> predicted divisibility 减 collision | ordinary small nonsplit prime局部损失。 |
| `New/UpperBound/Divisibility/HeckeEdges` | edge realization of scaled Hecke | full mark + source forms -> Hecke operator 由 edge coordinates 表示 | 把一般 elementary-divisor theorem 接到 source lattice。 |
| `New/UpperBound/Divisibility/MarkOperator` | one scaled Hecke elementary divisors | marked prime、integral source forms -> Hecke image + `p^j` 的余长度界 | 每个 mark 的修复成本。 |
| `New/UpperBound/Divisibility/SetupAtLevel` | `Sigma_N`, level local setup | `p=N` -> 特殊 local spaces/operators/integral forms | level-prime 单独分支。 |
| `New/UpperBound/Divisibility/ChainDatumExpansion` | invariant sums、weak-chain expansion | chain datum -> glued tensor 展开为 translated vacua；composite lift = restricted weak chain | seesaw datum 接入局部 gauge；twist modulus之外 integral。 |
| `New/UpperBound/Divisibility/ValuationAtLevel` | lift valuations at `N` | level characters/direct-up laws -> 每级 N-adic valuation | `p=N` 的 gauge 所有者。 |
| `New/UpperBound/Divisibility/ColengthAtLevel` | colength of `upIntegralForms` | level-prime integral lattice -> 子模指数/余长度界 | `p=N` 的 lattice loss。 |
| `New/UpperBound/Divisibility/LocalDivisibility` | `exists_colengthDvd_gaugeLe_compositeLift`, `exists_err_gaugeLe_compositeLift` | 每个 prime、embedding、twist conductor prime to `p`、chain datum -> 子模 `S`，`colength <= err(p)*dim`，且 `GaugeLe p^(err(p)-gain(p))` | 全局局部契约；`err>=0`，大/分裂非 level 素数 `err=0`，任意有限和 `sum err(p)log p <= errorUnit`。 |

`LocalDivisibility` 是“多级 theta 提升重数”的准确版本：

```text
for each p:
  integral ramified source lattice has S of p-colength <= err(p)*dim;
  for all twists/chain data/source phi in S:
      v_p(compositeLift(phi)) >= gain(p) - err(p).
```

它只在大子模上统一，不是对所有 source form；bad-prime 修复的代价由 colength 明示。

### 3.5 ElementaryDivisors

| 模块 | 主要对象/定理 | 输入 -> 输出 | 所有权 |
|---|---|---|---|
| `New/UpperBound/ElementaryDivisors/TwistingData` | `FrobeniusCycle`, twisted GL action, depth/defect | residue extension letters + matrix variables -> Frobenius-twisted polynomial representation | 初等因子抽象环境。 |
| `New/UpperBound/ElementaryDivisors/RootLemma` | Gauss filtration、Stepanov count、root lemma | low-degree polynomial/section with many roots and jets -> degree/defect 约束 | “多重根数超过复杂度则为零”的局部代数核心。 |
| `New/UpperBound/ElementaryDivisors/InvariantAverage` | Schur-algebra averaging | degree below field size + GL action -> group average实现所需 invariant operator | 在有限域上同时控制所有 Levi translates。 |
| `New/UpperBound/ElementaryDivisors/Edges` | edge coordinates、halfway lattices、duality | parahoric cosets/lattice neighbors -> edge/dual-edge matrices | Hecke operator几何模型。 |
| `New/UpperBound/ElementaryDivisors/Depth` | deep translates are few | twisted monomials/Levi translates -> 深度大者的维数界 | 坏深度子空间成本。 |
| `New/UpperBound/ElementaryDivisors/FrobeniusFactors` | generic matrices under Frobenius substitutions | exponent tensors -> weight、defect、factorization | root lemma 的多 letter 编码。 |
| `New/UpperBound/ElementaryDivisors/AveragingMap` | simultaneous defect removal | polynomial module -> averaging map，所有 Levi translates 的大 defect 同时消去 | 非逐 translate 修复的新工具。 |
| `New/UpperBound/ElementaryDivisors/PieriCone` | interlacing cone/slab volume | partitions/step map -> 允许 diagram 数与体积界 | bounded-defect 维数的凸几何估计。 |
| `New/UpperBound/ElementaryDivisors/DefectCount` | dimension of bounded defect | degree/rank/Frobenius letters -> 低 defect 子空间维数界 | colength 主误差。 |
| `New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem` | `elementary_divisors`, `_length` | valuation domain、Frobenius cycle、large-degree hypotheses、edge Hecke factorization -> `Y L + p^m L` 在 `L` 中余长度指数 `<= (3*c_div+theta*m)|X||I|` | exceptional Hecke repair总定理；不创造 nonzero vector，只说明大子模可达。 |

### 3.6 Size

| 模块 | 主要对象/定理 | 输入 -> 输出 | 所有权 |
|---|---|---|---|
| `New/UpperBound/Size/ShortColumns` | `localPrimeSum`, `localPrimeSumTotal`, `gain`, `loss`, `IsShort`, `span_isShort_ramifiedSourceForms_eq_top` | parameters -> primewise requested divisibility；短 integral forms 张成 ramified source forms | `gain(p)=m*(...)` 定义和可选短 source witness 的 owner。 |
| `New/UpperBound/Size/ClassCount` | `card_stdClasses_le` | CM field、rank、different 中整数 `N` -> definite genus class 数显式界 | class-sum 成本。 |
| `New/UpperBound/Size/Estimates` | prime grouping、`allowedLoss`, `sum_allowedLoss_mul_log_le` | admissible data -> rows/jets/classes/allowed losses 的数值不等式 | 所有误差汇总 `<= errorUnit`。 |
| `New/UpperBound/Size/ArchimedeanSize` | `chainSize`, `weylNormSq_compositeLift_le`, good projection lemmas | untwisted chain datum、source共轭范数 `<=exp(B)` -> target squared norm `<= exp(B+mainAmount-m*totalRemainder+2*sum gain log p+errorUnit)` | Archimedean 成本与最终乘积公式上界；只对 trivial twist 的 size theorem。 |

## 4. 增益—损失闭环

对 small nonsplit `p`：

```text
单层： divisibilityBound(j,p,S)
       >= gain(p)/m - collisionLoss(j,p,S) - analyticError/m + markedSurplus.

m 层： v_p(restricted/composite chain)
       >= gain(p) - totalCollisionLoss - levelLoss.

坏素数：在子模 S_p 上，用 scaled Hecke operators 恢复到
       >= gain(p) - err(p),
       colength(S_p) <= err(p) * dim.

全素数：sum_p err(p) log p <= errorUnit.
```

Archimedean 侧出现 `+2*sum gain(p)log p`，这是 squared norm 与 p-adic lower bound 对接时的同一预算项，不是免费增益。最终矛盾需要另一个 determinant/product-formula 消费者把 p-adic divisibility 和 Archimedean size 放进同一个非零代数数/行列式。本审计目录只提供 upper-bound 侧，不单独完成最终 determinant contradiction。

## 5. 可迁移到 Schanuel 的新工具

### T1. 正规形—minor jet 编译器

抽象接口：若关系函数 `F` 在每个目标素数具有

```text
F(varpi*z) = W(z) * exp(sum lambda[e,j] * coupling(e,z)^(p^j)),
```

其中 `W` integral，则 `NullFrames + Count` 把它编译成对 Schur/minor jets 的显式整除界。它比“构造高阶辅助多项式”更精确：增益按 diagram boxes 计，链式法则损失由 determinant 明付。

Schanuel 缺口：尚无把任意假设的指数代数关系编码成这种 CM-Frobenius coupling normal form 的定理。

### T2. Charge bookkeeping

marked places 可删掉 height-one columns，同时用 row charges 支付；这允许不同素数使用不同局部方向而仍得到一个全局可求和损失。对 Schanuel，可尝试把“被迫退化的指数方向”标记并由外部高度/导数 charge 支付，而不是要求所有方向同时横截。

缺口：需要 actual exponential relation lattice 上的 partner involution 和 charge conservation。

### T3. Sharpness witness 与公共缩放

`BoundAttained` 的模式是：公共 `t!=0` 有全共轭高度界；每个 `p` 可选不同 coefficient/indicator datum 达到局部估值。这避免要求一个 coefficient 同时在所有素数 sharp。

对 Schanuel 的潜在用途：允许每个素数选择不同 Plucker/jet coordinate，但最终通过公共 determinant line 或 norm 把它们汇总。

缺口：局部最优坐标目前没有共同的 actual Schanuel determinant consumer；若坐标依赖 `p`，不能直接对单一代数数使用乘积公式。

### T4. 多级 theta/divisibility amplifier

链长 `m` 线性放大 `gain`；每级不是复制同一 automorphic representation，而是把一个有正规形的 kernel jet 的局部整除阶加入链估值。抽象 contract：

```text
ThetaDivisibilityAmplifier(seed, m):
  seed_nonzero
  + per_level_normal_form
  + chain_transport
  + endpoint_identity_nonzero_constant
  + total_local_loss <= epsilon * total_gain
  + archimedean_cost compatible with product formula.
```

Schanuel 缺口有五个，任何一个缺失都不能称为放大器实例：

1. 任意指数关系的非零 seed period；
2. 每级 lift 保留 actual evaluation labels，而非只保抽象 representation；
3. 每级产生严格正的新增 jet/divisibility，不只是重写同一估值；
4. seesaw endpoint 与 Schanuel determinant/Gram consumer 相同；
5. norm、conductor、colength 总成本小于净增益。

### T5. Exceptional-prime repair by large submodule

无需逐向量恢复最佳整除，只需构造小 colength 子模 `S_p`；若 short vectors span，随后可从交中选到非零/生成 witness。这是对传统“每个坏素数单独修正辅助多项式”的升级。

Schanuel 缺口：需要一个有限维 integral source lattice，其维数与高度预算可控，且 actual relation witness 可在所有 `S_p` 的交中选取同时保持非消失。

### T6. Simultaneous averaging over all Levi translates

`InvariantAverage + AveragingMap` 同时消除所有 translates 的大 defect；不是 union bound。可迁移为对多参数指数 jets 的对称平均，压低所有 chart/flag 上的坏 defect。

缺口：指数关系空间尚无对应有限域 polynomial representation、Frobenius letters 与 degree<field-size 条件。

### T7. Seesaw as an endpoint-identity owner

seesaw 的价值不是创造 multiplicity，而是给出一个统一 `c in C^*`，把“易做局部整除的 definite chain”与“真正目标 period/lower chain”对齐。对 Schanuel，必须寻找一个类似交换方块，使 Common–Roy/auxiliary determinant 的 actual evaluation 等于可放大的 theta chain。

缺口：当前没有该交换方块；一般指数图 `G_a^n -> G_m^n` 与 unitary dual pairs 之间没有现成 seesaw identity。

## 6. 对 Schanuel 的准确判定

### 已得到的方法论推进

1. “多级 theta 提升重数”的数学含义现已精确化为 **链式 jet/divisibility amplification**，且源码给出线性 `m` 增益、collision loss、exceptional repair、conductor denominator 与 Archimedean cost 的独立 owner。
2. 可复用的最强新范式是：`normal form -> minor jet -> kernel gauge -> m-level chain -> Hecke colength repair -> seesaw endpoint -> product formula`。
3. sharpness 模块说明局部 bound 不是纯上界幻觉：存在 coefficient 达到相应尺度；但该 coefficient 可随素数改变，仍需 global patching。

### 尚未得到的 Schanuel 证明环节

1. **关系编码缺口**：从假设 `trdeg_Q Q(z_i,e^{z_i})<n` 到本框架 `HasNormalForm` 的函子缺失。
2. **实际非消失缺口**：Integral vacuum 的非零不等于 Schanuel actual determinant/period 非零。
3. **统一坐标缺口**：sharp coefficient 依赖 `p`；乘积公式要求同一个非零代数对象或受控 norm。
4. **终端消费者缺口**：seesaw lower chain 尚未识别为 Common–Roy exterior determinant/Gram line。
5. **成本不等式缺口**：即便构造接口，也须证明 `sum gain log p` 严格超过 Archimedean、height、conductor、colength、endpoint normalization 总成本。

所以本分支提供的是一个可验证的放大器设计和五个明确供应商，不是 Schanuel 证明。下一步最有价值的严格目标是：

> 构造一个从 actual exponential relation lattice 到有限维 integral jet source lattice 的映射，使某个固定 exterior determinant 同时 (i) 非零，(ii) 对所有 `p` 接收 `Count` 的局部增益，(iii) 作为 seesaw 或替代交换恒等式的同一终端值。

## 7. 覆盖清单

以下路径是本报告逐项审阅的权威清单；checker 将其与源树比较：

```text
New/Derivatives/Divisibility/Count
New/Derivatives/Divisibility/NormalForm
New/Derivatives/Divisibility/NullFrames
New/Derivatives/Field/ChosenPlaces
New/Derivatives/Field/PrimeDecomposition
New/Derivatives/Field/WeilData
New/Derivatives/FormalGroup/Exponent
New/Derivatives/FormalGroup/FrobeniusCongruence
New/Derivatives/FormalGroup/Resolution
New/Derivatives/FormalGroup/ThetaProducts
New/Derivatives/Sharpness/BoundAttained
New/Derivatives/Sharpness/Cases
New/Derivatives/Sharpness/Couplings
New/Derivatives/Sharpness/LeastValuation
New/Derivatives/Sharpness/NearPairs
New/Derivatives/Sharpness/OneCurve
New/Derivatives/Vacuum/Divisibility
New/Derivatives/Vacuum/IntegralVacuum
New/Derivatives/Vacuum/JetIntegrality
New/Derivatives/Vacuum/Scale
New/Derivatives/Vacuum/ShortVectors
New/Derivatives/Vacuum/StandardDataProducts
New/Derivatives/Vacuum/TightFrames
New/UpperBound/Divisibility/ChainDatumExpansion
New/UpperBound/Divisibility/ChainValuation
New/UpperBound/Divisibility/ColengthAtLevel
New/UpperBound/Divisibility/HeckeEdges
New/UpperBound/Divisibility/JetExponent
New/UpperBound/Divisibility/LocalDivisibility
New/UpperBound/Divisibility/MarkedPrimes
New/UpperBound/Divisibility/MarkOperator
New/UpperBound/Divisibility/SetupAtLevel
New/UpperBound/Divisibility/ValuationAtLevel
New/UpperBound/Divisibility/ValuationAtNonSplitPrimes
New/UpperBound/ElementaryDivisors/AveragingMap
New/UpperBound/ElementaryDivisors/DefectCount
New/UpperBound/ElementaryDivisors/Depth
New/UpperBound/ElementaryDivisors/Edges
New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem
New/UpperBound/ElementaryDivisors/FrobeniusFactors
New/UpperBound/ElementaryDivisors/InvariantAverage
New/UpperBound/ElementaryDivisors/PieriCone
New/UpperBound/ElementaryDivisors/RootLemma
New/UpperBound/ElementaryDivisors/TwistingData
New/UpperBound/Kernels/DefiniteKernelSize
New/UpperBound/Kernels/JetConjugatesAndBounds
New/UpperBound/Kernels/ThetaLiftGauge
New/UpperBound/Objects/AuxiliaryPair
New/UpperBound/Objects/CharactersAtLevel
New/UpperBound/Objects/Columns
New/UpperBound/Objects/InsertBlock
New/UpperBound/Objects/LabelsAndIndexTypes
New/UpperBound/Objects/LiftChains
New/UpperBound/Objects/LiftLawsModuloN
New/UpperBound/Objects/Parameters
New/UpperBound/Objects/PoincareMap
New/UpperBound/Objects/RowChain
New/UpperBound/Objects/Rows
New/UpperBound/Objects/Weights
New/UpperBound/Seesaw/AdmissibleCombinations
New/UpperBound/Seesaw/AdmissibleEvaluation
New/UpperBound/Seesaw/Cut
New/UpperBound/Seesaw/EdgePairEvaluation
New/UpperBound/Seesaw/Frequency
New/UpperBound/Seesaw/GluedLevel
New/UpperBound/Seesaw/GoodDatum
New/UpperBound/Seesaw/IntegralAsCosetSum
New/UpperBound/Seesaw/LevelIdeles
New/UpperBound/Seesaw/NeighbourLattice
New/UpperBound/Seesaw/NeighbourVacuum
New/UpperBound/Seesaw/Sandwich
New/UpperBound/Seesaw/SeesawIdentity
New/UpperBound/Seesaw/StandardLines
New/UpperBound/Seesaw/UnfoldingStages
New/UpperBound/Size/ArchimedeanSize
New/UpperBound/Size/ClassCount
New/UpperBound/Size/Estimates
New/UpperBound/Size/ShortColumns
```

