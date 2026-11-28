# RH 证明过程：失败分支、最小反例与修复范式目录

日期：2026-11-26

## 1. 目的与结论边界

本目录把 RH 整理过程中已经出现的失败分支转化为可迁移的方法论资产。每项均按

```text
症状 -> 错误抽象 -> 最小反例 -> 修复接口 -> 机器证书 -> Schanuel 价值
```

记录。这里的“失败”有三种不同含义：

1. `EXCLUDED`：一条推理规则被反例排除；
2. `FALLBACK`：包装器的信用被剥离，但有独立实质供应者；
3. `OPEN`：数学路线可能成立，但缺对象、消费者或证据连接。

`OPEN` 不是反例，机器检查器 PASS 也只表示缺口被诚实保存。本目录不宣称 RH 证明、
其形式化忠实性或 Schanuel 猜想已经闭合。

## 2. 十三类失败与修复范式

### P01 导入可达性冒充活动证明路线

- **症状**：某定理被导入、同目录出现，或有兼容输出类型，便被计入最终 proof credit。
- **错误抽象**：module reachability 等同于 proof-term/declaration consumer edge。
- **最小反例**：`link_alt` 与 `link_alt_alt_bis` 是平行 `LinkS` provider；前者被后者
  导入但未被调用。`LinkS` 也只是 `GlobalTheoremInputs` 的一个字段，且没有记录的
  `ChainTied -> Row0b/VWin` adapter。
- **修复接口**：`ActiveConsumerSlice(provider, occurrence, objectKey, consumer)`；负搜索
  必须附固定文件范围，不得外推全库不存在。
- **机器证书**：`computations/rh_f13_o2_trace_to_a4_route.py`、
  `computations/rh_end_to_end_failure_dag_a8.py`。
- **Schanuel 价值**：论文、原型或 raw Roy box 的存在不能代替最终 endpoint 中的实际
  consumer occurrence。

### P02 “没有文本投影”误判字段死亡

- **症状**：record 字段未以 `.field` 出现，便标为 unused/dead。
- **错误抽象**：只承认显式投影，忽略 whole-record、typeclass、coercion、abbreviation
  与 higher-order passage。
- **最小反例**：`D7 -> TV.XV` coercion 隐式供给 `condV/GalE`；`Closed.and` 将谓词整体
  传入后调用。反向的真 dead witness 是 `FamP.Large` 的 `t` 槽实际归约为 `True` 且由
  `trivial` 填充，但该结论只在该 consumer 作用域内成立。
- **修复接口**：`HiddenChannelCertificate(channel, normalizedConsumer,
  synthesizedTerm, scopedConsequence)`；缺投影只能判 `OPEN`。
- **机器证书**：`computations/rh_hidden_channel_interface_audit_batch1.py`。
- **Schanuel 价值**：关系分解或 Hasse 数据可能经隐式基变换消费；反之，未出现显式
  node 标签也不能证明最终 `H_change` 不使用该数据。

### P03 薄包装器为未使用前提领取数学信用

- **症状**：包装器签名列出 LLC、converse、finite-GL 等强前提，方法论总账便把它们
  记作该结论的供应者。
- **错误抽象**：signature premise 等同于 normalized body dependency。
- **最小反例**：`field_of_starFull_alt _ _ _ H = pairU_of_star_alt H`；
  `carU_of_finite_gl_recT _ _ h = h`。前三项或前两项不参与 proof body。
- **修复接口**：`AssumptionUseCertificate(used, ignored, substantiveSupplier,
  activeConsequence)`，信用归实际 body supplier。
- **机器证书**：`computations/rh_published_input_semantic_audit_a7.py`。
- **Schanuel 价值**：引用一个含强假设的超越定理包装器，不能让未进入 determinant/
  endpoint 的假设自动产生小值或非消失信用。

### P04 名称、类型和数学模型漂移

- **症状**：字段名暗示 substantive theorem，实际类型却是占位模型。
- **错误抽象**：advertised name 等同于 intended proposition。
- **最小反例**：`siegelEisensteinSimplePole` 槽的实际类型是
  `UnusedSlot72`，定义归约为 `True`，body 为 `trivial`；仓库另有真正的
  `SiegelEisensteinSimplePole` 类型。
- **修复接口**：`PublishedInputSemanticCertificate` 同时记录 intended proposition、
  normalized type、model class、assumption use 与 active consequence。
