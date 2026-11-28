# RH 证明工程到超越数论的机制迁移目录

日期：2026-11-26

## 0. 边界

本文不是 RH 结论摘要，也不是 `RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md`
的另一种排版。后者回答“还缺什么”；本文只回答：RH 工程中哪些证明机制已经能写成
可检查的抽象接口，它们迁移到 Schanuel 路线时需要哪些新供应者，什么证据会使迁移
立即失效。

每项均区分三层：RH 中的来源链、与领域无关的接口、Schanuel 候选消费者。来源链
成立不蕴含候选消费者已满足接口；类比、同秩、同 Smith 因子或数值实验均不算桥。
成熟度含义如下：

- `MATURE_RH_CORE`：RH 内直接来源链与局部接口已有固定文件检查；迁移实例仍须另证；
- `PARTIAL_COMPOSITION`：逐层机制成立，但跨层或终端 consumer 绑定尚未闭合；
- `CONDITIONAL_TRANSFER`：接口和反例已精确化，目标领域供应者尚未给出。

## 1. LGC：估值到同一全局格的编译器

**机制类别：局部—整体；成熟度：`MATURE_RH_CORE`。**

- **RH 精确来源对象/引理链**：II1 的活动路线
  `adm2 -> perToVal2F/span -> val2AllAtRF -> divClausesR_of -> wordFacts -> linkDIVt`。
  其中 `FiniteDivisorShift` 把有限支撑的整数估值函数编译为唯一 shifted lattice，
  `ValuationToDualContainment` 再由逐 height-one prime 的非负估值推出全局 dual-lattice
  containment。具体接口见 `RH-II1-WHOLE-METHODOLOGY-AUDIT.md` §4.1--4.6。
- **抽象接口**：输入 Dedekind 域上的 full lattice、有限支撑 divisor、生成元上的
  zero-or-high valuation、局部 pairing identity；输出一个全局 shifted saturated lattice、
  精确局部 index/slope shift，以及全局 dual containment。输出必须是一个对象，不能为
  每个素点另选缩放因子。
- **迁移所需假设**：关系系数落在可控整数环；坏素点有限；局部化忠实；pairing 与
  最终 product-formula normalization 使用同一格；饱和与 torsion 被显式记录。
- **Schanuel 候选消费者**：`UniversalActualSaturatedEndpoint` 的 finite divisor、
  `CommonRoyCertificate` 中 `a_N Z*1` 的像理想，以及关系素理想固定后 T4 endpoint 的
  primitive constant line。
- **反例/失效条件**：无限 shift support；非 full-rank 格；局部 scalars 互不兼容；
  只证 norm bound 而无 membership；先在非饱和商上算 index；theta/CM 供应者被直接
  改名移植。
- **成熟度证据**：`computations/rh_ii1_seven_asset_audit.py` 与固定六文件 source
  checker；S3 活动 consumer 已核对，deep supplier、S4 compiled closure 与 outer-tower
  normalization 仍不属于此成熟声明。

## 2. DGL：有限 index 与无限 Gram 的同线配对

**机制类别：determinant/Gram；成熟度：`MATURE_RH_CORE`。**

- **RH 精确来源对象/引理链**：II2 的
  `untwisted_choice -> second_step_refined_weak -> divisor_bounds_chain_weak ->
  divisor_bounds_sum -> slope_bounds`；核心 `lemmaRb` 在同一 reference Gram determinant
  上依次使用 quotient metric、determinant Cauchy--Schwarz、product formula、局部
  basis-change/index 与 `v,star(v)` 配对。`dual_lattice_measure ->
  dual_polygon_identity` 同时携带 different/discriminant 的 affine rank shift。
- **抽象接口**：`SaturatedDeterminantLine(L,N,g_v)` 返回 primitive based line
  `det(N_sat)`、有限 relative index、正交 quotient Gram、trace-dual affine shift，满足
  一条共同 basis-change identity。有限项与无限项是同一 determinant ratio 的两种实现。
- **迁移所需假设**：同一有理子空间、同一饱和整数格、共同 based line；所有无限位
  metric 已正规化；basis transport 是 isometry 或携带显式 condition-number；product
  formula 确实作用于该 reference determinant。
- **Schanuel 候选消费者**：`WeightedTerminalActualQuotientBridge`，要求在 actual
  augmented endpoint 上同时产生 finite divisor、primitive Pluecker ratio 与
  `S_N^T G_T2,N S_N` 的 rank-one quotient Gram。
- **反例/失效条件**：同 Smith 不同 metric；unimodular 被误当 isometric；T2 与 T4
  使用不同 source basis；raw Euclidean Gram 临时替换 weighted Gram；有限 denominator
  和 Gram distortion 重复收费。现有权重 2 反例已经严格说明 finite invariants 不决定
  metric。
