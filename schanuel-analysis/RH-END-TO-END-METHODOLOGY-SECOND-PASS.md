# RH 端到端方法论第二遍：顶链集成与 corpus interface fidelity

日期：2026-11-26

## 0. 结论边界

本遍不重复统计局部引理，也不因顶层 theorem、import graph 或 compiled closure 存在而
宣称 RH 证明闭合。现有证据支持下面这个严格较弱的判断：顶层命名接口和宏观因果链
已经可定位，许多局部分支已有成熟方法论；但尚无一个覆盖所有承重叶的统一对象图、
量词图、预算图、活动 supplier--consumer 图以及 source/compiled/axiom/semantic 四层
reconciliation certificate。因此，RH 全证明方法论状态仍是 **OPEN/PARTIAL**。

本文件第二遍聚焦五个互不替代的验收轴：

1. **对象身份 O**：同一 character、field/place、row、local type、lattice、metric、
   scale 是否沿 adapter 保持；
2. **量词顺序 Q**：共同常数和阈值是否在 character/row/cover/component 之前选择；
3. **预算唯一收费 B**：每项 defect、rank、index、Gram、tail 是否有唯一 provider 和
   charging point；
4. **活动性 A**：声明是否沿实际 consumer 路径贡献所需不变量，而非仅被 import、命名
   或装入未投影字段；
5. **证据分层 E**：source、compiled、axiom、semantic 四列分别记录，互不代替。

## 1. RH 顶层主链的五个 reconciliation checkpoint

```text
R0  off-critical zero
    -> Mellin/Laplace pole -> one-sided Landau obstruction

R1  arithmetic/automorphic/geometric suppliers
    -> CountI/II/III/IV/V/Vs/Z -> SumIn + SumOut

R2  Count/Sum packages
    -> PointHV -> ThmHV K 401 + ThmBab K 401 + ThmBc -> VWin

R3  published package + Green regularity + VWin
    -> primitive-character zero-freeness -> imprimitive reduction
    -> UpperTheory.EveryCharacter

R4  UpperTheory.EveryCharacter
    -> Formalism.VW.rh_of_every
    -> riemannHypothesis / Dirichlet GRH exports
```

`RH-LEAN-TOP-CHAIN.md` 和 compiled graph 说明 R3--R4 的命名 route 可精确定位；
`RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md` 说明 R0--R3 的宏观接口可重建。
这两件事都不自动给出 R0--R4 每条传递边的 O/Q/B/A/E 五轴证书。

## 2. 五轴第二遍矩阵

| checkpoint | O 对象身份 | Q 量词 | B 唯一收费 | A 活动性 | E 四层证据 | 第二遍判定 |
|---|---|---|---|---|---|---|
| R0 Landau/窗口 | `formB` 到 window datum 的局部对象已读，和独立 `VWinAt chi 401` 的最终 key 未调和 | kernel/tail 的局部量词已见，共同 character-uniform threshold 未形成单证书 | kernel、双尾、base-gap 有局部账本，尚未与下游 window loss 去重 | concrete zero-free consumer 已见；到 VWin 构造的完整活动边开放 | source 较强；theorem-specific compiled/axiom/minimal-import/semantic reconciliation 开放 | `partial` |
| R1 branches -> Count/Sum | 每个分支有自己的 row/local type/measure/lattice key，跨 Galois--automorphic--theta--trace--geometry 的交换图未统一 | II4 family、III2 tower、published inputs 的 outer quantifier 仍分散 | Fourier factor-two、Selmer defect、frame energy、finite index/Gram、cover energy 分账存在，但跨 adapter 唯一 owner 未证 | 多个分支已有 S2/S3 consumer；所有传递叶和 hidden whole-record/typeclass channel 未 census | source packages 丰富；compiled/axiom 和 published semantic fidelity 不齐 | `open at integration` |
| R2 Count/Sum -> VWin | `Count*`、`Sum*`、`PointHV`、`Thm*`、`VWin` 的命名对象可定位，scale/normalization 的逐参数同一性未给最终表 | 需要一个先于 host/row/cover/component 的 `C,N0`；目前只有分支账本 | 尚无证明所有 branch loss 进入 PointHV/VWin 时只收费一次的全局 budget DAG | 顶层接口活动，但每个输入字段由哪条 substantive supplier 路径提供尚未全部接受 | source route 部分明确；compiled descendant 与 semantic consequence 未逐边配对 | `open` |
| R3 VWin -> EveryCharacter | 三字段 `OpenLiteratureStatements` 的实例化已知；字段投影语义与全部深 published leaf 尚未统一 | primitive/imprimitive、character family 与 literature constants 的共同量词需最终 ledger | adapter 本身可能零成本，但 proof credit 必须回溯真实 supplier，不能把 wrapper 再计一次 | 三字段投影已审计；许多 `*_of_literature` 忽略 record 的事实要求逐 consumer 记账 | final record source 较清楚；深 published supplier 的 semantic/compiled closure 仍开放 | `partial` |
| R4 EveryCharacter -> exports | 顶层 proposition/export identity 与 hash 已固定 | 顶层量词可读，但它不修复 R0--R3 的量词缺口 | export bridge 本身不应引入新分析预算 | 五个 export 的 compiled closure 已确认 | compiled/axiom/export 强；全传递 semantic fidelity 仍不能由 kernel validity推出 | `formally strong, methodologically partial` |