- **机器证书**：`computations/rh_published_input_semantic_audit_a7.py`。
- **Schanuel 价值**：论文标题、lemma 名称或“周期/指数周期”标签不能替代精确量词、
  数域、节点和度量模型。

### P05 同名、同秩或可同构冒充同一对象

- **症状**：source/target 名称相近、rank 相同或存在抽象同构，便直接运输估计。
- **错误抽象**：shape equality 等同于 based same-object identity。
- **最小反例**：`K_ROW=K_ROWT=K_MROW` 可由定义展开证明，但 `K_ROW`、`K_VWIN`、
  `K_EVERY`、`K_RH` 是不同 proposition。`vwin_of_row` 虽有 Lean implication，仍缺
  field/place/character/window/401/cost 的统一对象键。
- **修复接口**：`ObjectKeyTransportCertificate(sourceKey,targetKey,transportClass,
  normalization,cost,evidence)`；只允许 equality、based iso、controlled transport、open。
- **机器证书**：`computations/rh_top_chain_object_key_audit_batch1.py`。
- **Schanuel 价值**：Smith 等价、相同维数或独立选出的多项式不能代替同一饱和格、
  同一 weighted Gram 与同一评价泛函。

### P06 四本证据账跨工件拼接

- **症状**：source、compiled membership、axiom set、semantic row 分别存在，便宣称同一
  定理节点已验证。
- **错误抽象**：FQN/name 对齐等同于 commit/toolchain/export/object hash 对齐。
- **最小反例**：A6 十个承重节点均有 source、compiled membership、semantic row，最终
  export 还有 axiom set；但 compiled index 没有 canonical commit/export key，也无单节点
  object hash，故 `fully joined rows=0`。
- **修复接口**：`FourLedgerArtifactJoinCertificate`，以 source commit、Lean、Mathlib、
  export/index/object hashes 为 join key；任一列缺失保持 OPEN。
- **机器证书**：`computations/rh_four_ledger_artifact_join_audit.py`。
- **Schanuel 价值**：计算实验、文档证明、Lean prototype 与最终定理必须绑定同一参数和
  对象版本，不能跨实验拼证书。

### P07 数值相等冒充同一费用，或恒等式被重复收费

- **症状**：多个因子都等于 `2`，便合并、抵消或由一个替代另一个；精确恒等式也被记
  为误差。
- **错误抽象**：numerical value 等同于 typed origin/owner。
- **最小反例**：I2 的 group half、inert coset、ramified inertia、delta normalization、
  per-term error 五个 `2` 有不同 origin/consumer。`sum_cut` 与 `ASK-MAIN=De` 是零成本
  恒等式，`De` 的估计才收费。
- **修复接口**：`TypedCharge(provider,owner,objectKey,consumer,costClass)`；合并必须同时
  满足 same object、same typed origin、same active consumer。
- **机器证书**：`computations/rh_i2_active_fourier_consumer_audit.py`、
  `computations/rh_global_charge_owner_audit.py`。
- **Schanuel 价值**：有限位 denominator、archimedean Gram loss、halo height 即使指数相同
  也不能合并；精确 Koszul/Hasse cancellation 必须在估计前执行。

### P08 同一 record 打包冒充同一主控量

- **症状**：多个误差字段由同一个结论 record 输出，便声称只需一个 summable majorant。
- **错误抽象**：interface synchronization 等同于 provider identity。
- **最小反例**：`LinkS_at` 的 off-diagonal、diagonal、total mass 分别来自不同字段和
  provider；只有 `OOLintSumC -> {integrability, absolute convergence}` 是真正的一量多用。
- **修复接口**：`ProviderTypedBudgetGraph`，区分 `ZERO/SUM/PSD/EXACT-PROD/THRESHOLD/
  NUMERIC`，并正交标注 `QUAL-FINITE` 与 `QUANT-RATE`。
- **机器证书**：`computations/rh_ii4_seven_asset_audit.py` 与
  `computations/rh_ii4_quant_rate_reconciliation.py`（供应链局部证书；全 II4 未闭合）。
- **Schanuel 价值**：同一 endpoint record 内的 smallness、saturation、metric 与 torsion
  不共享一笔预算；必须按 provider 分账，再在最终接口汇合。

### P09 局部消费者没有显式倍数，误推全塔无损