- **成熟度证据**：`RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md` 的活动 source graph 与
  `computations/rh_ii2_seven_asset_audit.py`；Schanuel 侧 actual weighted same-object bridge
  仍为 `CONDITIONAL_TRANSFER`，不能由固定 `96951/779` 或 `32317/46740` 数值推出。

## 3. OPT：一次收费的 determinant tower

**机制类别：once-paid；成熟度：`PARTIAL_COMPOSITION`。**

- **RH 精确来源对象/引理链**：II2 的 paired determinant/HN layer-cake 与 III2 的
  `CovolumeBoundOfX -> eventual_L3_of_covolume_alt -> linked_bundles_l3_of_open_alt ->
  CovolumeBoundThirdPlaceSeries -> row_rRows_stage0_alt -> row_rRows_of_parts_alt`。
  抽象组合定理为 `ONCE-PAID-DETERMINANT-TOWER-THEOREM.md`。
- **抽象接口**：一条 finite well-founded chain 共用 `L` 与 `Lambda=det(L)`；局部递推
  `H_i <= H_(i+1)+delta_i+c e_i+beta_i M_i`，再由 `DET-COCYCLE`、`JOINT-ENERGY`、
  `BAD-RANK`、`TERMINAL` 输出 `H_0 <= T+D+cE+B`，不得出现隐藏塔长乘子。
- **迁移所需假设**：strict progress 与显式 `m(X)`；相邻层同一 based line 或受控
  isogeny；全塔 summed energy；坏方向的 rank share 和统一 loss；独立 terminal estimate；
  charge owner 唯一。
- **Schanuel 候选消费者**：在同一 actual certificate family 上合成
  `MetrizedAugmentedEndpointBridge` 与 `WeightedTerminalEstimate`，把相邻 Roy/T4 窗口
  的 determinant increments 和 T2 terminal Gram 只支付一次。
- **反例/失效条件**：逐层 inverse norm 相乘；每层换格或换 metric；只有共同核为零而
  无 summed energy；终端对象换成独立原型；从 consumer 中“没看见 row multiplier”
  推出 loss-free composition。
- **成熟度证据**：抽象 telescoping checker
  `computations/once_paid_determinant_tower_audit.py` 通过；但实际 F14 consumer 把
  `covol := hL3 ... i` 与 `miStar := hM ... i` 分立保存，六项
  `ChainCompositionCertificate` 全部 absent。该负证据由
  `computations/rh_iii2_f14_l3_terminal_consumer_audit.py` 固定 12 文件核验。因此成熟
  声明只覆盖组合定理，不覆盖 RH 全塔实例，更不覆盖 Schanuel。

## 4. WSC：选择性窗口与闭合边界分离

**机制类别：窗口闭合；成熟度：`MATURE_RH_CORE`（解析窗口）+
`CONDITIONAL_TRANSFER`（代数 forward closure）。**

- **RH 精确来源对象/引理链**：I1 的
  `level_family -> formB -> zeroFree_of_rpow_window -> lemmaL -> landau_window ->
  zeroFreeOn`。`PoleData`、`WindowHypU`、正权 symmetrized family 与单侧窗口
  `C=1, delta=la-1` 共同把全局异常压入一个可选局部窗口。
- **抽象接口**：`SelectiveWindowCertificate` 分开记录 kernel concentration、坏参数有限
  集、窗口 transport、两侧 tail budget 与 downstream consumer。对于链复形还必须另有
  `ForwardClosureCertificate`：有限 requested set 在 differential support 下闭合，并显式
  返回 boundary/face cells。
- **迁移所需假设**：解析侧需要正权、唯一最近主部、严格 base gap、双尾界；代数侧需要
  differential 的有限平移支撑、square-zero、based integral inclusion/projection，以及
  node/mode 轴不越出 Roy 小值域或有独立 halo absorption。
- **Schanuel 候选消费者**：Roy full-box smallness 的子窗选择；T4 multiplier/jet/mode
  endpoint 的 finite forward closure；`CRC1-FINITE-FORWARD-CLOSURE-THEOREM` 与
  `CRC1-ROY-HALO-ABSORPTION.md` 的组合。后者已闭合“节点保持、导数阶
  `O_p(N^s0)`、总对数高度 `O_p(N^s0 log N)`”条件下的解析吸收；原始列的节点/box
  支撑及 `B_raw=o(N^u)` 也已闭合。剩余的是从 raw packet 到实际增广 endpoint 的
  `H_change=o(N^u)`，即受控扩张零同伦，而不是节点支撑。
- **反例/失效条件**：对称窗口混入另一侧零点；非正权或多个等距主部；平均窗口冒充
  pointwise window；把 RH 的解析窗口直接当作 chain subcomplex；截断后遗漏 returned
  face/corner；forward closure 扩张 node label 到 Waldschmidt 小值盘之外。
- **成熟度证据**：解析链由 `computations/rh_i1_concrete_landau_interface_audit.py`
  固定 11 文件核验。它不提供代数 differential closure；后者必须由 Schanuel 侧独立
  checker 证明。这一分离是本机制的主要防误用结论。