矩阵的关键结论是：R4 的形式证据强度不能向上游倒推 R1/R2 的对象、量词、预算和
语义闭合；R1 的局部数学丰富度也不能向下游倒推它被 R2/R3 实际消费。

## 3. 阻止“局部方法”升级为“全证明方法论”的开放项

### X1 单一对象键尚未贯穿 R0--R4

当前对象键分散在 character/conductor、Galois row、automorphic local component、
theta/cover、saturated lattice/determinant line、Haar/Petersson metric 和 window scale。
缺少逐 adapter 的 equality、based isomorphism 或 controlled transport 证书。仅有同名
参数、相同 rank 或同一 record wrapper 不够。

**阻断效果**：不能证明各局部估计约束的是最终 `VWin`/`EveryCharacter` 所消费的同一
对象，故不能称为端到端方法论。

### X2 外层量词未合并为一个依赖 DAG

需要先固定 global datum/admissible family，再选择共同 `C,N0`，最后量化 character、
host、row、cover、component。II4 active family、III2 outer tower、analytic window 和
published inputs 尚未在一个前缀中调和。

**阻断效果**：分支中的 `forall x, exists C_x` 可能无法供应顶层所需的
`exists C, forall x`。

### X3 全局预算没有唯一 owner 证明

局部账本已经识别 tail、factor-two、Selmer defect、auxiliary-prime、theta/bad-place、
frame energy、finite index/Gram、cover descent 和 bad-rank share；但尚无全图证明这些
成本不在 adapter、PointHV 和 VWin 处再次收费，也无 no-omission 证明。

**阻断效果**：局部最优指数不能安全相加；可能重复收费，也可能漏掉 normalization
loss。

### X4 活动 supplier--consumer census 未覆盖 hidden channels

代表性 S0--S4 三角已发现 dead conjunct、disconnected parameter、thin adapter、active
degenerate model 和 name/type mismatch。尚未覆盖所有承重 whole-record、typeclass、
coercion、abbreviation 和 higher-order passage。

**阻断效果**：import reachability 会产生 false positive；反过来，静态 projection 搜索
又会漏掉隐式 consumer。因而不能声称每个局部方法既必要又实际生效。

### X5 source/compiled/axiom/semantic 尚未逐边同 artifact key 对齐

五个 exports 的 compiled/kernel 证据很强，source top-chain 也很深；但局部 source
审计、外部 compiled dependency graph、axiom closure、published theorem 语义忠实性
尚未合成为相同版本/hash/FQN 下的逐边证书。

**阻断效果**：source theorem 可能没有活动 compiled descendant；compiled theorem 也
可能只证明了与叙述名称不同的 proposition。两者都不足以单独给出方法论闭合。

### X6 分支失败证书尚未汇总为全局 failure graph