- **症状**：逐行 assembler 只写 `covol := hL3 ... i`，没有显式求和，于是宣称没有
  tower/cover multiplicity loss。
- **错误抽象**：local syntactic absence 等同于 global composition theorem。
- **最小反例**：`covol` 与 `miStar` 是分立字段；固定链既没有 L3 求和，也没有共同
  determinant line、`m(X)`、cross-cover metric、joint energy、terminal estimate 或 owner。
  因而既不能宣称无损，也不能人为加 row-count multiplier。
- **修复接口**：六字段 `ChainCompositionCertificate`：chain determinant line、`m(X)`、
  metric normalization、joint energy、terminal estimate、once-paid owner。
- **机器证书**：`computations/rh_iii2_f14_l3_terminal_consumer_audit.py`。
- **Schanuel 价值**：单节点 Roy 小值不等于沿 relation/cover/jet 链无损；链成本必须由
  同一 composition certificate 所有。

### P10 局部供应者存在，误推终端消费者已经绑定

- **症状**：局部 theorem、兼容字段或完整 bundle 的某一分量存在，便把信用送入最终
  Count/VWin/RH。
- **错误抽象**：provider existence 等同于 terminal provider-to-consumer binding。
- **最小反例**：I2 的 `ch_balance/ch_top/ch_core` 本地结构清楚，但没有 actual family
  callsite 把 `ch_top` 作为同一 `IdentU` 对象的 `hTop` 送入 `ch_core`，也没有到 A4 Count
  branch 的边；F13 的 `LinkS` 也只兼容 bundle 一个字段。
- **修复接口**：`TerminalBindingCertificate(providerOccurrence,sameObjectKey,
  adapter,consumerOccurrence,chargeOwner)`。
- **机器证书**：`computations/rh_i2_active_fourier_consumer_audit.py`、
  `computations/rh_f13_o2_trace_to_a4_route.py`。
- **Schanuel 价值**：raw node/box support、局部 Hasse contraction 与最终 augmented endpoint
  change 必须分开。前者可证明新增列仍在小值盒内；最终 `H_change` 还要求实际
  `P_N,C_N,R_N,X'_N,Y'_N`、evaluation null-homotopy 和 weighted Gram 运输。

### P11 有限/解析行列式影子冒充算术 determinant theorem

- **症状**：trace class、finite matrix determinant、Smith length 或 HN slope 已存在，便
  认为可一次聚合大量小方向且只付一次算术归一化。
- **错误抽象**：analytic summability 或 finite-place determinant data 等同于 adelic
  distinguished-place first-minimum control。
- **最小反例**：RH trace-class 文件没有 Fredholm arithmetic determinant；Smith/cokernel
  length不控制 archimedean quotient norm。对 rank-one quotient `Q_E`，Roy 小值反而给
  `log covol(Q_E)` 的大下界；任何 relation-free subcritical 上界都说明定理被误用。
- **修复接口**：`ArithmeticNuclearSlopeDeterminant`，必须同时给 finite sections、非零
  exterior coefficient、distinguished-place upper bound、finite-place lattice 与 sublinear
  global height。
- **机器证书**：当前只有 `RH-INFINITE-DETERMINANT-TRANSFER-AUDIT.md` 的固定 source
  audit；本目录 checker 验证其边界锚点，尚无独立 closing theorem checker。
- **Schanuel 价值**：这直接阻止用“张量欧式几何/trace class/Smith”跳过实际 weighted
  rank-one quotient 与 `H_change`。

### P12 维数抵消冒充 exact-complex cancellation

- **症状**：tangent 与 obstruction 维数看似共享大块，便直接相减得到统一缺陷。
- **错误抽象**：dimension resemblance 等同于 exact mapping-cone Euler identity。
- **最小反例**：III1 的取消依赖显式六项序列、kernel-image 证明与 degree-two
  global-to-local surjectivity；若后者失败会出现 dual-Selmer correction。无 framing 时
  stabilizer directions 也会污染 relation count。
- **修复接口**：`FramedObstructionPair + LocalConditionSubcomplex + ExactConeCertificate`，
  只把 exact sequence 的 residual Euler terms 送入计数层。
- **机器证书**：当前为 `RH-III1-UNIFORM-SELMER-METHODOLOGY.md` 的 source-level M 证据；
  本目录 checker 只验证方法论锚点，不把它升级成 compiled V。