## 5. CCC：证书携带到活动消费者

**机制类别：证书携带；成熟度：`MATURE_RH_CORE`（审计纪律）+
`PARTIAL_COMPOSITION`（全链实例）。**

- **RH 精确来源对象/引理链**：I2 的
  `HostFactsS -> cardI/ounram/lunram/lsplit/ld -> askExp -> ch_balance ->
  CharacterBalanceMoves.core -> Deduction.ch_core` 保留 Fourier convention、五个不同来源
  的 factor-two 与 exact-zero steps；III2/F14 则给出反例：`covol`、`miStar` 被装入同一
  record 但没有 cross-cover determinant、joint energy 或 terminal composition。
- **抽象接口**：`CarrierCertificate` 必须携带 object key、normalization、quantifier
  prefix、provider identity、charge owner、failure witness、active consumer occurrence。
  每个 adapter 给 equality、based isomorphism 或 controlled isogeny；record constructor
  本身不产生数学证据。
- **迁移所需假设**：声明—adapter—consumer 有可追踪活动边；所有字段在运输中保持；
  source/compiled/axiom/semantic 四种证据分层；higher-order/whole-record consumer 不被
  文本搜索误判。
- **Schanuel 候选消费者**：`CommonRoyCertificate` 从 actual T4 endpoint 经 T2 weighted
  metric 直达 Gate I；需要同时携带 finite divisor、primitive constant、evaluation、
  weighted Gram、Roy smallness 与 outer quantifiers。
- **反例/失效条件**：import 当 proof edge；同名 theorem 拼接；局部 theorem 已闭合但
  A4/Gate-I callsite 不存在；把 constructor 当 supplier；把 fixed-slice negative search
  误报为全局不存在证明。
- **成熟度证据**：`computations/rh_i2_active_fourier_consumer_audit.py` 证明局部链和收费
  类型闭合，同时明确 `ch_top -> ch_core -> A4` join 开放；F14 checker 证明仅“字段同处
  一个 record”不足以形成组合证书。

## 6. FCO：有限费用唯一所有权图

**机制类别：有限费用所有权；成熟度：`MATURE_RH_CORE`，端到端为
`PARTIAL_COMPOSITION`。**

- **RH 精确来源对象/引理链**：II1 把 valuation、exact-local-global、arch-norm、numeric
  absorption 分型；II2 把 finite index、paired Gram、field normalization、frame defect
  分到唯一收费点；II3 在 internal chain、terminal pairing、covolume、distinguished
  place、metric frame、exact mean、main cancellation、residual error、final scale 九处
  收费；II4 把 exact zero/product-one 与 quantitative rate 分开。
- **抽象接口**：有向无环的 `ProviderTypedBudgetGraph`。每条收费边记录
  `(object_key, provider_type, index_set, quantifier_domain, amount, owner, consumer,
  merge_permission)`；exact identity 的 amount 必为零；共享费用只有一个 owner；静态
  `rank-charge lint` 检查 rank/place/row/cover/window 因子首次出现和复用位置。
- **迁移所需假设**：所有 provider 输出同一 normalization；finite family 后才能取共同
  threshold；费用的代数来源可区分；消费者图无环；跨 adapter 的 determinant scale
  有显式运输等式。
- **Schanuel 候选消费者**：Gate I 总账中 `D_fin`、常数像指数 3、evaluation shear、
  relation-resolution divisor、weighted Gram distortion、Roy halo 与 terminal reciprocal
  height 的唯一 owner；尤其禁止 face determinant、Smith divisor 和 Gram loss重复收费。
- **反例/失效条件**：数值都等于 2 就合并来源；exact cancellation 被记成损失；同一
  denominator 在 finite 与 metric bridge 各收一次；先逐窗口收费再声称 once-paid；
  `forall x exists C_x` 被合成 `exists C forall x`。
- **成熟度证据**：各 II1/II2/I2 固定 checker 与
  `computations/rh_global_charge_owner_audit.py` 提供局部实证；端到端全分支 owner
  reconciliation 仍开放，故本项不能声称 RH 或 Schanuel 已闭合。

## 7. 组合顺序与停止规则

六项不是可任意重排的技巧清单。对 Schanuel 的候选组合顺序应为：

```text
LGC 固定饱和整数对象
  -> WSC 产生有限且真实闭合的 endpoint
  -> CCC 把 finite/evaluation/metric 字段带到同一 active consumer
  -> DGL 在同一 based line 上配对 finite index 与 weighted Gram
  -> FCO 删除重复收费并统一量词
  -> OPT 仅在 chain certificate 六字段齐全后做全塔 telescoping。
```

任一步只存在类比、独立原型或固定数值时，组合必须停在该步。特别地：当前材料不允许
宣称 Schanuel 猜想已证明；也不允许用 OPT 的抽象定理掩盖 actual weighted endpoint、
Roy halo、adjacent bulk 或终端 estimate 的缺失。