已有 common-kernel、torsion、nonprimitive、nonisometric、stagnation、quantifier inversion、
duplicate charge 和 circular fallback 等局部证书；但尚无顶链失败路由说明每一处失败
由哪个 fallback 排除，以及 fallback 是否反向依赖当前 consumer。

**阻断效果**：局部“失败已分类”不能排除全链 circularity 或未覆盖分支。

## 4. 下一批可执行审计

下面八项按依赖顺序排列。每项都应输出小型结构化证书；PASS 只关闭对应轴，不越权
宣称 RH 完成。

| ID | 审计 | 固定输入 | 输出证书 | PASS 条件 | 失败见证 |
|---|---|---|---|---|---|
| A1 | `TopChainObjectKeyAudit` | R0--R4 直接 adapter 与 normalized types | 每边 source/target key、transport class、cost | 所有关键字段相等或有唯一 controlled transport | 首个 field/place/metric/scale drift |
| A2 | `OuterQuantifierPrefixAudit` | branch theorem prefixes、PointHV/VWin consumers | dependency DAG 与 canonical prefix | `C,N0` 不依赖 row/cover/component，有限 max 有 finiteness provider | 具体量词反转边 |
| A3 | `GlobalChargeOwnerAudit` | 所有 branch ledger 与 adapter inequalities | charge ID、provider、owner、consumer 图 | 每项恰有一个 owner，exact edge 不收费，无遗漏 terminal input | duplicate/orphan charge |
| A4 | `ActiveConsumerSliceAudit` | `VWin`、`EveryCharacter`、五个 exports | 反向最小 declaration--consumer--supplier slice | 每个 credited theorem 有实际 consequence edge | import-only 或 constructor-only edge |
| A5 | `HiddenChannelInterfaceAudit` | 承重 records/typeclasses/coercions | whole-record、instance、coercion 使用清单 | 每个 load-bearing field 标为 used/dead/open 且证据至少 S2 | 未解析隐式 channel |
| A6 | `FourLedgerArtifactJoinAudit` | source FQN、compiled node、axiom set、semantic row、hash | 四列 join table | 每个顶链节点同 artifact key 且无借列补证 | missing/mismatched column |
| A7 | `PublishedInputSemanticAudit` | R3 活动投影及深 published leaves | assumption-use 与 intended/actual proposition 表 | 每个活动外部输入 normalization、假设和 consequence 对齐 | name/type 或 model-class mismatch |
| A8 | `EndToEndFailureDAGAudit` | branch failure certs、fallback routes | 无环 failure/fallback DAG | 每个失败有排除或 OPEN，fallback 不到达自身 consumer | cycle 或 uncovered failure |

推荐执行批次：先 A4+A6 固定真实活动骨架，再并行 A1+A5；随后 A2+A3；最后 A7+A8。
若先做常数优化而未固定 A4/A6，可能在非活动路径上浪费审计，并把 wrapper 的成本或
功劳误记给错误 supplier。

## 5. 可机核字段与状态升级规则

每个审计统一输出：

```text
audit_id
artifact_key
covered_nodes
unresolved_nodes
object_identity
quantifier_uniform
charge_unique
active_consumer
source_evidence
compiled_evidence
axiom_evidence
semantic_evidence
failure_witnesses
completion_claim = false
```

状态升级必须逐轴进行：局部 S3 source route 不能升级 compiled；S4 compiled 不能升级
semantic；四层齐全也不能自动升级对象/量词/预算。只有 A1--A8 对所有 R0--R4 承重
节点均通过，才可把 `E_END_TO_END` 从 open 移到 partial/closed 的下一次人工数学复核；
审计器本身无权修改完成状态。

## 6. 与现有全量资产的交叉引用

| 本遍对象 | 主证据 |
|---|---|
| R0--R4 顶链 | `RH-LEAN-TOP-CHAIN.md`；`RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md` |
| final package fields | `RH-LEAN-FINAL-PACKAGE-FIELDS.md` |
| corpus interface fidelity | `RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md` |
| 全量分支状态 | `RH-METHODOLOGY-ASSET-REGISTRY.md` |
| 八维退出条件 | `RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md` |
| 四类迁移资产 | `RH-TRANSFERABLE-METHODOLOGY-TOOLBOX.md` |