- **Schanuel 价值**：relation syzygy、jet bulk 与 endpoint quotient 的取消必须通过同一
  based complex/homotopy，不可仅凭 rank 或渐近维数。

### P13 fallback 路线自食或审计计划冒充数学替代

- **症状**：原包装器失败后，把任意计划中的审计或可能反向依赖 consumer 的路线标为
  fallback。
- **错误抽象**：next certificate 等同于 substantive supplier；局部无环等同于全局无环。
- **最小反例**：A8 只有 F08--F10 有真实 fallback；F02--F05、F13、F14、F16 保持
  uncovered。A2/A3/A6 是待补证书，不是数学供应边。
- **修复接口**：typed failure DAG；fallback 必须有唯一 consumer，并做
  `consumer -/-> fallback` 反向可达检查；`full_census=false` 时至少保留一个 open frontier。
- **机器证书**：`computations/rh_end_to_end_failure_dag_a8.py`。
- **Schanuel 价值**：当 Schanuel 路线遇到瓶颈返回 RH 工具链时，不能把“准备研究一个
  新定理”登记成已存在的 fallback，也不能形成循环信用。

## 3. 统一修复流水线

上述模式可压缩成一个证明工程顺序：

```text
normalize statement/body
 -> locate actual consumer occurrence
 -> assign exact object key and transport class
 -> expose hidden channels and assumption use
 -> split exact identities from inequalities
 -> assign provider-typed charge owner
 -> bind terminal consumer
 -> join source/compiled/axiom/semantic artifacts
 -> build failure/fallback DAG and check reverse reachability.
```

顺序不能任意交换。例如，在对象键和 consumer 尚未确定前做全局费用合并，会把两个
不同对象上数值相等的常数误合并；在 exact cancellation 前做 Hadamard/rank 估计，会把
本应消失的 bulk 变成人工秩损失。

## 4. 对 Schanuel 工具链的直接纪律

RH 方法论迁移到 Schanuel 时，至少保留四层独立证书：

1. `RawSupportCertificate`：raw node/box、jet halo 与 per-column height；
2. `ComplexCertificate`：实际 based differential、square-zero、saturation 与 primitive class；
3. `HChangeCertificate`：实际 augmented blocks、null-homotopy、evaluation compatibility 与
   bidirectional height；
4. `MetricTerminalCertificate`：同一 quotient 上的 weighted Gram、terminal estimate 与
   once-paid adelic owner。

特别地，raw node/box support 即使 CLOSED，也不能代替最终 `H_change`。固定关系 Hasse
contraction 只提供 `H_change` 的 relation-factor partial supplier；production/four-face
extension、evaluation null-homotopy 和 weighted Gram transport 仍须单独闭合。

## 5. 已覆盖与未审计区域

本目录覆盖现有资产中的：A4 活动切片、A5 首批 hidden channels、A6 十节点四账连接、
A7 R3 published 投影、A8 局部 failure DAG、I2 finite-Fourier、II4 provider/budget 分型、
III1 mapping-cone 方法、III2/F14 terminal consumer，以及 trace/HN determinant transfer。

以下仍未全量审计，禁止由本目录外推：

1. 全 corpus import/proof-term/fallback 反向可达普查；
2. `published_results_eigen` 等大型 record 的全部字段与 synthesized instance terms；
3. 所有 coercion chain、notation/definitional-equality 和高阶容器跨模块消费；
4. R0--R4 全 transitive compiled edge table、逐节点 exact axiom set 与 object hashes；
5. A2 常数选择顺序、A3 全 24 非 exact charge 的最终 owner closure；
6. II4 loop/Bessel/energy/local-density 的全部底层常数与 active-family uniformity；
7. III2 全 cover/tower 的 `ChainCompositionCertificate`；
8. RH 所有 18 个方法包的逐失败分支 census；
9. Schanuel 完整 `H_change`、same-object weighted Gram、Gate I 与最终猜想。

因此状态是：`failure_methodology_catalog=PARTIAL_COVERAGE`，
`RH_completion_claim=NONE`，`Schanuel_completion_claim=NONE`。

## 6. 机器台账

结构化台账位于
`computations/rh_failure_repair_methodology_catalog.json`；检查器
`computations/rh_failure_repair_methodology_catalog_audit.py` 验证十三类模式的必填字段、
证据文件、关键反例锚点、OPEN 边界与未审计区域。