本遍对全量清单的贡献不是新增“闭合”计数，而是把 `E_END_TO_END` 的开放原因压缩为
X1--X6，并把退出路径具体化为 A1--A8。现阶段准确表述仍是：**局部方法论资产大量
成熟，顶层形式 route 可定位，但全证明方法论的端到端 reconciliation 尚未完成。**

## 7. A4 执行记录（2026-11-26）

`ActiveConsumerSliceAudit` 已产出：

- `rh-active-consumer-slice-a4.json`；
- `RH-A4-ACTIVE-CONSUMER-SLICE-AUDIT.md`；
- `computations/rh_active_consumer_slice_audit.py`。

当前固定结果为：五 exports 到 `EveryCharacter` 的直接源码边闭合；活动
`vwin_of_row` 已沿 `automorphic_window_of_inputs`、literal-automorphy 和
`Core.of_four_alt` 追到 `vwin_of_counts`，再追到 `JointWin/PointHV/SumIn/SumOut`。
constructor-only、import-only 和 alternate route 已分离。

状态不升级为 closed：本地没有外部约 116M-edge 图的逐 declaration table，因而每个
source node 的 exact compiled join 仍 open；`OpenLiteratureStatements` 和
`LiteratureRankNHypothesis` 的全字段 projection census 也仍 open。准确状态是
`A4_OVERALL=PARTIAL`，`completion_claim=NONE`。

## 8. A2 执行记录（2026-11-26）

`OuterQuantifierPrefixAudit` 已产出：

- `rh-outer-quantifier-prefix-a2.json`；
- `RH-A2-OUTER-QUANTIFIER-PREFIX-AUDIT.md`；
- `computations/rh_outer_quantifier_prefix_audit.py`。

活动接口的 canonical prefix 已固定。`CountI` 是
`forall character -> exists C,r1,r2 -> forall host`；`CountII/III/V/Vs/Z`
是 `forall character -> exists C -> forall host`；`CountIV` 与 `SumIn`
还把 component `l,j` 放在 `exists C` 之前。`PointHV` 只在固定 character
和 `j` 后，通过 `Bchi(character):Finset` 的显式有限和把 component-local
常数统一起来。`VWinAt` 的 `X0` 位于 character、`eps` 和任意给定的 exponent
function `e` 之后，位于后续 `X,q,d,Y,x` 之前。

因此局部 host uniformity 和固定 character 下的 component aggregation 通过；
把 `forall character -> exists C/X0` 反转为全局
`exists C/X0 -> forall character` 没有 finite/uniform provider。共同常数先于 row、
character 或隐藏 cover 的目标仍 open。准确状态是 `A2_OVERALL=PARTIAL`，
`completion_claim=NONE`；这里的 checker PASS 只表示前缀和 OPEN 边界记录一致，
不表示目标全局 uniformity 已证明。

## 9. A4 CountV batch 2 执行记录（2026-11-26）

CountV frontier 已进一步展开为固定直接源码链：

```text
count_v_of_printed_bound_k_reduced_unitary_lift
  -> countV_of_finiteness_duality_euler_host
  -> abstract_count
     <- hostFrame_count -> hc_count
        -> selmerComplex_finite_and_euler_characteristic
  -> exists_relations -> Abs.coord_count
  -> shared V -> vlen_le -> CountV
```

产物为 `rh-countv-active-consumer-slice-batch2.json`、
`RH-A4-COUNTV-ACTIVE-CONSUMER-SLICE-BATCH2.md` 和
`computations/rh_countv_active_consumer_slice_batch2_audit.py`。同名
`UnitaryThreeDeformations.CountVOf` 及宽导入 `FinalU` 已标为 import-only；
record constructor 不获得 Euler/Selmer proof credit。私有 helper compiled join、
深层 compiled/axiom closure 与 Frame field census 仍 open，故准确状态为
`BATCH2_OVERALL=PARTIAL`、`completion_claim=NONE`。
